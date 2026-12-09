# ramani: icons/src/bootstrap_icons/paths.py
"""Where the bundled Bootstrap Icons files live.

Bootstrap Icons is Copyright 2019-2024 The Bootstrap Authors, used under the
MIT License (see ``vendor/LICENSE``). https://icons.getbootstrap.com/
"""

from enum import StrEnum
from pathlib import Path

#: The upstream Bootstrap Icons release the bundled files come from.
ICONS_VERSION = "1.13.2"

VENDOR = Path(__file__).parent / "vendor"


class Folder(StrEnum):
    """The folders of vendored files; each value is the folder's name."""

    SVG = "svg"  # one SVG file per icon
    SPRITE = "sprite"  # every icon in a single SVG sprite
    FONT = "font"  # the icon font, with its CSS, Sass and JSON name map


def folder(name: Folder | str) -> Path:
    """Return one of the vendored folders.

    Examples::

        folder(Folder.SVG)  # PosixPath('.../site-packages/bootstrap_icons/vendor/svg')
        folder("font")  # the same, by name
    """
    return VENDOR / Folder(name)


def svg_path(icon: str) -> Path:
    """Return the SVG file of one icon.

    Examples::

        svg_path("alarm-fill")  # PosixPath('.../vendor/svg/alarm-fill.svg')
    """
    path = folder(Folder.SVG) / f"{icon}.svg"
    if not path.is_file():
        raise FileNotFoundError(f"no icon named {icon!r}")
    return path


def sprite_path() -> Path:
    """Return the SVG sprite holding every icon.

    Examples::

        sprite_path()  # PosixPath('.../vendor/sprite/bootstrap-icons.svg')
    """
    return folder(Folder.SPRITE) / "bootstrap-icons.svg"


def font_css_path(*, minified: bool = True) -> Path:
    """Return the icon font's stylesheet, minified unless you ask otherwise.

    It loads the font files from the ``fonts`` folder beside it, so serve the
    whole ``font`` folder together.

    Examples::

        font_css_path()  # .../font/bootstrap-icons.min.css
        font_css_path(minified=False)  # .../font/bootstrap-icons.css
    """
    suffix = ".min" if minified else ""
    return folder(Folder.FONT) / f"bootstrap-icons{suffix}.css"


def static_dirs(prefix: str = "bootstrap-icons") -> list[tuple[str, Path]]:
    """Return the folders as ``(prefix, path)`` pairs.

    That is the form Django's ``STATICFILES_DIRS`` takes.

    Examples::

        STATICFILES_DIRS = [*static_dirs()]
        # then in a template: {% static "bootstrap-icons/font/bootstrap-icons.min.css" %}
    """
    return [(f"{prefix}/{where}", folder(where)) for where in Folder]
