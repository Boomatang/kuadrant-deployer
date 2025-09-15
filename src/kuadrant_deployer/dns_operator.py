#!/usr/bin/env python3
"""
DNS Operator commands module.

This module contains all commands related to DNS operator management.
"""

import click
import sys
import os
from .git import current_commit, check_git_diff
from .podman import build_image
from .controller_gen import generate_manifests
from .kustomize import edit_set_image, build_kustomization
from .kubectl import apply_manifests_from_stdin


def get_git_info(path=None):
    """
    Get git SHA and dirty status for the repository.
    
    Args:
        path: Path to the git repository (optional)
        
    Returns:
        tuple: (git_sha, is_dirty) where git_sha is the commit hash and is_dirty is boolean
    """
    try:
        git_sha = current_commit(path)
        is_dirty = check_git_diff(path)
        return git_sha, is_dirty
    except SystemExit:
        # Git not available or not a git repository
        return None, None


@click.group()
@click.option('--path', '-p', help='Path to the DNS operator source directory')
@click.pass_context
def dns_operator(ctx, path):
    """DNS Operator management commands."""
    ctx.ensure_object(dict)
    ctx.obj['path'] = path


@dns_operator.command()
@click.option('--image', '-i', default='quay.io/kuadrant/dns-operator', help='Image name for the built image')
@click.option('--tag', '-t', default='latest', help='Tag for the built image')
@click.pass_context
def build(ctx, image, tag):
    """Build the DNS operator."""
    path = ctx.obj.get('path')
    
    click.echo("Building DNS operator...")
    
    if path:
        click.echo(f"Source path: {path}")
    
    click.echo(f"Image: {image}")
    click.echo(f"Tag: {tag}")
    
    # Get git information
    git_sha, is_dirty = get_git_info(path)
    if git_sha:
        click.echo(f"Git SHA: {git_sha}")
        click.echo(f"Repository is dirty: {is_dirty}")
    else:
        click.echo("Git information not available")
    
    # Build the container image using podman
    full_image_name = f"{image}:{tag}"
    click.echo(f"Building DNS operator image: {full_image_name}")
    build_context = path if path else "."
    
    # Get git information for build args
    build_git_sha = "Unknown"
    build_dirty = "Unknown"
    if git_sha and is_dirty is not None:
        build_git_sha = git_sha
        build_dirty = str(is_dirty).lower()
    
    success = build_image(
        image_name=full_image_name,
        build_context=build_context,
        version=tag,  # Use tag as version
        git_sha=build_git_sha,
        dirty=build_dirty
    )
    
    if success:
        click.echo("DNS operator build completed successfully!")
    else:
        click.echo("DNS operator build failed!", err=True)
        sys.exit(1)


@dns_operator.command()
@click.option('--image', '-i', default='quay.io/kuadrant/dns-operator', help='Image name for the DNS operator')
@click.option('--tag', '-t', default='latest', help='Tag for the DNS operator image')
@click.option('--context', '-c', required=True, help='Kubernetes context to deploy to')
@click.option('--cluster', '-k', required=True, help='Kubernetes cluster name')
@click.option('--cluster-type', type=click.Choice(['primary', 'secondary'], case_sensitive=False), default='primary', help='Type of cluster (primary or secondary)')
@click.pass_context
def deploy(ctx, image, tag, context, cluster, cluster_type):
    """Deploy the DNS operator to a Kubernetes cluster."""
    path = ctx.obj.get('path')
    full_image_name = f"{image}:{tag}"
    
    click.echo("Deploying DNS operator...")
    click.echo(f"Image: {full_image_name}")
    click.echo(f"Context: {context}")
    click.echo(f"Cluster: {cluster}")
    click.echo(f"Cluster Type: {cluster_type}")
    
    if path:
        click.echo(f"Source path: {path}")
    
    # Generate manifests using controller-gen
    click.echo("Generating manifests...")
    if path:
        # If path is set, use it as the base path for generation
        generation_path = "./..."
        output_dir = "config/crd/bases"
        working_dir = path
    else:
        # Use current directory defaults
        generation_path = "./..."
        output_dir = "config/crd/bases"
        working_dir = None
    
    success = generate_manifests(paths=generation_path, output_dir=output_dir, working_dir=working_dir)
    
    if not success:
        click.echo("Failed to generate manifests!", err=True)
        sys.exit(1)
    
    # Determine kustomization path based on cluster type
    if cluster_type.lower() == 'secondary':
        deploy_kustomization = "config/local-setup/dns-operator/secondary"
    else:
        deploy_kustomization = "config/deploy/local"
    
    # Adjust paths if source path is provided
    if path:
        deploy_kustomization = os.path.join(path, deploy_kustomization)
    
    click.echo(f"Using kustomization: {deploy_kustomization}")
    
    # Update controller image in kustomization
    click.echo("Updating controller image in kustomization...")
    if path:
        manager_path = os.path.join(path, "config", "manager")
    else:
        manager_path = "config/manager"
    
    success = edit_set_image(manager_path, "controller", full_image_name)
    if not success:
        click.echo("Failed to update controller image!", err=True)
        sys.exit(1)
    
    # Build kustomization
    click.echo("Building kustomization...")
    manifests = build_kustomization(deploy_kustomization)
    if not manifests:
        click.echo("Failed to build kustomization!", err=True)
        sys.exit(1)
    
    # Apply manifests to cluster
    click.echo("Applying manifests to cluster...")
    success = apply_manifests_from_stdin(manifests, context=context)
    if not success:
        click.echo("Failed to apply manifests!", err=True)
        sys.exit(1)
    
    click.echo("DNS operator deployment completed!")
