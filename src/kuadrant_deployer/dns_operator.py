#!/usr/bin/env python3
"""
DNS Operator commands module.

This module contains all commands related to DNS operator management.
"""

import click
from .git import current_commit, check_git_diff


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
@click.option('--tag', '-t', help='Tag for the built image')
@click.pass_context
def build(ctx, tag=None):
    """Build the DNS operator."""
    path = ctx.obj.get('path')
    
    click.echo("Building DNS operator...")
    
    if path:
        click.echo(f"Source path: {path}")
    
    if tag:
        click.echo(f"Image tag: {tag}")
    
    # Get git information
    git_sha, is_dirty = get_git_info(path)
    if git_sha:
        click.echo(f"Git SHA: {git_sha}")
        click.echo(f"Repository is dirty: {is_dirty}")
    else:
        click.echo("Git information not available")
    
    # TODO: Implement actual build logic
    click.echo("DNS operator build completed!")
