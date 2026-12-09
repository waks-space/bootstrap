<!-- ramani: main/README.md -->
<h1 align="center">bootstrap6</h1>

<p align="center">
  <strong>Bootstrap 6's Sass, from PyPI.</strong><br>
  The Sass source files of Bootstrap 6, packaged so Python can find them: one function returns the folder, and you import only the parts you need.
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

> **bootstrap6** puts the Sass source files of [Bootstrap](https://getbootstrap.com/) 6 inside a Python package. Install it, ask `scss_path()` where the files are, and point your Sass compiler there. Your `pyproject.toml` pins the version, and you don't need npm to get the files. Bootstrap is made by [The Bootstrap Authors](https://github.com/twbs/bootstrap/graphs/contributors); this is an unofficial packaging, see [Credits](#credits).

```python
import bootstrap6

bootstrap6.scss_path()  # .../site-packages/bootstrap6/vendor/scss
```

## Why

Bootstrap ships its Sass through npm, so a Python project that wants to customise it needs Node just to fetch some `.scss` files. bootstrap6 puts those files on PyPI, next to the rest of your dependencies, and tells you where they are. Pinning, updating and reproducing a build all happen in one place.

## Features

- 📦 **From PyPI.** `uv add bootstrap6` and the Sass is in your environment. No `node_modules` needed to get it.
- 🧩 **Pick your parts.** The files are Bootstrap's own, laid out as in its npm package, so you import only what you need: the grid, buttons, alerts and so on.
- 🧭 **One function for the path.** `scss_path()` returns a `pathlib.Path`. You can also find the folder without importing the package, using `importlib.util.find_spec`.
- ⌨️ **A command too.** `bootstrap6` prints the folder, ready for `sass --load-path`.
- 🪶 **Sass only, no dependencies.** No JavaScript, no compiled CSS, nothing else to install.
- 🏷️ **Untouched and credited.** The files are copied unmodified from the npm package, with Bootstrap's license beside them and the bundled version in `BOOTSTRAP_VERSION`.

## Install

```bash
uv add bootstrap6           # add it to your project (recommended)
uvx bootstrap6              # or print the Sass folder without installing anything
pip install bootstrap6      # pip works too
```

bootstrap6 needs Python 3.13 or newer. It only supplies the files and doesn't compile them. Bootstrap 6 uses `@use` and `@forward`, so you need a compiler built on [Dart Sass](https://sass-lang.com/dart-sass/); LibSass can't read them. [`sass-embedded`](https://pypi.org/project/sass-embedded/) is one you can also get from PyPI, because its wheels bundle Dart Sass (see [below](#compile-it-with-sass-embedded)).

## Usage

### In Python

```python
import bootstrap6

bootstrap6.scss_path()          # .../site-packages/bootstrap6/vendor/scss
bootstrap6.BOOTSTRAP_VERSION    # "6.0.0-alpha.2"
```

`scss_path()` returns a `pathlib.Path`, so the rest is plain pathlib:

```python
bootstrap6.scss_path() / "bootstrap.scss"
```

To find the folder without importing the package:

```python
from importlib.util import find_spec
from pathlib import Path

spec = find_spec("bootstrap6")
scss = Path(spec.submodule_search_locations[0]) / "vendor" / "scss"
```

### Compile it with sass-embedded

[`sass-embedded`](https://pypi.org/project/sass-embedded/) compiles Sass from Python with Dart Sass. Hand it Bootstrap's folder as a load path:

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

### On the command line

```console
$ bootstrap6
/home/ada/shop/.venv/lib/python3.13/site-packages/bootstrap6/vendor/scss
$ sass --load-path "$(bootstrap6)" custom.scss custom.css
```

`-V, --version` prints the bootstrap6 version and the Bootstrap version it bundles. `python -m bootstrap6` works too.

## Pick only what you need

The folder is the same as `node_modules/bootstrap/scss`. In [Bootstrap's Sass docs](https://getbootstrap.com/docs/6.0/customize/sass/#importing) every import starts with `../node_modules/bootstrap/scss/`. With bootstrap6 that prefix is the load path, so the imports lose it:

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

Some parts depend on others, so check the docs when you trim. The files are exactly Bootstrap's, so everything in its docs applies.

> [!NOTE]
> A Sass file next to your stylesheet wins over the load path. Avoid naming your own partials after Bootstrap's (`root`, `config`, `alert` and so on), or they will silently replace Bootstrap's.

## Development

```bash
uv sync
uv run pre-commit install
uv run pytest
```

bootstrap6 has no runtime dependencies. Its tests check that Bootstrap's license ships beside the Sass, that the files are left unmodified, and that `BOOTSTRAP_VERSION` matches the version in the bundled files. They also compile all of Bootstrap, and a hand-picked few parts, with [`sass-embedded`](https://pypi.org/project/sass-embedded/), which is a development dependency only.

```text
src/bootstrap6/
  paths.py   BOOTSTRAP_VERSION and scss_path()
  cli.py     the bootstrap6 command
  vendor/
    scss/    Bootstrap's Sass files, unmodified, with their LICENSE
```

### Update the bundled Bootstrap

`.tmp/` is git-ignored and holds the npm download. Pick the release, then copy the files over:

```bash
npm --prefix .tmp install bootstrap@6.0.0-alpha.2
rm -rf src/bootstrap6/vendor/scss
cp -r .tmp/node_modules/bootstrap/scss src/bootstrap6/vendor/scss
cp .tmp/node_modules/bootstrap/LICENSE src/bootstrap6/vendor/scss/LICENSE
cp .tmp/node_modules/bootstrap/LICENSE LICENSE-bootstrap
```

Then set `BOOTSTRAP_VERSION` in `src/bootstrap6/paths.py` and `version` in `pyproject.toml` to match, and run the tests. `[tool.ramani]` skips the `vendor/` folder, so the path-comment tool never edits vendored files.

## Credits

The Sass files in this package are [Bootstrap](https://getbootstrap.com/), created and maintained by [The Bootstrap Authors](https://github.com/twbs/bootstrap/graphs/contributors). All credit for them belongs to the Bootstrap team. They are bundled unmodified from the `bootstrap@6.0.0-alpha.2` npm package, and the source lives at [github.com/twbs/bootstrap](https://github.com/twbs/bootstrap).

Bootstrap is Copyright (c) 2011-2026 The Bootstrap Authors and released under the [MIT License](https://github.com/twbs/bootstrap/blob/main/LICENSE). Its license text travels with the files: it is installed next to them as `bootstrap6/vendor/scss/LICENSE`, it sits in this repository as `LICENSE-bootstrap`, and it is listed in the package's license metadata. Bootstrap's compiled CSS also keeps its own copyright banner.

bootstrap6 is an independent, unofficial packaging. It is not affiliated with, sponsored by or endorsed by the Bootstrap team.

## License

MIT © Kevin Wasike Wakhisi, for everything outside `src/bootstrap6/vendor/scss/`. Use it, change it, ship it; just keep the copyright notice. The Sass files stay under Bootstrap's own MIT license, as described in [Credits](#credits).

---

<p align="center">
  <em>"...but the people who know their God shall be strong and do exploits."</em><br>
  Daniel 11:32
</p>
