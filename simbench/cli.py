"""Command line interface for SimBench."""

from __future__ import annotations

import json
import sys
from typing import Optional

import click

from .config import Config


@click.group()
def main() -> None:
    """SimBench command line utilities."""


@main.command()
@click.option("--pdk-root", type=click.Path(path_type=str), help="Override PDK_ROOT directory.")
@click.option("--pdk", type=str, help="Override selected PDK name.")
@click.option("--corner", type=str, help="Override selected process corner.")
def show_config(pdk_root: Optional[str], pdk: Optional[str], corner: Optional[str]) -> None:
    """Display the resolved configuration as JSON."""

    try:
        config = Config.from_env(pdk_root=pdk_root, pdk=pdk, corner=corner)
    except ValueError as exc:  # pragma: no cover - CLI path
        click.echo(str(exc), err=True)
        sys.exit(1)

    click.echo(json.dumps(config.as_dict(), indent=2))


if __name__ == "__main__":  # pragma: no cover - CLI entry point
    main()
