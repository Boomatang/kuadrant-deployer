#!/usr/bin/env python3
"""
Kubectl operations module.

This module contains functions for kubectl operations.
"""

import shutil


def in_path():
    """
    Check if kubectl is available in the user's PATH.
    
    Returns:
        bool: True if kubectl is found, False otherwise
    """
    return shutil.which('kubectl') is not None

