#!/usr/bin/env python3
"""
Git operations module.

This module contains commands for Git operations.
"""

import shutil
import click


def hello_world():
    """A simple hello world function."""
    return "Hello, World!"


def check_git_in_path():
    """
    Check if git is available in the user's PATH.
    
    Returns:
        bool: True if git is found, False otherwise
    """
    return shutil.which('git') is not None


def ensure_git_available():
    """
    Ensure git is available in the user's PATH.
    
    Raises:
        click.ClickException: If git is not found in PATH
    """
    if not check_git_in_path():
        raise click.ClickException(
            "Git is not found in your PATH. Please install git and ensure it's available in your PATH."
        )




