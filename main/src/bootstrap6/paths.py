# ramani: main/src/bootstrap6/paths.py
"""Where the bundled Bootstrap Sass files live.

The Sass files are Bootstrap, Copyright 2011-2026 The Bootstrap Authors, used
under the MIT License (see ``vendor/scss/LICENSE``). https://getbootstrap.com/
"""

from pathlib import Path

#: The upstream Bootstrap release the bundled Sass files come from.
BOOTSTRAP_VERSION = "6.0.0-alpha.2"

_SCSS_DIR = Path(__file__).parent / "vendor" / "scss"


def scss_path() -> Path:
    """Return the folder holding Bootstrap's Sass files.

    It is the same folder as ``node_modules/bootstrap/scss``: pass it to a Sass
    compiler as a load path, then ``@use "root"``, ``@use "alert"`` and so on.

    Examples::

        scss_path()  # PosixPath('.../site-packages/bootstrap6/vendor/scss')
        scss_path() / "bootstrap.scss"  # all of Bootstrap in one entry file
    """
    return _SCSS_DIR
