# ramani: main/tests/test_paths.py
from importlib.util import find_spec
from pathlib import Path

from bootstrap6 import BOOTSTRAP_VERSION, scss_path


def test_find_spec_agrees_with_scss_path():
    # Locating the package without importing it, as the README shows.
    spec = find_spec("bootstrap6")
    assert spec is not None
    assert spec.submodule_search_locations is not None
    package_dir = Path(spec.submodule_search_locations[0])
    assert package_dir / "vendor" / "scss" == scss_path()


def test_bootstrap_license_ships_with_the_sass():
    text = (scss_path() / "LICENSE").read_text(encoding="utf-8")
    assert "The Bootstrap Authors" in text
    assert "MIT" in text


def test_bootstrap_version_matches_the_bundled_banner():
    banner = (scss_path() / "_banner.scss").read_text(encoding="utf-8")
    assert f"v{BOOTSTRAP_VERSION}" in banner


def test_sass_files_are_left_unstamped():
    # Bootstrap's files must stay exactly as upstream shipped them.
    for file in scss_path().rglob("*.scss"):
        assert "ramani:" not in file.read_text(encoding="utf-8"), file
