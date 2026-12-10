# ramani: core/tests/test_compile.py
"""Compile the bundled Sass with Dart Sass (via sass-embedded) as a real-world check."""

from sass_embedded import compile_file

from bootstrap6 import scss_path


def _compile(tmp_path, source):
    """Compile ``source`` with Bootstrap's folder as the load path; return the CSS."""
    scss, css = tmp_path / "custom.scss", tmp_path / "custom.css"
    scss.write_text(source, encoding="utf-8")
    compile_file(scss, css, load_paths=[scss_path()])
    return css.read_text(encoding="utf-8")


def test_all_of_bootstrap_compiles(tmp_path):
    css = _compile(tmp_path, '@use "bootstrap";\n')
    assert "The Bootstrap Authors" in css
    assert ".btn" in css
    assert ".carousel" in css


def test_selected_parts_compile_without_the_rest(tmp_path):
    css = _compile(tmp_path, '@use "root";\n@use "buttons";\n@use "alert";\n')
    assert ".btn" in css
    assert ".alert" in css
    assert ".carousel" not in css
