# ramani: main/src/bootstrap6/cli.py
"""Command-line interface."""

import argparse

from .paths import BOOTSTRAP_VERSION, scss_path


def _version() -> str:
    """Return the installed version, or "unknown" if bootstrap6 isn't installed.

    Examples::

        _version()  # "6.0.0a2"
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
        description="Print the folder holding Bootstrap 6's Sass files, ready to use as a Sass load path.",
        epilog='example: sass --load-path "$(bootstrap6)" custom.scss custom.css',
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
    """
    _parser().parse_args(argv)
    print(scss_path())
    return 0
