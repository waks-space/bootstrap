<!-- ramani: README.md -->
<h1 align="center">bootstrap</h1>

<p align="center">
  <strong>Bootstrap, from PyPI.</strong><br>
  Bootstrap 6 and Bootstrap Icons, packaged for Python: install them with uv or pip, ask where the files are, and use them from Sass, Django or any build.
</p>

<p align="center">
  <a href="https://pypi.org/project/bootstrap6/"><img alt="bootstrap6 on PyPI" src="https://img.shields.io/pypi/v/bootstrap6?color=006600&label=bootstrap6"></a>
  <a href="https://pypi.org/project/bootstrap-icons/"><img alt="bootstrap-icons on PyPI" src="https://img.shields.io/pypi/v/bootstrap-icons?color=006600&label=bootstrap-icons"></a>
  <a href="https://www.python.org/"><img alt="Python 3.13+" src="https://img.shields.io/badge/python-3.13%2B-3776AB?logo=python&logoColor=white"></a>
  <a href="https://docs.astral.sh/uv/"><img alt="Built with uv" src="https://img.shields.io/badge/built%20with-uv-DE5FE9"></a>
  <img alt="MIT license" src="https://img.shields.io/badge/license-MIT-blue">
</p>

<p align="center">
  <a href="#packages">Packages</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#layout">Layout</a> ·
  <a href="#development">Development</a> ·
  <a href="#releasing">Releasing</a> ·
  <a href="#credits">Credits</a> ·
  <a href="#license">License</a>
</p>

> Bootstrap ships through npm. This repository puts it on PyPI instead, as plain files plus a few functions that return their paths, so your `pyproject.toml` pins every front-end asset next to your Python dependencies. Bootstrap is made by [The Bootstrap Authors](https://github.com/twbs/bootstrap/graphs/contributors); these are unofficial packagings, see [Credits](#credits).

## Packages

| Package                     | You get                                       | Bundles                                                            |
| --------------------------- | --------------------------------------------- | ------------------------------------------------------------------ |
| [`bootstrap6`](main/)       | Bootstrap's Sass, compiled CSS and JavaScript | Bootstrap 6.0.0-alpha.2, with Floating UI and Vanilla Calendar Pro |
| [`bootstrap-icons`](icons/) | The SVGs, the sprite and the icon font        | Bootstrap Icons 1.13.2                                             |

Versions follow the npm packages, so Bootstrap `6.0.0-alpha.2` is `6.0.0a2`. A fix to the packaging alone adds `.post1`, `.post2` and so on.

## Quick start

```bash
uv add "bootstrap6[icons]"   # both packages
```

```python
import bootstrap_icons
import bootstrap6

bootstrap6.scss_path()           # Bootstrap's Sass
bootstrap6.css_path()            # bootstrap.min.css
bootstrap_icons.sprite_path()    # every icon in one SVG
```

Each package's README has the details: [bootstrap6](main/README.md) and [bootstrap-icons](icons/README.md).

## Layout

```text
main/            the bootstrap6 package
  src/bootstrap6/
    paths.py     the functions that return paths
    vendor/      Bootstrap's files, unmodified, with their licenses
icons/           the bootstrap-icons package
  src/bootstrap_icons/
    paths.py
    vendor/
scripts/vendor.py   refreshes both vendor/ folders from npm
```

## Development

This is a [uv workspace](https://docs.astral.sh/uv/concepts/projects/workspaces/). The vendored files are committed, so you don't need npm or a `.tmp` folder to work here.

```bash
uv sync
uv run pre-commit install
uv run pytest
```

Maintainers refresh the vendored files from npm (the `.tmp` folders are git-ignored):

```bash
npm install --prefix main/.tmp bootstrap@6.0.0-alpha.2
npm install --prefix icons/.tmp bootstrap-icons@1.13.2
uv run scripts/vendor.py          # or name one package: main, icons
```

## Releasing

1. Bump the version of the package you changed, then commit and push. For packaging fixes: `uv version --package bootstrap6 --bump post`.
2. Run the **OIDC Trusted Publishing** workflow from the Actions tab, and pick the package and the index (`testpypi` first, if you like).

One workflow serves both packages. It tags the release `<package>-v<version>`, for example `bootstrap6-v6.0.0a2.post1`.

## Credits

The vendored files belong to their authors, are bundled unmodified, and keep their licenses:

| Project                                               | By                       | License                                                        |
| ----------------------------------------------------- | ------------------------ | -------------------------------------------------------------- |
| [Bootstrap](https://github.com/twbs/bootstrap)        | The Bootstrap Authors    | [MIT](main/src/bootstrap6/vendor/LICENSE)                      |
| [Bootstrap Icons](https://github.com/twbs/icons)      | The Bootstrap Authors    | [MIT](icons/src/bootstrap_icons/vendor/LICENSE)                |
| [Floating UI](https://floating-ui.com/)               | Floating UI contributors | [MIT](main/src/bootstrap6/vendor/floating-ui/LICENSE)          |
| [Vanilla Calendar Pro](https://vanilla-calendar.pro/) | Yury Uvarov              | [MIT](main/src/bootstrap6/vendor/vanilla-calendar-pro/LICENSE) |

These packages are independent and unofficial, not affiliated with, sponsored by or endorsed by any of those projects.

## License

MIT © Kevin Wasike Wakhisi, for everything outside the `vendor/` folders. Use it, change it, ship it; just keep the copyright notice. The vendored files stay under their own licenses, as described in [Credits](#credits).

---

<p align="center">
  <em>"...but the people who know their God shall be strong and do exploits."</em><br>
  Daniel 11:32
</p>
