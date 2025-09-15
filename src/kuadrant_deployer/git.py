#!/usr/bin/env python3
"""
Git operations module.

This module contains commands for Git operations.
"""

import shutil
import subprocess
import sys

def hello_world():
    """A simple hello world function."""
    return "Hello, World!"


def in_path():
    """
    Check if git is available in the user's PATH.
    
    Returns:
        bool: True if git is found, False otherwise
    """
    return shutil.which('git') is not None


def check_git_diff(path: str = None):
    """
    Check if git is available and if there are changes in the repository.
    Replicates the behavior of the bash script:
    - Check if git command exists, exit with error if not
    - Check if specified path is a git repository
    - Check if there are changes (git diff --stat)
    - Return True if there are changes, False if no changes
    
    Args:
        path: Path to the git repository to check
        
    Returns:
        bool: True if there are changes, False if no changes
        
    Raises:
        SystemExit: If git is not found or not in a git repository
    """
    # Check if git is available
    if not in_path():
        print("git not found...", file=sys.stderr)
        sys.exit(1)
    
    try:
        cmd = ['git']
        if path:
            cmd.append(["-C", path])
        cmd.extend(['diff', '--stat'])
    
        # Run git diff --stat and capture output
        result = subprocess.run(
            ['git', 'diff', '--stat'],
            capture_output=True,
            text=True,
            check=True
        )
        
        # Check if there's any output (changes)
        has_changes = bool(result.stdout.strip())
        return has_changes
        
    except subprocess.CalledProcessError:
        # Not a git repository or git command failed
        sys.exit(1)


def get_current_commit(path: str = None):
    """
    Get the current commit hash using git rev-parse HEAD.
    
    Args:
        path: Path to the git repository (optional)
        
    Returns:
        str: The current commit hash
        
    Raises:
        SystemExit: If git is not found or not in a git repository
    """
    # Check if git is available
    if not in_path():
        print("git not found...", file=sys.stderr)
        sys.exit(1)
    
    try:
        # Build command with optional path
        cmd = ['git']
        if path:
            cmd.extend(["-C", path])
        cmd.extend(['rev-parse', 'HEAD'])
        
        # Run git rev-parse HEAD and capture output
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=True
        )
        
        # Return the commit hash (strip whitespace)
        return result.stdout.strip()
        
    except subprocess.CalledProcessError:
        # Not a git repository or git command failed
        sys.exit(1)
