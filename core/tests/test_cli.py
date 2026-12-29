# ramani: core/tests/test_cli.py
"""The command line: print a vendored folder, or the versions."""

import pytest

from bootstrap6 import BOOTSTRAP_VERSION, Folder, folder
from bootstrap6.cli import main


@pytest.mark.parametrize(
    ("args", "expected"),
    [([], Folder.SCSS), (["floating-ui"], Folder.FLOATING_UI)],
)
def test_prints_the_folder_asked_for(args, expected, capsys):
    assert main(args) == 0
    assert capsys.readouterr().out.strip() == str(folder(expected))


def test_version_names_both_versions(capsys):
    with pytest.raises(SystemExit) as exit_info:
        main(["--version"])
    assert exit_info.value.code == 0
    out = capsys.readouterr().out
    assert out.startswith("bootstrap6 ")
    assert f"Bootstrap {BOOTSTRAP_VERSION}" in out
