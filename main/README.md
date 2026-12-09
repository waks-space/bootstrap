<!-- ramani: main/README.md -->
<h1 align="center">bootstrap6</h1>

<p align="center">
  <strong>Bootstrap 6, from PyPI.</strong><br>
  Bootstrap 6's Sass, compiled CSS and JavaScript, packaged so Python can find them: one function returns each file or folder, and you use only the parts you need.
</p>

<p align="center">
  <a href="https://pypi.org/project/bootstrap6/"><img alt="PyPI version" src="https://img.shields.io/pypi/v/bootstrap6?color=006600&label=pypi"></a>
  <a href="https://www.python.org/"><img alt="Python 3.13+" src="https://img.shields.io/badge/python-3.13%2B-3776AB?logo=python&logoColor=white"></a>
  <a href="https://docs.astral.sh/uv/"><img alt="Built with uv" src="https://img.shields.io/badge/built%20with-uv-DE5FE9"></a>
  <a href="https://getbootstrap.com/docs/6.0/"><img alt="Bootstrap 6.0.0-alpha.2" src="https://img.shields.io/badge/bootstrap-6.0.0--alpha.2-7952B3?logo=bootstrap&logoColor=white"></a>
  <img alt="MIT license" src="https://img.shields.io/badge/license-MIT-blue">
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#usage">Usage</a> ·
  <a href="#pick-only-what-you-need">Pick what you need</a> ·
  <a href="#development">Development</a> ·
  <a href="#credits">Credits</a> ·
  <a href="#license">License</a>
</p>

> **bootstrap6** puts [Bootstrap](https://getbootstrap.com/) 6 inside a Python package: its Sass, its compiled CSS and JS, and the two libraries its JavaScript builds on. Install it, ask where a file is, and point your Sass build, your Django settings or your template at it. Your `pyproject.toml` pins the version, and you don't need npm. Bootstrap is made by [The Bootstrap Authors](https://github.com/twbs/bootstrap/graphs/contributors); this is an unofficial packaging, see [Credits](#credits).

```python
import bootstrap6

bootstrap6.scss_path()           # the Sass, for your own build
bootstrap6.css_path()            # .../css/bootstrap.min.css
bootstrap6.js_path(bundle=True)  # .../js/bootstrap.bundle.min.js
```

## Why

Bootstrap ships through npm, so a Python project that wants its Sass, CSS or JavaScript needs Node just to fetch some files. bootstrap6 puts them on PyPI next to your other dependencies and tells you where they are. Pinning, updating and reproducing a build all happen in one place.

## Features

- 📦 **From PyPI.** `uv add bootstrap6` and everything is in your environment. No `node_modules`.
- 🧩 **Pick your parts.** Import only the Sass partials or ES modules you need, laid out as in Bootstrap's npm package.
- 🎨 **Compiled builds too.** Minified (the default) or readable, with source maps, plus grid, reboot and utilities-only stylesheets.
- 🧭 **A function for every path.** Files, folders, and `static_dirs()` for Django.
- ⌨️ **A command too.** `bootstrap6` prints the Sass folder; `bootstrap6 css` prints another.
- 🪶 **No dependencies.** Just files and a few functions.
- 🏷️ **Untouched and credited.** Everything is copied unmodified, with each library's license beside its files.

## Install

```bash
uv add bootstrap6            # Bootstrap 6
uv add "bootstrap6[icons]"   # plus Bootstrap Icons
uvx bootstrap6               # or print where the Sass is, without installing
pip install bootstrap6       # pip works too
```

Needs Python 3.13 or newer. To compile the Sass you need a [Dart Sass](https://sass-lang.com/dart-sass/) based compiler, because Bootstrap 6 uses `@use` and `@forward` (LibSass can't read them). [`sass-embedded`](https://pypi.org/project/sass-embedded/) comes from PyPI and bundles Dart Sass.

## Usage

### Sass

```python
from pathlib import Path

import bootstrap6
from sass_embedded import compile_file

compile_file(
    Path("custom.scss"),
    Path("custom.css"),
    load_paths=[bootstrap6.scss_path()],
)
```

Or on the command line: `sass --load-path "$(bootstrap6)" custom.scss custom.css`. To find the folder without importing the package, use `importlib.util.find_spec("bootstrap6")` and add `vendor/scss`.

### Compiled CSS and JS

| You want                       | Call                                                              |
| ------------------------------ | ----------------------------------------------------------------- |
| Everything, minified           | `css_path()`                                                      |
| Grid, reboot or utilities only | `css_path("grid")`, `css_path("reboot")`, `css_path("utilities")` |
| Readable, not minified         | `css_path(minified=False)`                                        |
| The source map                 | `css_path(source_map=True)`                                       |
| One script with everything     | `js_path(bundle=True)`                                            |
| Just Bootstrap's own code      | `js_path()`                                                       |

The same options work on `js_path()`. There are no separate RTL files: Bootstrap 6 uses logical properties, so set `dir="rtl"` on your `<html>` element.

Both JavaScript builds are ES modules, so load them with `type="module"`. The bundle includes [Floating UI](https://floating-ui.com/) and [Vanilla Calendar Pro](https://vanilla-calendar.pro/). Without it, give the page an import map for them, using `floating_ui_path()` and `calendar_path()`:

```html
<script type="importmap">
  {
    "imports": {
      "@floating-ui/dom": "/static/bootstrap/floating-ui/floating-ui.dom.browser.min.mjs",
      "vanilla-calendar-pro": "/static/bootstrap/vanilla-calendar-pro/index.mjs"
    }
  }
</script>
<script type="module" src="/static/bootstrap/js/bootstrap.min.js"></script>
```

### Django

```python
# settings.py
import bootstrap6

STATICFILES_DIRS = [*bootstrap6.static_dirs()]
```

```django
{% load static %}
<link rel="stylesheet" href="{% static 'bootstrap/css/bootstrap.min.css' %}">
<script type="module" src="{% static 'bootstrap/js/bootstrap.bundle.min.js' %}"></script>
```

`static_dirs()` returns `(prefix, path)` pairs for every folder a browser can use, so the Sass stays out of `collectstatic`.

### Command line

```console
$ bootstrap6
/home/ada/shop/.venv/lib/python3.13/site-packages/bootstrap6/vendor/scss
$ bootstrap6 css
/home/ada/shop/.venv/lib/python3.13/site-packages/bootstrap6/vendor/css
```

The folders are `scss`, `css`, `js`, `esm`, `floating-ui` and `vanilla-calendar-pro`. `-V, --version` prints the bootstrap6 version and the Bootstrap version it bundles.

## Pick only what you need

The Sass folder is the same as `node_modules/bootstrap/scss`. In [Bootstrap's Sass docs](https://getbootstrap.com/docs/6.0/customize/sass/#importing) every import starts with `../node_modules/bootstrap/scss/`. With bootstrap6 that prefix is the load path, so the imports lose it:

```scss
// custom.scss: include only the parts you need
@use "root"; // first: configuration, colors, tokens, CSS layers
@use "content";
@use "layout";
@use "buttons";
@use "alert";
@use "card";
@use "helpers";
@use "utilities/api";
```

Or take all of Bootstrap, and override its tokens at compile time:

```scss
@use "bootstrap" with (
  $alert-tokens: (
    --alert-padding-x: 2rem,
  )
);
```

Some parts depend on others, so check the docs when you trim. On the JavaScript side, `esm/` holds one module per component (`alert.js`, `dialog.js` and so on) for builds that import only what they use.

> [!NOTE]
> A Sass file next to your stylesheet wins over the load path. Avoid naming your own partials after Bootstrap's (`root`, `config`, `alert` and so on), or they will silently replace Bootstrap's.

## Development

The vendored files are committed, so you don't need npm or a `.tmp` folder to use or work on this package.

```bash
uv sync
uv run pre-commit install
uv run pytest
```

Maintainers refresh the files from npm, then check that `BOOTSTRAP_VERSION` in `paths.py` and `version` in `pyproject.toml` still match:

```bash
npm install --prefix main/.tmp bootstrap@6.0.0-alpha.2   # also installs its two peer libraries
uv run scripts/vendor.py main
```

## Credits

All of the files in `src/bootstrap6/vendor/` belong to their authors, are bundled unmodified, and come with their licenses:

| Project                                                        | By                       | License                                                                                                          |
| -------------------------------------------------------------- | ------------------------ | ---------------------------------------------------------------------------------------------------------------- |
| [Bootstrap](https://github.com/twbs/bootstrap) (Sass, CSS, JS) | The Bootstrap Authors    | [MIT](https://github.com/waks-space/bootstrap/blob/main/main/src/bootstrap6/vendor/LICENSE)                      |
| [Floating UI](https://floating-ui.com/)                        | Floating UI contributors | [MIT](https://github.com/waks-space/bootstrap/blob/main/main/src/bootstrap6/vendor/floating-ui/LICENSE)          |
| [Vanilla Calendar Pro](https://vanilla-calendar.pro/)          | Yury Uvarov              | [MIT](https://github.com/waks-space/bootstrap/blob/main/main/src/bootstrap6/vendor/vanilla-calendar-pro/LICENSE) |

The licenses are installed beside the files and listed in the package's license metadata. Bootstrap's own copyright banner stays in its CSS and JS, and the bundle contains the code of all three projects. bootstrap6 is an independent, unofficial packaging, not affiliated with, sponsored by or endorsed by any of them.

## License

MIT © Kevin Wasike Wakhisi, for everything outside `src/bootstrap6/vendor/`. Use it, change it, ship it; just keep the copyright notice. The vendored files stay under their own MIT licenses, as described in [Credits](#credits).

---

<p align="center">
  <em>"...but the people who know their God shall be strong and do exploits."</em><br>
  Daniel 11:32
</p>
