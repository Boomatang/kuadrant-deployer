#!/usr/bin/env python3
"""
Podman operations module.

This module contains functions for Podman container operations.
"""

import subprocess
import sys
import os
import shutil
from .git import current_commit, check_git_diff


def build_image(image_name, build_context=".", version="latest", git_sha="Unknown", dirty="Unknown"):
    """
    Build a container image using podman with build arguments.
    
    Args:
        image_name: Name/tag for the built image
        build_context: Build context directory (default: ".")
        version: Version string for VERSION build arg
        git_sha: Git SHA for GIT_SHA build arg
        dirty: Dirty status for DIRTY build arg
        
    Returns:
        bool: True if build successful, False otherwise
    """
    # Check if podman is available
    if not _is_podman_available():
        print("podman not found...", file=sys.stderr)
        return False
    
    # Build the podman command
    cmd = ["podman", "build", "-t", image_name, build_context, "--build-arg", f"VERSION={version}", "--build-arg", f"GIT_SHA={git_sha}", "--build-arg", f"DIRTY={dirty}"]
    
    try:
        print(f"Building image: {image_name}")
        print(f"Build context: {build_context}")
        print(f"Command: {' '.join(cmd)}")
        
        # Run the podman build command
        result = subprocess.run(
            cmd,
            check=True,
            cwd=build_context if build_context != "." else None
        )
        
        print(f"Successfully built image: {image_name}")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"Podman build failed with exit code: {e.returncode}", file=sys.stderr)
        return False
    except FileNotFoundError:
        print("podman command not found", file=sys.stderr)
        return False


def save_image(image_name, output_path):
    """
    Save a container image to a tar file using podman.
    
    Args:
        image_name: Name of the image to save
        output_path: Path where to save the tar file
        
    Returns:
        bool: True if successful, False otherwise
    """
    # Check if podman is available
    if not _is_podman_available():
        print("podman not found...", file=sys.stderr)
        return False
    
    try:
        print(f"Saving image {image_name} to {output_path}...")
        result = subprocess.run(
            ["podman", "save", "-o", output_path, image_name],
            capture_output=True,
            text=True,
            check=True
        )
        print(f"Successfully saved image {image_name} to {output_path}")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"Failed to save image: {e}", file=sys.stderr)
        if e.stdout:
            print(f"stdout: {e.stdout}", file=sys.stderr)
        if e.stderr:
            print(f"stderr: {e.stderr}", file=sys.stderr)
        return False
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return False


def _is_podman_available():
    """
    Check if podman is available in the system PATH.
    
    Returns:
        bool: True if podman is found, False otherwise
    """
    return shutil.which('podman') is not None
