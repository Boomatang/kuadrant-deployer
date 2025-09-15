#!/usr/bin/env python3
"""
Kind (Kubernetes in Docker) commands module.

This module contains all commands related to Kind cluster management.
"""

import click
import sys
import subprocess
import tempfile
import os
import shutil
from .podman import save_image


def _is_kind_available():
    """
    Check if kind is available in the system PATH.
    
    Returns:
        bool: True if kind is found, False otherwise
    """
    return shutil.which('kind') is not None


def load_image_to_kind(image_name, cluster_name="kuadrant-dns-local"):
    """
    Load a container image into a Kind cluster.
    
    This replicates the Make target functionality:
    1. Save image to temporary tar file using podman save
    2. Load image into kind cluster using kind load image-archive
    3. Clean up temporary file
    
    Args:
        image_name: Name of the image to load
        cluster_name: Name of the kind cluster (default: kuadrant-dns-local)
        
    Returns:
        bool: True if successful, False otherwise
    """
    # Check if kind is available
    if not _is_kind_available():
        print("kind not found...", file=sys.stderr)
        return False
    
    # Create temporary directory
    tmp_dir = tempfile.mkdtemp()
    image_tar = os.path.join(tmp_dir, "image.tar")
    
    try:
        print(f"Loading image {image_name} into kind cluster '{cluster_name}'...")
        
        # Step 1: Save image to tar file using podman
        if not save_image(image_name, image_tar):
            return False
        
        # Step 2: Load image into kind cluster
        print(f"Loading image into kind cluster...")
        load_result = subprocess.run(
            ["kind", "load", "image-archive", image_tar, "--name", cluster_name],
            capture_output=True,
            text=True,
            check=True
        )
        
        print(f"Successfully loaded image {image_name} into kind cluster '{cluster_name}'")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"Failed to load image into kind cluster: {e}", file=sys.stderr)
        if e.stdout:
            print(f"stdout: {e.stdout}", file=sys.stderr)
        if e.stderr:
            print(f"stderr: {e.stderr}", file=sys.stderr)
        return False
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return False
    finally:
        # Clean up temporary directory
        try:
            shutil.rmtree(tmp_dir)
        except Exception as e:
            print(f"Warning: Failed to clean up temporary directory {tmp_dir}: {e}", file=sys.stderr)


@click.group()
def kind():
    """Kind (Kubernetes in Docker) management commands."""
    pass


@kind.command()
@click.option('--image', '-i', required=True, help='Image name to load into kind cluster')
@click.option('--tag', '-t', default='latest', help='Tag for the image (default: latest)')
@click.option('--cluster', '-c', default='kuadrant-dns-local', help='Name of the kind cluster (default: kuadrant-dns-local)')
def load(image, tag, cluster):
    """Load a Docker image into a kind cluster."""
    full_image_name = f"{image}:{tag}"
    success = load_image_to_kind(full_image_name, cluster)
    
    if success:
        click.echo(f"Image {full_image_name} loaded into kind cluster '{cluster}' successfully!")
    else:
        click.echo(f"Failed to load image {full_image_name} into kind cluster '{cluster}'", err=True)
        sys.exit(1)
