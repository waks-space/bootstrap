<!-- ramani: icons/README.md -->
<h1 align="center">bootstrap-icons</h1>

<p align="center">
  <strong>Bootstrap Icons, from PyPI.</strong><br>
  Bootstrap Icons' SVGs, sprite and icon font, packaged so Python can find them: ask for one icon, the sprite or the font, and serve it however you like.
</p>

<p align="center">
  <a href="https://pypi.org/project/bootstrap-icons/"><img alt="PyPI version" src="https://img.shields.io/pypi/v/bootstrap-icons?color=006600&label=pypi"></a>
  <a href="https://www.python.org/"><img alt="Python 3.13+" src="https://img.shields.io/badge/python-3.13%2B-3776AB?logo=python&logoColor=white"></a>
  <a href="https://docs.astral.sh/uv/"><img alt="Built with uv" src="https://img.shields.io/badge/built%20with-uv-DE5FE9"></a>
  <a href="https://icons.getbootstrap.com/"><img alt="Bootstrap Icons 1.13.2" src="https://img.shields.io/badge/bootstrap%20icons-1.13.2-7952B3?logo=bootstrap&logoColor=white"></a>
  <img alt="MIT license" src="https://img.shields.io/badge/license-MIT-blue">
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#usage">Usage</a> ·
  <a href="#development">Development</a> ·
  <a href="#credits">Credits</a> ·
  <a href="#license">License</a>
</p>

> **bootstrap-icons** puts [Bootstrap Icons](https://icons.getbootstrap.com/) inside a Python package, so you can pin them in `pyproject.toml` instead of fetching them with npm. It pairs with [bootstrap6](https://pypi.org/project/bootstrap6/), but works on its own. Bootstrap Icons is made by [The Bootstrap Authors](https://github.com/twbs/icons/graphs/contributors); this is an unofficial packaging, see [Credits](#credits).

```python
import bootstrap_icons

bootstrap_icons.svg_path("alarm-fill")  # .../svg/alarm-fill.svg
bootstrap_icons.sprite_path()           # .../sprite/bootstrap-icons.svg
bootstrap_icons.font_css_path()         # .../font/bootstrap-icons.min.css
```

## Install

```bash
uv add bootstrap-icons       # on its own
uv add "bootstrap6[icons]"   # or together with Bootstrap 6
```

The import name uses an underscore: `import bootstrap_icons`. Needs Python 3.13 or newer.

## Usage

| You want                   | Call                                                    |
| -------------------------- | ------------------------------------------------------- |
| One icon as an SVG file    | `svg_path("alarm-fill")`                                |
| Every icon in one sprite   | `sprite_path()`                                         |
| The icon font's stylesheet | `font_css_path()`, or `font_css_path(minified=False)`   |
| A folder                   | `folder("svg")`, `folder("sprite")` or `folder("font")` |

The font stylesheet loads its font files from the `fonts` folder beside it, so serve the whole `font` folder together. An unknown icon name raises `FileNotFoundError`.

### Django

```python
# settings.py
import bootstrap_icons

STATICFILES_DIRS = [*bootstrap_icons.static_dirs()]
```

```django
{% load static %}
<link rel="stylesheet" href="{% static 'bootstrap-icons/font/bootstrap-icons.min.css' %}">
<i class="bi bi-alarm-fill"></i>
```

### Command line

```console
$ bootstrap-icons
/home/ada/shop/.venv/lib/python3.13/site-packages/bootstrap_icons/vendor/svg
$ bootstrap-icons font
/home/ada/shop/.venv/lib/python3.13/site-packages/bootstrap_icons/vendor/font
```

`-V, --version` prints the bootstrap-icons version and the Bootstrap Icons version it bundles.

## Development

The vendored files are committed, so you don't need npm or a `.tmp` folder to use or work on this package.

```bash
uv sync
uv run pytest
```

Maintainers refresh the files from npm, then check that `ICONS_VERSION` in `paths.py` and `version` in `pyproject.toml` still match:

```bash
npm install --prefix icons/.tmp bootstrap-icons@1.13.2
uv run scripts/vendor.py icons
```

## Credits

The files in `src/bootstrap_icons/vendor/` are [Bootstrap Icons](https://github.com/twbs/icons), Copyright 2019-2024 The Bootstrap Authors, released under the [MIT License](https://github.com/waks-space/bootstrap/blob/main/icons/src/bootstrap_icons/vendor/LICENSE) and bundled unmodified. The license is installed beside the files and listed in the package's license metadata. bootstrap-icons is an independent, unofficial packaging, not affiliated with, sponsored by or endorsed by the Bootstrap team.

## License

MIT © Kevin Wasike Wakhisi, for everything outside `src/bootstrap_icons/vendor/`. Use it, change it, ship it; just keep the copyright notice. The vendored files stay under Bootstrap's own MIT license, as described in [Credits](#credits).

---

<p align="center">
  <em>"...but the people who know their God shall be strong and do exploits."</em><br>
  Daniel 11:32
</p>
