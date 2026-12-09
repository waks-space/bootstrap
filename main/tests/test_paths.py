# ramani: main/tests/test_paths.py
from importlib.util import find_spec
from itertools import product
from pathlib import Path

import pytest

from bootstrap6 import (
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
from bootstrap6.paths import VENDOR

LICENSE_HOLDERS = {
    "LICENSE": "The Bootstrap Authors",
    "floating-ui/LICENSE": "Floating UI contributors",
    "vanilla-calendar-pro/LICENSE": "Yury Uvarov",
}


def test_find_spec_agrees_with_scss_path():
    # Locating the package without importing it, as the README shows.
    spec = find_spec("bootstrap6")
    assert spec is not None
    assert spec.submodule_search_locations is not None
    package_dir = Path(spec.submodule_search_locations[0])
    assert package_dir / "vendor" / "scss" == scss_path()


@pytest.mark.parametrize(("relative", "holder"), LICENSE_HOLDERS.items())
def test_each_license_ships_with_its_files(relative, holder):
    assert holder in (VENDOR / relative).read_text(encoding="utf-8")


def test_bootstrap_version_matches_the_bundled_banner():
    banner = (scss_path() / "_banner.scss").read_text(encoding="utf-8")
    assert f"v{BOOTSTRAP_VERSION}" in banner


def test_vendored_files_are_left_unstamped():
    # Bootstrap's files must stay exactly as upstream shipped them.
    stamped = [
        file
        for file in VENDOR.rglob("*")
        if file.suffix in {".scss", ".css", ".js", ".mjs"}
        and "ramani:" in file.read_text(encoding="utf-8")
    ]
    assert not stamped, stamped


def test_every_build_exists():
    both = (True, False)
    expected = [
        scss_path() / "bootstrap.scss",
        folder(Folder.ESM) / "alert.js",
        calendar_path(),
        *(floating_ui_path(minified=m) for m in both),
        *(
            css_path(c, minified=m, source_map=s)
            for c, m, s in product(Css, both, both)
        ),
        *(
            js_path(bundle=b, minified=m, source_map=s)
            for b, m, s in product(both, both, both)
        ),
    ]
    missing = [path for path in expected if not path.is_file()]
    assert not missing, missing


def test_css_accepts_short_names():
    assert css_path("grid") == css_path(Css.GRID)
    with pytest.raises(ValueError):
        css_path("nope")


def test_static_dirs_leave_out_the_sass():
    paths = [path for _, path in static_dirs()]
    assert all(path.is_dir() for path in paths)
    assert scss_path() not in paths
