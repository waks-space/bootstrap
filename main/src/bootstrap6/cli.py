# ramani: main/src/bootstrap6/cli.py
"""Command-line interface."""

import argparse

from .paths import BOOTSTRAP_VERSION, Folder, folder


def _version() -> str:
    """Return the installed version, or "unknown" if bootstrap6 isn't installed.

    Examples::

        _version()  # "6.0.0a2.post1"
    """
    from importlib.metadata import (
        PackageNotFoundError,
        version,
    )  # slow import, only needed here

    try:
        return version("bootstrap6")
    except PackageNotFoundError:
        return "unknown"


def _parser() -> argparse.ArgumentParser:
    """Build the argument parser."""
    p = argparse.ArgumentParser(
        prog="bootstrap6",
        description="Print the folder holding Bootstrap 6's Sass files, or another vendored folder.",
        epilog='example: sass --load-path "$(bootstrap6)" custom.scss custom.css',
    )
    p.add_argument(
        "folder",
        nargs="?",
        type=Folder,
        choices=list(Folder),
        default=Folder.SCSS,
        help="which folder to print (default: %(default)s)",
    )
    p.add_argument(
        "-V",
        "--version",
        action="version",
        version=f"bootstrap6 {_version()} (Bootstrap {BOOTSTRAP_VERSION})",
    )
    return p


def main(argv: list[str] | None = None) -> int:
    """Run the command line and return the exit code.

    Examples::

        main([])  # prints ".../site-packages/bootstrap6/vendor/scss", returns 0
        main(["css"])  # prints ".../site-packages/bootstrap6/vendor/css", returns 0
    """
    args = _parser().parse_args(argv)
    print(folder(args.folder))
    return 0
