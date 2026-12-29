# ramani: icons/src/bootstrap_icons/cli.py
"""Command-line interface."""

import argparse

from .paths import ICONS_VERSION, Folder, folder


def _version() -> str:
    """Return the installed version, or "unknown" if bootstrap-icons isn't installed.

    Examples::

        _version()  # "1.13.2"
    """
    from importlib.metadata import (
        PackageNotFoundError,
        version,
    )  # slow import, only needed here

    try:
        return version("bootstrap-icons")
    except PackageNotFoundError:
        return "unknown"


def _parser() -> argparse.ArgumentParser:
    """Build the argument parser."""
    p = argparse.ArgumentParser(
        prog="bootstrap-icons",
        description="Print the folder holding the Bootstrap Icons SVGs, or another vendored folder.",
        epilog="example: bootstrap-icons font",
    )
    p.add_argument(
        "folder",
        nargs="?",
        type=Folder,
        choices=list(Folder),
        default=Folder.SVG,
        help="which folder to print (default: %(default)s)",
    )
    p.add_argument(
        "-V",
        "--version",
        action="version",
        version=f"bootstrap-icons {_version()} (Bootstrap Icons {ICONS_VERSION})",
    )
    return p


def main(argv: list[str] | None = None) -> int:
    """Run the command line and return the exit code.

    Examples::

        main([])  # prints ".../site-packages/bootstrap_icons/vendor/svg", returns 0
        main(["font"])  # prints ".../site-packages/bootstrap_icons/vendor/font", returns 0
    """
    args = _parser().parse_args(argv)
    print(folder(args.folder))
    return 0
