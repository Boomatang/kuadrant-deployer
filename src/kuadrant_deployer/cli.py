#!/usr/bin/env python3
"""
Kuadrant Deployer CLI

A command-line interface for managing Kuadrant deployments.
"""

import click
from . import dns_operator, kind, git


@click.group()
@click.version_option()
def cli():
    """Kuadrant Deployer - A CLI for managing Kuadrant deployments."""
    pass


# Add command groups
cli.add_command(dns_operator.dns_operator)
cli.add_command(kind.kind)
cli.add_command(git.git)


if __name__ == '__main__':
    cli()
