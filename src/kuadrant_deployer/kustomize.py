#!/usr/bin/env python3
"""
Kustomize operations module.

This module contains functions for Kustomize operations.
"""

import shutil


def in_path():
    """
    Check if kustomize is available in the user's PATH.
    
    Returns:
        bool: True if kustomize is found, False otherwise
    """
    return shutil.which('kustomize') is not None

