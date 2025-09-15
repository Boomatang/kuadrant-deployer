#!/usr/bin/env python3
"""
Kubectl operations module.

This module contains functions for kubectl operations.
"""

import shutil
import subprocess
import sys


def in_path():
    """
    Check if kubectl is available in the user's PATH.
    
    Returns:
        bool: True if kubectl is found, False otherwise
    """
    return shutil.which('kubectl') is not None


def apply_manifests_from_stdin(manifests_content, context=None):
    """
    Apply Kubernetes manifests from stdin using kubectl.
    
    Args:
        manifests_content: Manifest content as string
        context: Kubernetes context to use (optional)
        
    Returns:
        bool: True if successful, False otherwise
    """
    # Check if kubectl is available
    if not in_path():
        print("kubectl not found...", file=sys.stderr)
        return False
    
    try:
        # Build the kubectl command
        cmd = ["kubectl", "apply", "-f", "-"]
        
        if context:
            cmd.extend(["--context", context])
        
        print(f"Applying manifests...")
        if context:
            print(f"Using context: {context}")
        
        # Run the kubectl command with stdin input
        result = subprocess.run(
            cmd,
            input=manifests_content,
            text=True,
            capture_output=True,
            check=True
        )
        
        print("Successfully applied manifests")
        if result.stdout:
            print(result.stdout)
        
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"Kubectl apply failed: {e}", file=sys.stderr)
        if e.stdout:
            print(f"stdout: {e.stdout}", file=sys.stderr)
        if e.stderr:
            print(f"stderr: {e.stderr}", file=sys.stderr)
        return False
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return False

