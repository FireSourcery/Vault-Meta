"""Make wiki figure SVGs transparent and dark-mode aware.

An SVG embedded with ![[x.svg]] is drawn as an image, so it can't see the note's CSS.
It does see `prefers-color-scheme`, so each file gets its own dark-mode rule:
  - drawn figures: the white background <rect> is removed, and in dark mode the whole
    figure is shown colour-inverted with hues kept (invert + hue-rotate)
  - figures rendered from Mermaid are left to render_covers.js, which gives them the
    same rule
No theme colours go into a figure.

Dry run by default. Usage:
  python -I theme_figures.py [--vault PATH] [--apply]
Idempotent: a figure that already carries the marker is skipped.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import tomllib
from collections.abc import Mapping
from pathlib import Path

MARK = "<!-- themed by theme_figures.py -->"
RENDERED = "<!-- rendered by render_covers.js -->"
DARK = ('<style>@media (prefers-color-scheme: dark) { svg { filter: invert(1) hue-rotate(180deg); } }</style>')
WHITE = {"white", "#fff", "#ffffff"}


def theme(svg: str) -> tuple[str, str]:
    """Return (new_svg, note). new_svg == svg when nothing changes."""
    if MARK in svg or RENDERED in svg or 'class="pele' in svg:
        return svg, "skip"
    root = re.search(r"<svg\b[^>]*>", svg)
    if not root:
        return svg, "no <svg>"
    vb = re.search(r'viewBox="\s*([-\d.]+)[ ,]+([-\d.]+)[ ,]+([\d.]+)[ ,]+([\d.]+)\s*"', root.group(0))
    note = "no background found"
    out = svg
    for m in re.finditer(r"<rect\b[^>]*/?>", svg[root.end():]):
        tag = m.group(0)
        fill = re.search(r'fill="([^"]+)"', tag) or re.search(r"fill:\s*([^;\"]+)", tag)
        if not fill or fill.group(1).strip().lower() not in WHITE:
            continue
        w = re.search(r'\bwidth="([^"]+)"', tag)
        h = re.search(r'\bheight="([^"]+)"', tag)
        full = w and h and (w.group(1) == "100%" or (vb and abs(float(w.group(1)) - float(vb.group(3))) < 1)) \
            and (h.group(1) == "100%" or (vb and abs(float(h.group(1)) - float(vb.group(4))) < 1))
        if full:
            s = root.end() + m.start()
            out = svg[:s] + svg[s + len(tag):]
            note = "background removed"
        break  # only the first rect can be the background
    out = re.sub(r"(<svg\b[^>]*>)", lambda r: r.group(1) + DARK, out, count=1)
    return MARK + "\n" + out, note


def meta_marker(folder: Path) -> Path | None:
    """The Meta folder a module vault maps: VAULT_META_DIR in the env block of folder/.claude/settings.local.json."""
    try:
        data = json.loads((folder / ".claude" / "settings.local.json").read_text(encoding="utf-8-sig"))
    except (OSError, ValueError, RecursionError):
        return None
    env = data.get("env") if isinstance(data, dict) else None
    value = env.get("VAULT_META_DIR") if isinstance(env, dict) else None
    return Path(value) if isinstance(value, str) and value.strip() else None


def enclosing_vault(start: Path) -> Path | None:
    """The vault start is in: the nearest folder at or above it that holds Meta/CLAUDE.md or maps Meta (a module vault)."""
    for d in (start, *start.parents):
        if (d / "Meta" / "CLAUDE.md").is_file() or meta_marker(d) is not None:
            return d
    return None


def resolve_vault(arg: str | None, cwd: Path, env: Mapping[str, str], script_dir: Path) -> Path | None:
    """The vault to work on: the argument, the vault cwd is in, $VAULT_ROOT_DIR, the vault holding this script."""
    if arg:
        return Path(arg)
    root = env.get("VAULT_ROOT_DIR", "")
    return enclosing_vault(cwd) or (Path(root) if root.strip() else None) or enclosing_vault(script_dir)


def load_settings(path: Path) -> dict:
    """The TOML at path; if it is missing, the shipped wiki-layout.example.toml, with a note on stderr."""
    try:
        return tomllib.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        example = Path(__file__).resolve().parent.parent / "wiki-layout.example.toml"
        print(f"No {path}: using {example.name}.", file=sys.stderr)
        return tomllib.loads(example.read_text(encoding="utf-8"))


def module_vault_wikis(vault: Path, cfg: dict) -> dict:
    """cfg, or for a module vault (it maps Meta) a copy whose only wiki is the vault's own `wiki/`."""
    return cfg if meta_marker(vault) is None else {**cfg, "wikis": ["wiki"]}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--vault")
    ap.add_argument("--config", default=str(Path(__file__).resolve().parent.parent / "wiki-layout.toml"))
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args(argv)
    a.vault = resolve_vault(a.vault, Path.cwd(), os.environ, Path(__file__).resolve().parent)
    if not a.vault:
        ap.error("no vault: pass --vault, run inside a vault, or set VAULT_ROOT_DIR")
    cfg = module_vault_wikis(a.vault, load_settings(Path(a.config)))
    sys.stdout.reconfigure(encoding="utf-8")
    counts: dict[str, int] = {}
    for w in cfg["wikis"]:
        for f in sorted((Path(a.vault) / w / "figures").glob("*.svg")):
            old = f.read_text(encoding="utf-8")
            new, note = theme(old)
            counts[note] = counts.get(note, 0) + 1
            if note not in ("skip", "background removed"):
                print(f"{note}: {f.relative_to(a.vault).as_posix()}")
            if a.apply and new != old:
                f.write_text(new, encoding="utf-8")
    print(("APPLIED " if a.apply else "DRY RUN ") + str(counts))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
