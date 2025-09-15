#!/usr/bin/env python3
"""
Controller-gen operations module.

This module contains functions for controller-gen operations.
"""

import shutil
import subprocess
import sys


def in_path():
    """
    Check if controller-gen is available in the user's PATH.
    
    Returns:
        bool: True if controller-gen is found, False otherwise
    """
    return shutil.which('controller-gen') is not None


def generate_manifests(paths="./...", output_dir="config/crd/bases", working_dir=None):
    """
    Generate RBAC, CRD, and webhook manifests using controller-gen.
    
    This replicates the Make target functionality:
    controller-gen rbac:roleName=manager-role crd webhook paths="./..." output:crd:artifacts:config=config/crd/bases
    
    Args:
        paths: Paths to scan for generation (default: "./...")
        output_dir: Output directory for CRD artifacts (default: "config/crd/bases")
        working_dir: Working directory to run the command from (default: None, uses current directory)
        
    Returns:
        bool: True if successful, False otherwise
    """
    # Check if controller-gen is available
    if not in_path():
        print("controller-gen not found...", file=sys.stderr)
        return False
    
    try:
        # Build the controller-gen command
        cmd = [
            "controller-gen",
            "rbac:roleName=manager-role",
            "crd",
            "webhook",
            f"paths={paths}",
            f"output:crd:artifacts:config={output_dir}"
        ]
        
        print(f"Generating manifests with controller-gen...")
        print(f"Command: {' '.join(cmd)}")
        
        # Run the controller-gen command
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=True,
            cwd=working_dir
        )
        
        print(f"Successfully generated manifests in {output_dir}")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"Controller-gen failed: {e}", file=sys.stderr)
        if e.stdout:
            print(f"stdout: {e.stdout}", file=sys.stderr)
        if e.stderr:
            print(f"stderr: {e.stderr}", file=sys.stderr)
        return False
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return False

