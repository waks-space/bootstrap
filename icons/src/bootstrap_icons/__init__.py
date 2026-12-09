# ramani: icons/src/bootstrap_icons/__init__.py
"""bootstrap-icons: Bootstrap Icons' SVGs, sprite and icon font, packaged for PyPI."""

from .cli import main
from .paths import (
    ICONS_VERSION,
    Folder,
    folder,
    font_css_path,
    sprite_path,
    static_dirs,
    svg_path,
)

__all__ = [
    "ICONS_VERSION",
    "Folder",
    "folder",
    "font_css_path",
    "main",
    "sprite_path",
    "static_dirs",
    "svg_path",
]
