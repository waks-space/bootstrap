# ramani: main/tests/test_cli.py
"""The command line: print the Sass folder, or the versions."""

import pytest

from bootstrap6 import BOOTSTRAP_VERSION, scss_path
from bootstrap6.cli import main


def test_prints_the_scss_folder(capsys):
    assert main([]) == 0
    assert capsys.readouterr().out.strip() == str(scss_path())


def test_version_names_both_versions(capsys):
    with pytest.raises(SystemExit) as exit_info:
        main(["--version"])
    assert exit_info.value.code == 0
    out = capsys.readouterr().out
    assert out.startswith("bootstrap6 ")
    assert f"Bootstrap {BOOTSTRAP_VERSION}" in out
