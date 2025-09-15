#!/usr/bin/env python3
"""
Kustomize operations module.

This module contains functions for Kustomize operations.
"""

import shutil
import subprocess
import sys


def in_path():
    """
    Check if kustomize is available in the user's PATH.
    
    Returns:
        bool: True if kustomize is found, False otherwise
    """
    return shutil.which('kustomize') is not None


def edit_set_image(kustomization_path, image_name, new_image):
    """
    Edit kustomization to set a new image.
    
    Args:
        kustomization_path: Path to the kustomization.yaml file or directory
        image_name: Name of the image to replace (e.g., "controller")
        new_image: New image name and tag (e.g., "my-registry/controller:v1.0.0")
        
    Returns:
        bool: True if successful, False otherwise
    """
    # Check if kustomize is available
    if not in_path():
        print("kustomize not found...", file=sys.stderr)
        return False
    
    try:
        # Build the kustomize edit command
        cmd = ["kustomize", "edit", "set", "image", f"{image_name}={new_image}"]
        
        print(f"Setting image {image_name} to {new_image} in {kustomization_path}...")
        
        # Run the kustomize command
        result = subprocess.run(
            cmd,
            cwd=kustomization_path,
            capture_output=True,
            text=True,
            check=True
        )
        
        print(f"Successfully updated image {image_name} to {new_image}")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"Kustomize edit failed: {e}", file=sys.stderr)
        if e.stdout:
            print(f"stdout: {e.stdout}", file=sys.stderr)
        if e.stderr:
            print(f"stderr: {e.stderr}", file=sys.stderr)
        return False
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return False


def build_kustomization(kustomization_path):
    """
    Build kustomization and return the generated manifests.
    
    Args:
        kustomization_path: Path to the kustomization.yaml file or directory
        
    Returns:
        str: Generated manifests as string, or None if failed
    """
    # Check if kustomize is available
    if not in_path():
        print("kustomize not found...", file=sys.stderr)
        return None
    
    try:
        # Build the kustomize command
        cmd = ["kustomize", "build", kustomization_path]
        
        print(f"Building kustomization from {kustomization_path}...")
        
        # Run the kustomize command
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=True
        )
        
        print("Successfully built kustomization")
        return result.stdout
        
    except subprocess.CalledProcessError as e:
        print(f"Kustomize build failed: {e}", file=sys.stderr)
        if e.stdout:
            print(f"stdout: {e.stdout}", file=sys.stderr)
        if e.stderr:
            print(f"stderr: {e.stderr}", file=sys.stderr)
        return None
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return None

