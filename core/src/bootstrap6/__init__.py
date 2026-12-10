# ramani: core/src/bootstrap6/__init__.py
"""bootstrap6: Bootstrap 6's Sass, compiled CSS and JavaScript, packaged for PyPI."""

from .cli import main
from .paths import (
    BOOTSTRAP_VERSION,
    Css,
    Folder,
    calendar_path,
    css_path,
    floating_ui_path,
    folder,
    js_path,
    scss_path,
    static_dirs,
)

__all__ = [
    "BOOTSTRAP_VERSION",
    "Css",
    "Folder",
    "calendar_path",
    "css_path",
    "floating_ui_path",
    "folder",
    "js_path",
    "main",
    "scss_path",
    "static_dirs",
]
