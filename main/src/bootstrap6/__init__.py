# ramani: main/src/bootstrap6/__init__.py
"""bootstrap6: Bootstrap 6's Sass source files, packaged for PyPI."""

from .cli import main
from .paths import BOOTSTRAP_VERSION, scss_path

__all__ = ["BOOTSTRAP_VERSION", "main", "scss_path"]
