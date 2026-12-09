# ramani: scripts/vendor.py
"""Refresh each package's vendored files from the npm packages in its ``.tmp``.

Only maintainers need this (and npm): the vendored files are committed, so
everyone else just installs or clones.

Examples::

    npm install --prefix main/.tmp bootstrap@6.0.0-alpha.2
    npm install --prefix icons/.tmp bootstrap-icons@1.13.2
    uv run scripts/vendor.py          # both packages
    uv run scripts/vendor.py icons    # just one
"""

import argparse
import json
import shutil
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


@dataclass(frozen=True)
class Rule:
    """Copy the files an npm package ships into a folder of ``vendor/``.

    ``pattern`` is a glob relative to the npm package. The folders before its
    first wildcard are dropped, so ``dist/css/*.css`` lands flat in ``dest``
    while ``scss/**/*`` keeps its own folders.
    """

    package: str
    pattern: str
    dest: str
    skip: tuple[str, ...] = ()  # file suffixes to leave out, e.g. TypeScript

    @property
    def base(self) -> Path:
        """The fixed folders at the start of the pattern."""
        fixed: list[str] = []
        for part in Path(self.pattern).parts[:-1]:
            if any(char in part for char in "*?["):
                break
            fixed.append(part)
        return Path(*fixed)


# What goes where, per package. Bootstrap's own JavaScript is already compiled
# in dist/ (bundled or not) and js/dist/ (one ES module per component); the
# TypeScript sources and type declarations are left out.
PLANS: dict[str, tuple[Rule, ...]] = {
    "main": (
        Rule("bootstrap", "scss/**/*", "scss"),
        Rule("bootstrap", "dist/css/*", "css"),
        Rule("bootstrap", "dist/js/*", "js"),
        Rule("bootstrap", "js/dist/**/*", "esm", skip=(".ts", ".ts.map")),
        Rule("bootstrap", "LICENSE", "."),
        Rule("@floating-ui/dom", "dist/floating-ui.dom.browser*.mjs", "floating-ui"),
        Rule("@floating-ui/dom", "LICENSE", "floating-ui"),
        Rule("vanilla-calendar-pro", "index.mjs", "vanilla-calendar-pro"),
        Rule("vanilla-calendar-pro", "LICENSE", "vanilla-calendar-pro"),
    ),
    "icons": (
        Rule("bootstrap-icons", "icons/*.svg", "svg"),
        Rule("bootstrap-icons", "bootstrap-icons.svg", "sprite"),
        Rule("bootstrap-icons", "font/**/*", "font", skip=(".ts",)),
        Rule("bootstrap-icons", "LICENSE", "."),
    ),
}


def _vendor_dir(package: str) -> Path:
    """Return ``<package>/src/<module>/vendor``."""
    (module,) = (ROOT / package / "src").iterdir()
    return module / "vendor"


def _plan_copies(package: str) -> list[tuple[Path, Path]]:
    """Return every ``(source, destination)`` pair, failing before touching anything."""
    modules = ROOT / package / ".tmp" / "node_modules"
    vendor = _vendor_dir(package)
    copies: list[tuple[Path, Path]] = []
    for rule in PLANS[package]:
        root = modules / rule.package
        found = [
            path
            for path in sorted(root.glob(rule.pattern))
            if path.is_file() and not path.name.endswith(rule.skip)
        ]
        if not found:
            raise SystemExit(
                f"{rule.package}: nothing matches {rule.pattern!r} in {modules}.\n"
                f"Install it first: npm install --prefix {package}/.tmp {rule.package}"
            )
        copies += [
            (path, vendor / rule.dest / path.relative_to(root / rule.base))
            for path in found
        ]
    return copies


def refresh(package: str) -> None:
    """Rebuild ``vendor/`` from scratch so files dropped upstream disappear too."""
    copies = _plan_copies(package)
    vendor = _vendor_dir(package)
    shutil.rmtree(vendor, ignore_errors=True)
    for source, destination in copies:
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)

    modules = ROOT / package / ".tmp" / "node_modules"
    npm_packages = {rule.package for rule in PLANS[package]}
    versions = {
        name: json.loads((modules / name / "package.json").read_text())["version"]
        for name in sorted(npm_packages)
    }
    folders = Counter(dest.relative_to(vendor).parts[0] for _, dest in copies)
    print(f"{package}: {len(copies)} files into {vendor.relative_to(ROOT)}")
    print("  " + ", ".join(f"{name} {version}" for name, version in versions.items()))
    counts = ", ".join(f"{name}: {count}" for name, count in sorted(folders.items()))
    print(f"  {counts}")


def main(argv: list[str] | None = None) -> int:
    """Refresh the packages named on the command line, or all of them."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "package",
        nargs="?",
        choices=PLANS,
        help="which package to refresh (default: all of them)",
    )
    args = parser.parse_args(argv)
    for package in [args.package] if args.package else PLANS:
        refresh(package)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
