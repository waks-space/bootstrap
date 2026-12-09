# ramani: icons/tests/test_icons.py
import pytest

from bootstrap_icons import (
    ICONS_VERSION,
    Folder,
    folder,
    font_css_path,
    main,
    sprite_path,
    svg_path,
)
from bootstrap_icons.paths import VENDOR


def test_every_folder_has_its_files():
    expected = [
        svg_path("alarm-fill"),
        sprite_path(),
        font_css_path(),
        font_css_path(minified=False),
        folder(Folder.FONT) / "fonts" / "bootstrap-icons.woff2",
    ]
    missing = [path for path in expected if not path.is_file()]
    assert not missing, missing


def test_unknown_icons_are_reported():
    with pytest.raises(FileNotFoundError):
        svg_path("no-such-icon")


def test_license_ships_with_the_files():
    license_text = (VENDOR / "LICENSE").read_text(encoding="utf-8")
    assert "The Bootstrap Authors" in license_text


def test_icons_version_matches_the_bundled_banner():
    banner = font_css_path(minified=False).read_text(encoding="utf-8")[:200]
    assert f"v{ICONS_VERSION}" in banner


def test_prints_the_folder_asked_for(capsys):
    assert main(["font"]) == 0
    assert capsys.readouterr().out.strip() == str(folder(Folder.FONT))
