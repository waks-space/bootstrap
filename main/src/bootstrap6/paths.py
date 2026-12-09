# ramani: main/src/bootstrap6/paths.py
"""Where the bundled Bootstrap files live.

Bootstrap is Copyright 2011-2026 The Bootstrap Authors, used under the MIT
License (see ``vendor/LICENSE``). Its JavaScript builds on Floating UI and
Vanilla Calendar Pro, which keep their own licenses beside their files in
``vendor/floating-ui`` and ``vendor/vanilla-calendar-pro``.
"""

from enum import StrEnum
from pathlib import Path
from typing import Self

#: The upstream Bootstrap release the bundled files come from.
BOOTSTRAP_VERSION = "6.0.0-alpha.2"

VENDOR = Path(__file__).parent / "vendor"


class Folder(StrEnum):
    """The folders of vendored files; each value is the folder's name."""

    SCSS = "scss"  # Sass source, for your own builds
    CSS = "css"  # compiled stylesheets
    JS = "js"  # compiled scripts, bundled or not
    ESM = "esm"  # one ES module per component
    FLOATING_UI = "floating-ui"  # for an import map, when not bundled
    CALENDAR = "vanilla-calendar-pro"  # for an import map, when not bundled


class Css(StrEnum):
    """The compiled stylesheets; each value is the file's base name."""

    ALL = "bootstrap"
    GRID = "bootstrap-grid"
    REBOOT = "bootstrap-reboot"
    UTILITIES = "bootstrap-utilities"

    @classmethod
    def _missing_(cls, value: object) -> Self | None:
        """Let ``"grid"`` stand for ``"bootstrap-grid"``, and so on."""
        return next((css for css in cls if css.value == f"bootstrap-{value}"), None)


def folder(name: Folder | str) -> Path:
    """Return one of the vendored folders.

    Examples::

        folder(Folder.CSS)  # PosixPath('.../site-packages/bootstrap6/vendor/css')
        folder("esm")  # the same, by name
    """
    return VENDOR / Folder(name)


def scss_path() -> Path:
    """Return the folder holding Bootstrap's Sass files.

    It is the same folder as ``node_modules/bootstrap/scss``: pass it to a Sass
    compiler as a load path, then ``@use "root"``, ``@use "alert"`` and so on.

    Examples::

        scss_path()  # PosixPath('.../site-packages/bootstrap6/vendor/scss')
        scss_path() / "bootstrap.scss"  # all of Bootstrap in one entry file
    """
    return folder(Folder.SCSS)


def _build(
    where: Folder, stem: str, suffix: str, *, minified: bool, source_map: bool
) -> Path:
    """Assemble a build's file name, e.g. ``bootstrap.bundle.min.js.map``."""
    minified_part = ".min" if minified else ""
    map_part = ".map" if source_map else ""
    return folder(where) / f"{stem}{minified_part}{suffix}{map_part}"


def css_path(
    name: Css | str = Css.ALL, *, minified: bool = True, source_map: bool = False
) -> Path:
    """Return a compiled stylesheet, minified unless you ask otherwise.

    Bootstrap 6 uses logical properties, so the same files serve left-to-right
    and right-to-left pages: set ``dir="rtl"`` on your ``<html>`` element.

    Examples::

        css_path()  # .../css/bootstrap.min.css
        css_path("grid")  # .../css/bootstrap-grid.min.css
        css_path(minified=False)  # .../css/bootstrap.css
        css_path(source_map=True)  # .../css/bootstrap.min.css.map
    """
    return _build(
        Folder.CSS, Css(name), ".css", minified=minified, source_map=source_map
    )


def js_path(
    *, bundle: bool = False, minified: bool = True, source_map: bool = False
) -> Path:
    """Return a compiled script, minified unless you ask otherwise.

    Both builds are ES modules, so load them with ``<script type="module">``.
    The bundle includes Floating UI and Vanilla Calendar Pro. Without it,
    ``bootstrap.js`` imports them by name, so the page needs an import map
    pointing at ``floating_ui_path()`` and ``calendar_path()``.

    Examples::

        js_path()  # .../js/bootstrap.min.js
        js_path(bundle=True)  # .../js/bootstrap.bundle.min.js
        js_path(bundle=True, minified=False)  # .../js/bootstrap.bundle.js
    """
    stem = "bootstrap.bundle" if bundle else "bootstrap"
    return _build(Folder.JS, stem, ".js", minified=minified, source_map=source_map)


def floating_ui_path(*, minified: bool = True) -> Path:
    """Return the browser build of Floating UI, for an import map.

    Examples::

        floating_ui_path()  # .../floating-ui/floating-ui.dom.browser.min.mjs
    """
    suffix = ".min" if minified else ""
    return folder(Folder.FLOATING_UI) / f"floating-ui.dom.browser{suffix}.mjs"


def calendar_path() -> Path:
    """Return Vanilla Calendar Pro's ES module, for an import map.

    Examples::

        calendar_path()  # .../vanilla-calendar-pro/index.mjs
    """
    return folder(Folder.CALENDAR) / "index.mjs"


def static_dirs(prefix: str = "bootstrap") -> list[tuple[str, Path]]:
    """Return the folders browsers can use, as ``(prefix, path)`` pairs.

    That is the form Django's ``STATICFILES_DIRS`` takes. Sass is left out
    because browsers can't use it.

    Examples::

        STATICFILES_DIRS = [*static_dirs()]
        # then in a template: {% static "bootstrap/css/bootstrap.min.css" %}
    """
    return [
        (f"{prefix}/{where}", folder(where))
        for where in Folder
        if where is not Folder.SCSS
    ]
