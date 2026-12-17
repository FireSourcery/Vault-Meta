#!/usr/bin/env python3
"""Mechanical checks for /tidy: a read-only scan of an Obsidian vault.

Finds what has an exact answer (broken links, orphans, missing properties,
index drift, ...) so Claude can spend its effort on the judgment calls. It
reads Markdown and .canvas files and never writes, moves or deletes anything.

    python tidy_check.py [VAULT] [--config FILE] [--json] [--limit N]

VAULT defaults to the vault the current folder is in, then $VAULT_ROOT_DIR,
then the vault holding this script, then the current folder.

Configuration
-------------
Everything about one vault's layout comes from a TOML file: --config FILE, or
else VAULT/.claude/tidy-check.toml. Without one, only the checks that need no
conventions run (wanted pages, broken links, orphans, duplicate names, alias
collisions), and the report lists the rest as not configured.

Paths are relative to the vault root, with / separators. Patterns follow
fnmatch rules, case-insensitively, and * also matches /: "raw/*" covers
everything under raw/, and "*/raw/*" a raw/ folder inside any other folder.

  [scan]        skip, templates, guide_files, drawings, type_key, status_key
  [locked]      paths                 notes Claude may never edit
  [links]       wanted_min_notes, collections
  [orphans]     skip
  [properties]  required, allow_empty, skip
  [domain]      key, hub_folder, hub_suffix, required_types, required_paths, empty_list_ok
  [projects]    type, status, folder, stale_days
  [index]       root, root_pages, not_indexed, domain_pages, domain_index
  [evidence]    concept_types, concept_paths, analysis_types, analysis_paths, evidence_keys
  [reminders]   paths
  [descriptions] key, paths, skip
  [mirror]      pairs, source_key, covers_key, collections
  [suggest]     pages, mention_min_chars, mention_min_words, mention_skip, mirror_key, mirror_section,
                own_notes, own_section, cocite_key, cocite_min_shared, cocite_max_cited

"collections" are folders whose pages are listed through a Base: a single
unresolved link or an unlinked page there is counted as by design, not
reported. "{domain}" in [index] stands for each domain folder: a top-level
folder named like a hub note in [domain] hub_folder, minus hub_suffix. With a
hub_suffix (".domain" for "Motor.domain.md"), notes there without it, such as
a folder note, aren't hubs.

[suggest] finds leads for new links, never fixes in themselves. Each part runs
only when its settings are given:
  pages / mention_*    a page's name or alias written out in another of these
                       pages that doesn't link it ("unlinked mentions")
  mirror_*             the links on one page (mirror_key) and a list section
                       on the page it names (e.g. "## Concepts touched") that
                       should agree but don't
  own_notes            the user's own notes that no concept page (as [evidence]
                       defines one) links, with same-name concept pages
  cocite_*             unlinked pages whose cocite_key links share specific
                       targets; a target named by more than cocite_max_cited
                       pages is too broad to count

mirror_key and cocite_key each name where a page lists its links: a property
("textbook"), a section written with its hashes ("## Sources"), or a list of
both (["## Sources", "textbook"]).
"""

from __future__ import annotations

import argparse
import fnmatch
import itertools
import json
import os
import posixpath
import re
import sys
import time
import tomllib
import unicodedata
from collections import Counter, defaultdict
from collections.abc import Mapping
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from urllib.parse import unquote as url_unquote

CONFIG_NAME = ".claude/tidy-check.toml"
ALWAYS_SKIP_DIRS = {"node_modules"}  # plus every hidden folder (.obsidian, .git, .trash, ...)

DEFAULTS: dict[str, dict] = {
    "scan": {"skip": [], "templates": [], "guide_files": ["CLAUDE.md", "AGENTS.md"],
             "drawings": ["*.excalidraw.md"], "type_key": "type", "status_key": "status"},
    "locked": {"paths": []},
    "links": {"wanted_min_notes": 2, "collections": []},
    "orphans": {"skip": []},
    "properties": {"required": [], "allow_empty": ["tags"], "skip": []},
    "domain": {"key": "", "hub_folder": "", "hub_suffix": "", "required_types": [], "required_paths": [],
               "empty_list_ok": False},
    "projects": {"type": "", "status": "active", "folder": "", "stale_days": 30},
    "index": {"root": "", "root_pages": "", "not_indexed": [], "domain_pages": "", "domain_index": ""},
    "evidence": {"concept_types": [], "concept_paths": [], "analysis_types": [], "analysis_paths": [],
                 "evidence_keys": []},
    "reminders": {"paths": []},
    "descriptions": {"key": "", "paths": [], "skip": []},
    "mirror": {"pairs": [], "source_key": "source", "covers_key": "covers", "collections": []},
    "suggest": {"pages": [], "mention_min_chars": 6, "mention_min_words": 1, "mention_skip": [],
                "mirror_key": "", "mirror_section": "",
                "own_notes": [], "own_section": "", "cocite_key": "", "cocite_min_shared": 2,
                "cocite_max_cited": 8},
}

FM_RE = re.compile(r"\A﻿?---[ \t]*\r?\n(.*?)^(?:---|\.\.\.)[ \t]*\r?$\n?", re.S | re.M)
KEY_RE = re.compile(r"^([A-Za-z0-9_][^:]*?):(?:[ \t]+(.*?))?[ \t]*$")
FENCE_RE = re.compile(r"^[ \t]{0,3}(`{3,}|~{3,})")
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
WIKILINK_RE = re.compile(r"(!?)\[\[([^\[\]\n]+?)\]\]")
MDLINK_RE = re.compile(r"(!?)\[(?:[^\[\]\n]|\[[^\]\n]*\])*\]\(\s*(<[^>\n]+>|[^)\s]+)(?:\s+[\"'(][^)\n]*)?\s*\)")
SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")
TASK_DONE_RE = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+\[[xX]\]\s*(.*)$")
HEADING_RE = re.compile(r"^(#{1,6})[ \t]+(.+?)[ \t#]*$")
LINKISH_RE = re.compile(r"!?\[\[[^\]\n]*\]\]|!?\[[^\]\n]*\]\([^)\n]*\)")
URL_RE = re.compile(r"\b[a-zA-Z][a-zA-Z0-9+.-]*://\S+")


def norm(s: str) -> str:
    return unicodedata.normalize("NFC", s).lower()


def matches(rel: str, patterns: list[str]) -> bool:
    r = norm(rel)
    return any(fnmatch.fnmatchcase(r, norm(p)) for p in patterns)


def basename(rel: str) -> str:
    return rel.rsplit("/", 1)[-1]


def stem(rel: str) -> str:
    return posixpath.splitext(basename(rel))[0]


# ── Configuration ───────────────────────────────────────────────────────────
def load_config(vault: str, path: str | None) -> tuple[dict, str | None, list[str]]:
    cfg = {section: dict(values) for section, values in DEFAULTS.items()}
    source = os.path.normpath(path or os.path.join(vault, CONFIG_NAME))
    if not os.path.isfile(source):
        if path:
            raise SystemExit(f"Config file not found: {path}")
        return cfg, None, []
    with open(source, "rb") as fh:
        data = tomllib.load(fh)
    unknown = []
    for section, values in data.items():
        if section not in cfg or not isinstance(values, dict):
            unknown.append(section)
            continue
        for key, value in values.items():
            if key not in cfg[section]:
                unknown.append(f"{section}.{key}")
            else:
                cfg[section][key] = value
    return cfg, source, unknown


# ── Frontmatter (the YAML subset Obsidian properties use) ───────────────────
def unquote(s: str) -> str:
    s = s.strip()
    if len(s) >= 2 and s[0] == s[-1] and s[0] in "'\"":
        s = s[1:-1]
    return s


def parse_flow_list(s: str) -> list[str]:
    items, cur, quote = [], "", None
    for ch in s.strip()[1:-1]:
        if quote:
            cur += ch
            if ch == quote:
                quote = None
        elif ch in "'\"":
            quote = ch
            cur += ch
        elif ch == ",":
            items.append(cur)
            cur = ""
        else:
            cur += ch
    items.append(cur)
    return [unquote(i) for i in items if i.strip()]


def top_level_key(line: str) -> str | None:
    if not line or line[0] in " \t-#":
        return None
    m = KEY_RE.match(line)
    return m.group(1).strip() if m else None


def parse_props(fm: str) -> dict:
    props: dict = {}
    key = None
    for line in fm.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line[0] not in " \t-":
            m = KEY_RE.match(line)
            if not m:
                key = None
                continue
            key, val = m.group(1).strip(), (m.group(2) or "")
            if val == "":
                props[key] = None  # a block list or map may follow
            elif val.startswith("[") and val.endswith("]"):
                props[key] = parse_flow_list(val)
            elif val[:1] in "|>" and len(val) <= 2:
                props[key] = ""  # block scalar; its text isn't needed here
            else:
                props[key] = unquote(val)
        elif key is not None:
            s = line.strip()
            if s == "-" or s.startswith("- "):
                if not isinstance(props.get(key), list):
                    props[key] = []
                props[key].append(unquote(s[1:].strip()))
    return props


def as_list(v) -> list[str]:
    if v is None or v == "":
        return []
    return v if isinstance(v, list) else [v]


# ── Notes and links ─────────────────────────────────────────────────────────
@dataclass
class Link:
    line: int
    raw: str
    target: str
    kind: str  # wiki | embed | markdown | property
    text: str
    key: str = ""  # the property holding a property link


@dataclass
class Note:
    rel: str
    props: dict | None
    links: list[Link] = field(default_factory=list)
    checked: list[tuple[int, str]] = field(default_factory=list)


def clean_wikilink(raw: str) -> str:
    t = raw.split("|", 1)[0].rstrip("\\").strip()  # [[a\|b]] inside a table
    return t.split("#", 1)[0].strip()  # #heading and #^block


def parse_note(vault: str, rel: str, want_tasks: bool) -> Note:
    with open(os.path.join(vault, rel), encoding="utf-8", errors="replace") as fh:
        text = fh.read()
    note = Note(rel, None)
    body, first_body_line = text, 1
    m = FM_RE.match(text)
    if m:
        fm = m.group(1)
        note.props = parse_props(fm)
        body = text[m.end():]
        first_body_line = text[:m.end()].count("\n") + 1
        key = ""
        for i, line in enumerate(fm.splitlines()):
            key = top_level_key(line) or key
            for lm in WIKILINK_RE.finditer(line):
                note.links.append(Link(i + 2, lm.group(2), clean_wikilink(lm.group(2)), "property",
                                       line.strip()[:160], key))
    fence = None
    for i, line in enumerate(body.splitlines()):
        n = first_body_line + i
        f = FENCE_RE.match(line)
        if fence:
            if f and f.group(1)[0] == fence[0] and len(f.group(1)) >= len(fence):
                fence = None
            continue
        if f:
            fence = f.group(1)
            continue
        scan = INLINE_CODE_RE.sub(lambda x: " " * len(x.group()), line)
        for lm in WIKILINK_RE.finditer(scan):
            note.links.append(Link(n, lm.group(2), clean_wikilink(lm.group(2)),
                                   "embed" if lm.group(1) else "wiki", line.strip()[:160]))
        for lm in MDLINK_RE.finditer(scan):
            target = lm.group(2).strip("<>")
            if SCHEME_RE.match(target) or target.startswith("#"):
                continue
            target = url_unquote(target.split("#", 1)[0])
            if target:
                note.links.append(Link(n, lm.group(2), target, "markdown", line.strip()[:160]))
        if want_tasks:
            tm = TASK_DONE_RE.match(scan)
            if tm:
                note.checked.append((n, tm.group(1).strip()))
    return note


def body_lines(vault: str, rel: str) -> list[str]:
    """The note's lines with the frontmatter blanked, so list index + 1 is the line number."""
    with open(os.path.join(vault, rel), encoding="utf-8", errors="replace") as fh:
        text = fh.read()
    m = FM_RE.match(text)
    lines = text.splitlines()
    n = text[:m.end()].count("\n") if m else 0
    return [""] * n + lines[n:]


def prose_lines(lines: list[str]) -> list[str]:
    """Lines with code, links, URLs and H1 titles blanked out: only text a reader sees as plain words."""
    out, fence = [], None
    for line in lines:
        if line.startswith("# "):
            out.append("")
            continue
        f = FENCE_RE.match(line)
        if fence:
            if f and f.group(1)[0] == fence[0] and len(f.group(1)) >= len(fence):
                fence = None
            out.append("")
            continue
        if f:
            fence = f.group(1)
            out.append("")
            continue
        out.append(URL_RE.sub(" ", LINKISH_RE.sub(" ", INLINE_CODE_RE.sub(" ", line))))
    return out


def section_targets(lines: list[str], heading: str) -> list[str] | None:
    """Wikilink targets under the heading named `heading`, or None when there's no such heading."""
    want, level, found = norm(heading.strip()), None, None
    for line in lines:
        h = HEADING_RE.match(line)
        if h:
            if level is not None and len(h.group(1)) <= level:
                break
            if level is None and norm(h.group(2).strip()) == want:
                level, found = len(h.group(1)), []
            continue
        if level is not None:
            found += [clean_wikilink(m.group(2)) for m in WIKILINK_RE.finditer(line)]
    return found


def spec_text(spec) -> str:
    """Where a [suggest] key looks, for the report: `sources:`, `## Sources`, or both."""
    parts = [spec] if isinstance(spec, str) else list(spec or [])
    return " or ".join(f"`{s}`" if s.startswith("#") else f"`{s}:`" for s in parts)


def name_key(s: str) -> str:
    """Compare note names loosely: case, and _ - or spaces between words, don't matter."""
    return re.sub(r"[\s_\-]+", " ", norm(s)).strip()


def word_re(name: str) -> re.Pattern:
    # Not inside a longer word, and not the start of a version ("GPT Image 2" in "GPT Image 2.5")
    return re.compile(r"(?<![\w-])" + re.escape(norm(name)) + r"(?![\w-]|\.\w)")


class Resolver:
    """Resolves link targets the way Obsidian does: by file name, or by path."""

    def __init__(self, files: list[str]):
        self.paths = {norm(r): r for r in files}
        self.by_name: dict[str, list[str]] = defaultdict(list)
        for r in files:
            self.by_name[norm(basename(r))].append(r)

    @staticmethod
    def _pick(hits: list[str], src: str) -> list[str]:
        src_dir = posixpath.dirname(src)
        return sorted(hits, key=lambda h: (posixpath.dirname(h) != src_dir, h.count("/"), h))

    def resolve(self, target: str, src: str, kind: str) -> list[str]:
        t = norm(target).replace("\\", "/").strip()
        if not t:
            return [src]
        if t.endswith(".md"):
            t = t[:-3]
        for cand in (t + ".md", t):
            if "/" in cand or kind == "markdown":
                rel_join = posixpath.normpath(posixpath.join(posixpath.dirname(norm(src)), cand))
                for p in (rel_join, cand.lstrip("/")):
                    if p in self.paths:
                        return [self.paths[p]]
                name = basename(cand)
                if "/" in cand:
                    hits = [h for h in self.by_name.get(name, []) if norm(h).endswith("/" + cand.lstrip("/"))]
                else:
                    hits = self.by_name.get(name, [])
            else:
                hits = self.by_name.get(cand, [])
            if hits:
                return self._pick(hits, src)
        return []


# ── The scan ────────────────────────────────────────────────────────────────
def list_files(vault: str, skip: list[str]) -> list[str]:
    files = []
    for dirpath, dirnames, filenames in os.walk(vault):
        reldir = os.path.relpath(dirpath, vault).replace(os.sep, "/")
        prefix = "" if reldir == "." else reldir + "/"
        dirnames[:] = sorted(d for d in dirnames if not d.startswith(".") and d not in ALWAYS_SKIP_DIRS
                             and not matches(prefix + d + "/", skip))
        files.extend(prefix + f for f in sorted(filenames)
                     if not f.startswith(".") and not matches(prefix + f, skip))
    return files


def mtime(vault: str, rel: str) -> float:
    try:
        return os.stat(os.path.join(vault, rel)).st_mtime
    except OSError:
        return 0.0


MIRROR_EMPTY = ("misplaced", "stale_covers", "nested_covers", "reserved", "unresolved", "waiting", "no_book_page")
MIRROR_LABELS = {"stale_covers": "stale covers", "waiting": "pages waiting on a cover page",
                 "nested_covers": "nested covers", "reserved": "reserved raw folder names",
                 "unresolved": "sources that can't be placed",
                 "no_book_page": "raw files with several pages and no book page"}


def mirror_summary(m: dict) -> str:
    """The report's one-line count for [mirror]: pages to move, then any other finding that isn't zero."""
    parts = [f"{len(m['misplaced'])} pages to move"]
    parts += [f"{len(m[k])} {label}" for k, label in MIRROR_LABELS.items() if m[k]]
    return ", ".join(parts)
WIKILINK_TARGET_RE = re.compile(r"\[\[([^\]|#]+)")


def mirror_check(files: list[str], notes: dict, R: Resolver, cfg: dict, domain_folders: list[str]) -> dict:
    """Where each source page belongs: at the mirror of the raw folder it was ingested from.

    `pairs` maps a raw root to its sources root ("{domain}" stands for each domain folder). A cover page
    (`covers_key`: a folder relative to its raw root) marks an ingested folder: it sits at that folder's
    mirror, and pages from anywhere inside the folder sit there too, flat. Any other page sits at the
    mirror of its raw file's folder, found through the first entry of `source_key`. Folders named in
    `collections` hold pages with nothing behind them in raw: they're skipped, and a raw folder with one
    of those names is reported, since its pages would vanish into the collection.

    A raw file with several pages, such as a textbook with a page per chapter, gets a folder of its own
    inside that mirror, named after its book page: the page named like its own folder there, or else
    the one page that links all the others. With neither, the file is reported under `no_book_page`
    and its pages aren't placed."""
    out: dict[str, list] = {k: [] for k in MIRROR_EMPTY}
    pairs: list[tuple[str, str]] = []
    for raw_root, src_root in cfg["pairs"]:
        if "{domain}" in raw_root or "{domain}" in src_root:
            pairs += [(raw_root.format(domain=d), src_root.format(domain=d)) for d in domain_folders]
        else:
            pairs.append((raw_root, src_root))
    pairs = [(r.strip("/"), s.strip("/")) for r, s in pairs]
    colls = {norm(c) for c in cfg["collections"]}
    skey, ckey = cfg["source_key"], cfg["covers_key"]

    def inside(rel: str, root: str) -> str | None:
        """rel's path below root/, or None when it isn't below it."""
        return rel[len(root) + 1:] if norm(rel).startswith(norm(root) + "/") else None

    # Every folder under each raw root that holds a file, relative to the root (by normalized name)
    folders: dict[str, dict[str, str]] = {}
    for raw_root, _ in pairs:
        found: dict[str, str] = {}
        for f in files:
            below = inside(f, raw_root)
            if below is None:
                continue
            parts = below.split("/")[:-1]
            for i in range(1, len(parts) + 1):
                d = "/".join(parts[:i])
                found.setdefault(norm(d), d)
        folders[raw_root] = found
        out["reserved"] += sorted(f"{raw_root}/{d}" for k, d in found.items() if "/" not in d and k in colls)

    def mirror_of(src_root: str, folder: str) -> str:
        return f"{src_root}/{folder}" if folder else src_root

    # Source pages under each sources root, collections left out
    pages: list[tuple[str, str, str]] = []
    for raw_root, src_root in pairs:
        for rel in sorted(notes):
            below = inside(rel, src_root)
            if below is None or not rel.lower().endswith(".md"):
                continue
            if "/" in below and norm(below.split("/")[0]) in colls:
                continue
            pages.append((rel, raw_root, src_root))

    def first_value(rel: str, key: str) -> str:
        v = (notes[rel].props or {}).get(key)
        if isinstance(v, list):
            v = next((x for x in v if str(x).strip()), "")
        return str(v or "").strip()

    # Cover pages, and the raw folder each one covers; a moved folder is found again by its last name
    covered: dict[tuple[str, str], str] = {}  # (raw root, normalized folder) -> cover page
    cover_of: dict[str, tuple[str, str, str]] = {}  # cover page -> (raw root, sources root, folder)
    held: dict[str, str] = {}  # normalized folder of a cover that can't be placed -> that cover page
    for rel, raw_root, src_root in pages:
        val = first_value(rel, ckey).strip("/")
        if not val:
            continue
        if norm(val) in folders[raw_root]:
            target = (raw_root, src_root, folders[raw_root][norm(val)])
        else:
            name = norm(val.split("/")[-1])
            hits = [(r, s, d) for r, s in pairs for d in sorted(folders[r].values()) if norm(d.split("/")[-1]) == name]
            out["stale_covers"].append({"page": rel, "covers": val,
                                        "found": [d if r == raw_root else f"{r}/{d}" for r, _, d in hits]})
            if len(hits) != 1:
                held[norm(posixpath.dirname(rel))] = rel  # its pages wait until `covers` is fixed
                continue
            target = hits[0]
        cover_of[rel] = target
        covered[(target[0], norm(target[2]))] = rel

    def unit(raw_root: str, folder: str) -> tuple[str, str | None]:
        """The outermost covered folder containing `folder` (or `folder` itself), and its cover page."""
        parts = folder.split("/") if folder else []
        for i in range(1, len(parts) + 1):
            pre = "/".join(parts[:i])
            if (raw_root, norm(pre)) in covered:
                return pre, covered[(raw_root, norm(pre))]
        return folder, None

    def raw_pair(rel: str) -> tuple[str, str] | None:
        return next(((r, s) for r, s in pairs if inside(rel, r) is not None), None)

    def book_page(group: list[str], base: str) -> str | None:
        """The name of the page for the whole source among `group`, the pages of one raw file."""
        for p in group:  # already the folder note of a folder directly in `base`
            d = posixpath.dirname(p)
            if norm(posixpath.dirname(d)) == norm(base) and norm(basename(d)) == norm(stem(p)):
                return stem(p)
        linking = []
        for p in group:  # else the one page that links every other page of the file
            targets = {hits[0] for L in notes[p].links if (hits := R.resolve(L.target, p, L.kind))}
            if all(q in targets for q in group if q != p):
                linking.append(p)
        return stem(linking[0]) if len(linking) == 1 else None

    placed: list[tuple[str, str]] = []  # (page, the folder it belongs in)
    by_file: dict[str, list[str]] = defaultdict(list)  # raw file -> the pages compiled from it
    base_of: dict[str, str] = {}  # raw file -> the mirror of its folder
    for rel, raw_root, src_root in pages:
        if rel in cover_of:
            r, s, folder = cover_of[rel]
            outer, outer_page = unit(r, folder)
            if outer_page and outer_page != rel:
                out["nested_covers"].append({"page": rel, "inside": outer_page})
            placed.append((rel, mirror_of(s, outer)))
        else:
            if first_value(rel, ckey):
                continue  # a cover whose folder couldn't be found: reported under stale_covers
            here = norm(posixpath.dirname(rel))
            waiting_on = next((c for d, c in held.items() if here == d or here.startswith(d + "/")), None)
            if waiting_on:
                out["waiting"].append({"page": rel, "cover": waiting_on})
                continue  # placed only once its cover page points at a folder again
            entry = first_value(rel, skey)
            m = WIKILINK_TARGET_RE.search(entry)
            target = clean_wikilink(m.group(1)) if m else entry
            if not target or (not m and SCHEME_RE.match(target) and not target[1:3] == ":/"):
                continue  # no source, or a URL
            hits = R.resolve(target, rel, "wiki")
            if len(hits) > 1:
                out["unresolved"].append({"page": rel, "source": target, "reason": "ambiguous"})
                continue
            if not hits:
                if m or "/" in target or "." in basename(target):
                    out["unresolved"].append({"page": rel, "source": target, "reason": "not found"})
                continue
            pair = raw_pair(hits[0])
            if pair is None:
                continue  # a source outside raw/, such as a Thinking note
            r, s = pair
            by_file[hits[0]].append(rel)
            base_of[hits[0]] = mirror_of(s, unit(r, posixpath.dirname(inside(hits[0], r)))[0])

    # A raw file with several pages: they share a folder of their own, named after the book page
    for raw_file, group in sorted(by_file.items()):
        base = base_of[raw_file]
        if len(group) == 1:
            placed.append((group[0], base))
            continue
        name = book_page(group, base)
        if name is None:
            out["no_book_page"].append({"source": raw_file, "expected": base, "pages": sorted(group)})
            continue
        placed += [(p, f"{base}/{name}") for p in group]

    for rel, expected in sorted(placed):
        now = posixpath.dirname(rel)
        if norm(now) != norm(expected):
            out["misplaced"].append({"page": rel, "now": now, "expected": expected})
    return out


def run(vault: str, cfg: dict, stale_days: int | None) -> dict:
    t0 = time.time()
    scan, links_cfg, props_cfg, dom, proj, idx_cfg, ev, rem = (
        cfg["scan"], cfg["links"], cfg["properties"], cfg["domain"], cfg["projects"],
        cfg["index"], cfg["evidence"], cfg["reminders"])
    type_key, status_key = scan["type_key"], scan["status_key"]
    guides = {norm(g) for g in scan["guide_files"]}

    files = list_files(vault, scan["skip"])
    md_files = [f for f in files if f.lower().endswith(".md")]
    notes = {rel: parse_note(vault, rel, matches(rel, rem["paths"])) for rel in md_files}
    R = Resolver(files)

    def ntype(rel: str) -> str:
        return str((notes[rel].props or {}).get(type_key) or "").strip().lower()

    def locked(rel: str) -> bool:
        return matches(rel, cfg["locked"]["paths"])

    def template(rel: str) -> bool:
        return matches(rel, scan["templates"])

    def not_a_note(rel: str) -> bool:  # guides, drawings and templates aren't checked as notes
        return norm(basename(rel)) in guides or matches(rel, scan["drawings"]) or template(rel)

    def collection(rel: str) -> bool:
        return matches(rel, links_cfg["collections"])

    # Resolve every link
    out: dict[str, set] = defaultdict(set)
    inc: dict[str, set] = defaultdict(set)
    broken, ambiguous = [], Counter()
    for note in notes.values():
        for L in note.links:
            hits = R.resolve(L.target, note.rel, L.kind)
            if not hits:
                broken.append((note.rel, L))
                continue
            if len(hits) > 1:
                ambiguous[norm(L.target)] += 1
            if hits[0] != note.rel:
                out[note.rel].add(hits[0])
                inc[hits[0]].add(note.rel)
    for rel in (f for f in files if f.lower().endswith(".canvas")):
        try:
            with open(os.path.join(vault, rel), encoding="utf-8") as fh:
                nodes = json.load(fh).get("nodes", [])
        except (OSError, ValueError):
            continue
        for node in nodes:
            if node.get("type") == "file" and node.get("file"):
                hits = R.resolve(node["file"], rel, "markdown")
                if hits:
                    inc[hits[0]].add(rel)

    # Wanted pages and broken links. A name that enough notes link without a
    # page is a wanted page; a lone unresolved link on a collection page is by
    # design; links from locked notes never make a page wanted.
    broken = [(src, L) for src, L in broken if not template(src)]
    linkers: dict[str, set] = defaultdict(set)
    display: dict[str, str] = {}
    for src, L in broken:
        if not locked(src):
            linkers[norm(L.target)].add(src)
            display.setdefault(norm(L.target), L.target)
    other_files = [f for f in files if not f.lower().endswith(".md")]

    def files_named_like(key: str) -> list[str]:
        return [f for f in other_files if norm(stem(f)).startswith(key)][:3]

    wanted_keys = {k for k, srcs in linkers.items() if len(srcs) >= links_cfg["wanted_min_notes"]}
    wanted = sorted(({"name": display[k], "notes": sorted(linkers[k]), "files_named_like_it": files_named_like(k)}
                     for k in wanted_keys), key=lambda w: (-len(w["notes"]), w["name"].lower()))
    broken_out, collection_unresolved = [], 0
    for src, L in broken:
        if norm(L.target) in wanted_keys:
            continue
        if collection(src):
            collection_unresolved += 1
            continue
        broken_out.append({"note": src, "line": L.line, "link": L.raw, "kind": L.kind, "locked": locked(src)})

    # Orphans (collection pages are reached through their Base, so they're counted, not listed)
    orphan_all = sorted(rel for rel in notes if not not_a_note(rel) and not matches(rel, cfg["orphans"]["skip"])
                        and not out[rel] and not inc[rel])
    orphans = [{"note": o, "locked": locked(o)} for o in orphan_all if not collection(o)]

    # Missing properties, including the domain property where it's required
    not_configured = []
    missing, empty_domain = [], 0
    check_props, check_domain = bool(props_cfg["required"]), bool(dom["key"])
    if not check_props:
        not_configured.append("missing properties")
    if not check_domain:
        not_configured.append("domain property")
    if check_props or check_domain:
        for rel, note in notes.items():
            if locked(rel) or not_a_note(rel) or matches(rel, props_cfg["skip"]):
                continue
            p = note.props or {}
            allow_empty = set(props_cfg["allow_empty"])
            gaps = [k for k in props_cfg["required"]
                    if k not in p or (k not in allow_empty and not str(p.get(k) or "").strip())]
            if check_domain and (ntype(rel) in {t.lower() for t in dom["required_types"]}
                                 or matches(rel, dom["required_paths"])):
                if dom["key"] not in p:
                    gaps.append(dom["key"])
                elif not as_list(p.get(dom["key"])):
                    if dom["empty_list_ok"]:
                        empty_domain += 1
                    else:
                        gaps.append(dom["key"])
            if gaps:
                missing.append({"note": rel, "missing": gaps, "no_frontmatter": note.props is None})

    # Missing descriptions: pages under [descriptions] paths whose `key` property is missing or empty
    desc_cfg = cfg["descriptions"]
    missing_desc: list[str] = []
    if desc_cfg["key"] and desc_cfg["paths"]:
        for rel, note in notes.items():
            if (not matches(rel, desc_cfg["paths"]) or matches(rel, desc_cfg["skip"])
                    or locked(rel) or not_a_note(rel)):
                continue
            if not str((note.props or {}).get(desc_cfg["key"]) or "").strip():
                missing_desc.append(rel)
        missing_desc.sort()
    else:
        not_configured.append("missing descriptions")

    # Stale projects
    stale = []
    if proj["type"]:
        days_limit = stale_days if stale_days is not None else proj["stale_days"]
        now = time.time()
        for rel, note in notes.items():
            p = note.props or {}
            if ntype(rel) != proj["type"].lower() or str(p.get(status_key) or "").strip().lower() != proj["status"].lower():
                continue
            folder = posixpath.dirname(rel)
            if proj["folder"] and folder.startswith(proj["folder"].rstrip("/") + "/"):
                last = max(mtime(vault, f) for f in files if f.startswith(folder + "/"))
            else:
                last = mtime(vault, rel)
            days = int((now - last) // 86400)
            if days >= days_limit:
                stale.append({"note": rel, "last_touched": datetime.fromtimestamp(last).strftime("%Y-%m-%d"),
                              "days": days})
        stale.sort(key=lambda s: -s["days"])
    else:
        not_configured.append("stale projects")

    # Index drift
    domain_folders: list[str] = []
    if dom["hub_folder"]:
        hub_prefix = dom["hub_folder"].rstrip("/") + "/"
        hubs = {stem(f).removesuffix(dom["hub_suffix"]) for f in md_files
                if f.startswith(hub_prefix) and "/" not in f[len(hub_prefix):]
                and stem(f).endswith(dom["hub_suffix"])}
        domain_folders = sorted({f.split("/", 1)[0] for f in files if "/" in f} & hubs)
    missing_from_index, missing_indexes, index_nowhere, collection_pages = [], [], [], 0
    index_files: set[str] = set()
    if idx_cfg["root"]:
        root = idx_cfg["root"]
        scopes = [(idx_cfg["root_pages"], root)]
        if idx_cfg["domain_pages"] and idx_cfg["domain_index"]:
            scopes += [(idx_cfg["domain_pages"].format(domain=d), idx_cfg["domain_index"].format(domain=d))
                       for d in domain_folders]
        skip_names = {norm(n) for n in idx_cfg["not_indexed"]}
        for prefix, index in scopes:
            pages = [f for f in md_files if f.startswith(prefix)]
            if not pages:
                continue
            if index not in notes:
                missing_indexes.append(index)
                continue
            for f in pages:
                if f == index or norm(basename(f)) in skip_names or not_a_note(f):
                    continue
                if collection(f):
                    collection_pages += 1
                elif f not in out[index]:
                    missing_from_index.append({"page": f, "index": index})
            if index != root and root in notes and index not in out[root]:
                missing_from_index.append({"page": index, "index": root})
        index_files = {i for _, i in scopes}
        index_nowhere = [{"note": src, "line": L.line, "link": L.raw} for src, L in broken if src in index_files]
    else:
        not_configured.append("index drift")

    # Misplaced sources: source pages that aren't at the mirror of their raw folder
    if cfg["mirror"]["pairs"]:
        sources_mirror = mirror_check(files, notes, R, cfg["mirror"], domain_folders)
    else:
        sources_mirror = {k: [] for k in MIRROR_EMPTY}
        not_configured.append("misplaced sources")

    # Evidence-leak candidates: concept pages that link an analysis
    leaks = []
    if (ev["concept_types"] or ev["concept_paths"]) and (ev["analysis_types"] or ev["analysis_paths"]):
        ctypes, atypes = {t.lower() for t in ev["concept_types"]}, {t.lower() for t in ev["analysis_types"]}
        evidence_keys = set(ev["evidence_keys"])
        for rel, note in notes.items():
            if not (ntype(rel) in ctypes or matches(rel, ev["concept_paths"])):
                continue
            for L in note.links:
                hits = R.resolve(L.target, rel, L.kind)
                if hits and hits[0] != rel and hits[0] in notes and (
                        ntype(hits[0]) in atypes or matches(hits[0], ev["analysis_paths"])):
                    leaks.append({"concept": rel, "analysis": hits[0], "line": L.line,
                                  "as_evidence": L.kind == "property" and L.key in evidence_keys,
                                  "where": f"`{L.key}:`" if L.kind == "property" else f"line {L.line}",
                                  "context": L.text})
    else:
        not_configured.append("evidence leaks")

    # Done reminders
    done = [{"note": rel, "line": n, "text": t} for rel, note in notes.items() for n, t in note.checked]
    if not rem["paths"]:
        not_configured.append("done reminders")

    # Duplicate note names (links to them are ambiguous) and alias collisions
    by_stem: dict[str, list[str]] = defaultdict(list)
    for f in md_files:
        if not not_a_note(f):
            by_stem[norm(stem(f))].append(f)
    dupes = [{"name": stem(v[0]), "notes": v, "ambiguous_links": ambiguous.get(k, 0)}
             for k, v in sorted(by_stem.items()) if len(v) > 1]
    claims: dict[str, set] = defaultdict(set)
    for rel, note in notes.items():
        if not not_a_note(rel):
            for a in as_list((note.props or {}).get("aliases")):
                if a.strip():
                    claims[norm(a.strip())].add(rel)
    collisions = []
    for key, owners in sorted(claims.items()):
        everyone = sorted(set(owners) | set(by_stem.get(key, [])))
        if len(everyone) > 1:
            collisions.append({"name": key, "notes": everyone})

    # Suggested links: leads for Claude to judge and propose, never fixes in themselves
    sug = cfg["suggest"]
    ctypes_all = {t.lower() for t in ev["concept_types"]}

    def is_concept(rel: str) -> bool:
        return not not_a_note(rel) and (ntype(rel) in ctypes_all or matches(rel, ev["concept_paths"]))

    def aliases(rel: str) -> list[str]:
        return [a.strip() for a in as_list((notes[rel].props or {}).get("aliases")) if a.strip()]

    lines_cache: dict[str, list[str]] = {}

    def lines_of(rel: str) -> list[str]:
        if rel not in lines_cache:
            lines_cache[rel] = body_lines(vault, rel)
        return lines_cache[rel]

    def property_targets(key: str) -> dict[str, set]:
        """page -> the pages its `key` property links to."""
        found: dict[str, set] = defaultdict(set)
        for rel, note in notes.items():
            if not_a_note(rel) or collection(rel):
                continue
            for L in note.links:
                if L.kind == "property" and L.key == key:
                    hits = R.resolve(L.target, rel, L.kind)
                    if hits and hits[0] != rel:
                        found[rel].add(hits[0])
        return found

    def link_targets(spec) -> dict[str, set]:
        """page -> the pages it links in `spec`: a property, a "## Section" of a page in
        [suggest] pages, or a list of both."""
        found: dict[str, set] = defaultdict(set)
        for one in ([spec] if isinstance(spec, str) else list(spec or [])):
            if not one.startswith("#"):
                for rel, ts in property_targets(one).items():
                    found[rel] |= ts
                continue
            heading = one.lstrip("#").strip()
            for rel in notes:
                if not_a_note(rel) or collection(rel) or not (sug["pages"] and matches(rel, sug["pages"])):
                    continue
                for x in section_targets(lines_of(rel), heading) or []:
                    hits = R.resolve(x, rel, "wiki")
                    if hits and hits[0] != rel:
                        found[rel].add(hits[0])
        return found

    min_chars = sug["mention_min_chars"]

    def searchable(name: str) -> bool:  # long enough, and enough words, not to match ordinary prose
        return len(name) >= min_chars and len(name_key(name).split()) >= sug["mention_min_words"]

    scope =[r for r in md_files if sug["pages"] and matches(r, sug["pages"]) and not collection(r)
             and not not_a_note(r) and r not in index_files and norm(basename(r)) not in
             {norm(n) for n in idx_cfg["not_indexed"]}]

    # Unlinked mentions: a page's name or alias written out in another page that doesn't link it
    mentions = []
    if scope:
        needles = []
        for t in scope:
            if not matches(t, sug["mention_skip"]):
                for name in {stem(t), *aliases(t)}:
                    if searchable(name):
                        needles.append((norm(name), word_re(name), t, name))
        needles.sort(key=lambda n: -len(n[0]))  # longest first: "Final Fantasy VII" claims its words
        for page in scope:
            prose = prose_lines(lines_of(page))
            blob = norm("\n".join(prose))
            taken: list[tuple[int, int]] = []
            seen = set()
            for needle, rx, t, name in needles:
                if needle not in blob:
                    continue
                spans = [m.span() for m in rx.finditer(blob)
                         if not any(a <= m.start() and m.end() <= b for a, b in taken)]
                if not spans:
                    continue
                taken += spans
                if t == page or t in out[page] or t in seen:
                    continue
                seen.add(t)
                line = blob.count("\n", 0, spans[0][0]) + 1
                mentions.append({"page": page, "target": t, "name": name, "line": line,
                                 "context": prose[line - 1].strip()[:160]})
    else:
        not_configured.append("unlinked mentions")

    # Two-sided lists: `mirror_key:` on one page vs "## mirror_section" on the page it names
    mirror = []
    if sug["mirror_key"] and sug["mirror_section"]:
        cited_by: dict[str, set] = defaultdict(set)
        for rel, targets in link_targets(sug["mirror_key"]).items():
            for t in targets:
                cited_by[t].add(rel)
        for t in sorted(set(cited_by) | set(scope)):
            if t not in notes or not_a_note(t):
                continue
            listed_raw = section_targets(lines_of(t), sug["mirror_section"])
            if listed_raw is None:
                continue
            listed = {h[0] for h in (R.resolve(x, t, "wiki") for x in listed_raw) if h and h[0] != t and h[0] in notes}
            a, b = sorted(listed - cited_by[t]), sorted(cited_by[t] - listed)
            if a or b:
                mirror.append({"page": t, "listed_not_naming_it": a, "naming_it_not_listed": b})
        mirror.sort(key=lambda m: -(len(m["listed_not_naming_it"]) + len(m["naming_it_not_listed"])))
    else:
        not_configured.append("two-sided lists")

    # The user's own notes that no concept page links
    own_unlinked, own_checked = [], 0
    if sug["own_notes"] and (ev["concept_types"] or ev["concept_paths"]):
        concepts = [r for r in md_files if is_concept(r)]
        by_name: dict[str, set] = defaultdict(set)
        for c in concepts:
            for name in {stem(c), *aliases(c)}:
                by_name[name_key(name)].add(c)
        concept_res = [(c, word_re(stem(c))) for c in concepts if searchable(stem(c))]
        own = [r for r in md_files if matches(r, sug["own_notes"]) and not not_a_note(r)]
        own_checked = len(own)
        concept_set = set(concepts)
        for r in own:
            if inc[r] & concept_set:
                continue
            blob = norm(" ".join(prose_lines(lines_of(r))))
            named = Counter({c: len(rx.findall(blob)) for c, rx in concept_res if norm(stem(c)) in blob})
            own_unlinked.append({"note": r, "same_name": sorted(by_name.get(name_key(stem(r)), set())),
                                 "mentions": [c for c, n in named.most_common(3) if n]})
    else:
        not_configured.append("own notes")

    # Pages that share specific sources but don't link each other
    pairs, broad = [], 0
    if sug["cocite_key"]:
        srcs = link_targets(sug["cocite_key"])
        naming = Counter(s for ss in srcs.values() for s in ss)
        broad = sum(1 for n in naming.values() if n > sug["cocite_max_cited"])
        by_source: dict[str, list] = defaultdict(list)
        for page, ss in srcs.items():
            for s in ss:
                if naming[s] <= sug["cocite_max_cited"]:
                    by_source[s].append(page)
        shared: Counter = Counter()
        for pages in by_source.values():
            shared.update(itertools.combinations(sorted(pages), 2))
        pairs = sorted(({"a": a, "b": b, "shared": k} for (a, b), k in shared.items()
                        if k >= sug["cocite_min_shared"] and b not in out[a] and a not in out[b]),
                       key=lambda p: (-p["shared"], p["a"], p["b"]))
    else:
        not_configured.append("shared sources")

    return {
        "vault": vault,
        "scanned": {"notes": len(md_files), "files": len(files), "seconds": round(time.time() - t0, 1),
                    "date": datetime.now().strftime("%Y-%m-%d"), "domain_folders": domain_folders},
        "not_configured": not_configured,
        "wanted_pages": wanted,
        "broken_links": broken_out,
        "orphans": orphans,
        "by_design": {"collection_unresolved_links": collection_unresolved,
                      "collection_orphans": len(orphan_all) - len(orphans),
                      "empty_domain": empty_domain},
        "missing_properties": missing,
        "missing_descriptions": missing_desc,
        "mirror": sources_mirror,
        "stale_projects": stale,
        "index_drift": {"missing_from_index": missing_from_index, "index_links_nowhere": index_nowhere,
                        "missing_indexes": missing_indexes, "collection_pages_not_checked": collection_pages},
        "evidence_leak_candidates": leaks,
        "done_reminders": done,
        "duplicate_names": dupes,
        "alias_collisions": collisions,
        "suggested_links": {
            "settings": {k: sug[k] for k in ("mirror_key", "mirror_section", "own_section", "cocite_key",
                                             "cocite_min_shared", "cocite_max_cited", "mention_min_chars",
                                             "mention_min_words")},
            "two_sided_lists": mirror,
            "unlinked_mentions": mentions,
            "own_notes": {"checked": own_checked, "unlinked": own_unlinked},
            "shared_sources": {"pairs": pairs, "too_broad_to_count": broad},
        },
    }


# ── Report ──────────────────────────────────────────────────────────────────
def render(r: dict, limit: int, config_note: str, wanted_min: int) -> str:
    L: list[str] = []
    s, idx, bd, nc = r["scanned"], r["index_drift"], r["by_design"], set(r["not_configured"])

    def cap(items: list) -> list:
        return items if limit <= 0 else items[:limit]

    def more(items: list) -> None:
        if limit > 0 and len(items) > limit:
            L.append(f"- … and {len(items) - limit} more (`--limit 0` lists all, `--json` for data)")

    def found(check: str, text: str) -> str:
        return "not configured" if check in nc else text

    broken_notes = len({b["note"] for b in r["broken_links"]})
    rows = [
        ("Wanted pages", f"{len(r['wanted_pages'])} names linked from {wanted_min}+ notes with no page"),
        ("Broken links", f"{len(r['broken_links'])} other links in {broken_notes} notes"),
        ("Orphans", f"{len(r['orphans'])} notes"),
        ("Missing properties", found("missing properties", f"{len(r['missing_properties'])} notes")),
        ("Missing descriptions", found("missing descriptions", f"{len(r['missing_descriptions'])} pages")),
        ("Misplaced sources", found("misplaced sources", mirror_summary(r["mirror"]))),
        ("Stale projects", found("stale projects", f"{len(r['stale_projects'])} projects")),
        ("Index drift", found("index drift", f"{len(idx['missing_from_index'])} unlisted, "
                                             f"{len(idx['index_links_nowhere'])} dead entries"
                              + (f", {len(idx['missing_indexes'])} missing index" if idx["missing_indexes"] else ""))),
        ("Evidence-leak candidates", found("evidence leaks", f"{len(r['evidence_leak_candidates'])} links (judge each)")),
        ("Done reminders", found("done reminders", f"{len(r['done_reminders'])} checked items")),
        ("Duplicate note names", f"{len(r['duplicate_names'])} names"),
        ("Alias collisions", f"{len(r['alias_collisions'])} names (near-duplicate leads)"),
    ]
    sl = r["suggested_links"]
    parts = []
    if "two-sided lists" not in nc:
        parts.append(f"{len(sl['two_sided_lists'])} lists disagree")
    if "unlinked mentions" not in nc:
        parts.append(f"{len(sl['unlinked_mentions'])} unlinked mentions")
    if "own notes" not in nc:
        parts.append(f"{len(sl['own_notes']['unlinked'])} of your notes unlinked")
    if "shared sources" not in nc:
        parts.append(f"{len(sl['shared_sources']['pairs'])} pairs share sources")
    rows.append(("Suggested links", ", ".join(parts) + " (leads, judge each)" if parts else "not configured"))
    L += [f"# Tidy check: {r['vault']} ({s['date']})", "",
          f"Read-only scan of {s['notes']} notes ({s['files']} files) in {s['seconds']} s. {config_note} "
          f"Domain folders: {', '.join(s['domain_folders']) or 'none'}.", "",
          "| Check | Found |", "|---|---|"] + [f"| {a} | {b} |" for a, b in rows] + [""]
    if any(bd.values()):
        L += [f"Not counted, by design: {bd['collection_unresolved_links']} single-use unresolved links and "
              f"{bd['collection_orphans']} unlinked pages in collection folders, and {bd['empty_domain']} notes "
              f"with an empty domain list.", ""]

    wp = r["wanted_pages"]
    L += [f"## Wanted pages ({len(wp)})", "",
          "Names that several notes link to but that have no page yet. Create the page, or fix the links.", ""]
    for w in cap(wp):
        hint = (" (a file with this name exists: " + ", ".join(f"`{f}`" for f in w["files_named_like_it"]) + ")"
                if w["files_named_like_it"] else "")
        L.append(f"- **[[{w['name']}]]**: {len(w['notes'])} notes, e.g. `{w['notes'][0]}`{hint}")
    more(wp)
    L.append("")

    L += [f"## Broken links ({len(r['broken_links'])})", ""]
    grouped: dict[str, list] = defaultdict(list)
    for b in r["broken_links"]:
        grouped[b["note"]].append(b)
    by_count = sorted(grouped, key=lambda n: -len(grouped[n]))
    for n in cap(by_count):
        links = ", ".join(sorted({f"`[[{b['link']}]]`" if b["kind"] != "markdown" else f"`({b['link']})`"
                                  for b in grouped[n]}))
        lock = " *(read-only note: fix by creating the target, or leave)*" if grouped[n][0]["locked"] else ""
        L.append(f"- `{n}`{lock}: {links}")
    more(by_count)
    L.append("")

    L += [f"## Orphans ({len(r['orphans'])})", ""]
    L += [f"- `{o['note']}`" + (" *(read-only note: link to it from a page; don't edit it)*" if o["locked"] else "")
          for o in cap(r["orphans"])]
    more(r["orphans"])
    L.append("")

    if "missing properties" not in nc or "domain property" not in nc:
        mp = r["missing_properties"]
        L += [f"## Missing properties ({len(mp)})", ""]
        by_folder: dict[str, Counter] = defaultdict(Counter)
        for m in mp:
            folder = "/".join(m["note"].split("/")[:-1][:2]) or "(root)"
            by_folder[folder]["notes"] += 1
            for k in m["missing"]:
                by_folder[folder][k] += 1
        keys = sorted({k for m in mp for k in m["missing"]})
        if by_folder:
            L += ["| Folder | Notes | " + " | ".join(keys) + " |", "|---|---|" + "---|" * len(keys)]
            for folder, c in sorted(by_folder.items(), key=lambda kv: -kv[1]["notes"]):
                L.append(f"| `{folder}/` | {c['notes']} | " + " | ".join(str(c[k] or "") for k in keys) + " |")
            L.append("")
        for m in cap(mp):
            L.append(f"- `{m['note']}`: {', '.join(m['missing'])}" + (" (no properties at all)" if m["no_frontmatter"] else ""))
        more(mp)
        L.append("")

    if "missing descriptions" not in nc:
        md = r["missing_descriptions"]
        L += [f"## Missing descriptions ({len(md)})", ""]
        L += [f"- `{p}`" for p in cap(md)]
        more(md)
        L.append("")

    if "misplaced sources" not in nc:
        mi = r["mirror"]
        L += [f"## Misplaced sources ({len(mi['misplaced'])})", "",
              "Source pages that aren't at the mirror of their raw folder. Move each through Obsidian, so links follow.", ""]
        L += [f"- `{x['page']}` → `{x['expected']}/`" for x in cap(mi["misplaced"])]
        more(mi["misplaced"])
        L.append("")
        if mi["stale_covers"]:
            L += [f"**Cover pages whose folder isn't there ({len(mi['stale_covers'])})**", ""]
            for x in cap(mi["stale_covers"]):
                where = (f"now `{x['found'][0]}`" if len(x["found"]) == 1 else
                         "several folders have that name: " + ", ".join(f"`{f}`" for f in x["found"]) if x["found"] else
                         "no raw folder has that name")
                L.append(f"- `{x['page']}`: `covers: {x['covers']}`, {where}")
            L.append("")
        if mi["waiting"]:
            L += [f"**Pages waiting on a cover page ({len(mi['waiting'])})**", "",
                  "Not placed until their cover page's `covers` points at a folder again. Fix that first, then re-run.", ""]
            L += [f"- `{x['page']}` waits on `{x['cover']}`" for x in cap(mi["waiting"])]
            more(mi["waiting"])
            L.append("")
        if mi["no_book_page"]:
            L += [f"**Raw files with several pages and no book page ({len(mi['no_book_page'])})**", "",
                  "Their pages share a folder of their own, named after a page for the whole source, such as a "
                  "textbook's book page, which none of them is yet. Write it, then re-run.", ""]
            L += [f"- `{x['source']}`: {len(x['pages'])} pages, to share a folder in `{x['expected']}/`"
                  for x in cap(mi["no_book_page"])]
            more(mi["no_book_page"])
            L.append("")
        if mi["nested_covers"]:
            L += [f"**Cover pages inside another cover's folder ({len(mi['nested_covers'])})**", ""]
            L += [f"- `{x['page']}` is inside the folder `{x['inside']}` covers" for x in cap(mi["nested_covers"])]
            L.append("")
        if mi["reserved"]:
            L += [f"**Raw folders named like a collection ({len(mi['reserved'])})**", ""]
            L += [f"- `{f}`" for f in mi["reserved"]]
            L.append("")
        if mi["unresolved"]:
            L += [f"**Sources that can't be placed ({len(mi['unresolved'])})**", ""]
            L += [f"- `{x['page']}`: `{x['source']}` ({x['reason']})" for x in cap(mi["unresolved"])]
            more(mi["unresolved"])
            L.append("")

    if "stale projects" not in nc:
        L += [f"## Stale projects ({len(r['stale_projects'])})", ""]
        L += [f"- `{p['note']}`: last touched {p['last_touched']} ({p['days']} days)" for p in cap(r["stale_projects"])]
        more(r["stale_projects"])
        L.append("")

    if "index drift" not in nc:
        L += ["## Index drift", ""]
        L += [f"- Missing index file: `{i}`" for i in idx["missing_indexes"]]
        by_index: dict[str, list] = defaultdict(list)
        for m in idx["missing_from_index"]:
            by_index[m["index"]].append(m["page"])
        for index, pages in by_index.items():
            L += [f"**Not listed in `{index}` ({len(pages)})**", ""] + [f"- `{p}`" for p in cap(pages)]
            more(pages)
            L.append("")
        if idx["index_links_nowhere"]:
            L += [f"**Index entries that point nowhere ({len(idx['index_links_nowhere'])})**", ""]
            L += [f"- `{b['note']}` line {b['line']}: `[[{b['link']}]]`" for b in cap(idx["index_links_nowhere"])]
            more(idx["index_links_nowhere"])
            L.append("")
        if idx["collection_pages_not_checked"]:
            L += [f"Collection pages ({idx['collection_pages_not_checked']}) are listed through their Base, "
                  "so they weren't checked against an index.", ""]

    if "evidence leaks" not in nc:
        lk = r["evidence_leak_candidates"]
        L += [f"## Evidence-leak candidates ({len(lk)})", "",
              "Concept pages that link an analysis. A link in an evidence property is a leak; "
              "elsewhere it may only be a pointer, so judge each.", ""]
        L += [f"- `{c['concept']}` → `{c['analysis']}` ({c['where']}{', as evidence' if c['as_evidence'] else ''}): "
              f"{c['context']}" for c in cap(lk)]
        more(lk)
        L.append("")

    if "done reminders" not in nc:
        L += [f"## Done reminders ({len(r['done_reminders'])})", ""]
        L += [f"- `{d['note']}` line {d['line']}: {d['text']}" for d in cap(r["done_reminders"])]
        more(r["done_reminders"])
        L.append("")

    L += [f"## Duplicate note names ({len(r['duplicate_names'])})", "",
          "A bare link to one of these names resolves to only one of the notes.", ""]
    L += [f"- **{d['name']}**: " + ", ".join(f"`{n}`" for n in d["notes"])
          + (f" ({d['ambiguous_links']} links resolve ambiguously)" if d["ambiguous_links"] else "")
          for d in cap(r["duplicate_names"])]
    more(r["duplicate_names"])
    L += ["", f"## Alias collisions ({len(r['alias_collisions'])})", "",
          "An alias that matches another note's name or alias. These are leads for the near-duplicate check, not findings.", ""]
    L += [f"- **{c['name']}**: " + ", ".join(f"`{n}`" for n in c["notes"]) for c in cap(r["alias_collisions"])]
    more(r["alias_collisions"])
    L.append("")

    def names(rels: list[str], n: int = 5) -> str:
        shown = ", ".join(f"`{stem(x)}`" for x in rels[:n])
        return shown + (f" and {len(rels) - n} more" if len(rels) > n else "")

    if parts:
        st = sl["settings"]
        L += ["## Suggested links", "",
              "Leads for new links, not findings. Propose the ones worth making; add none unasked.", ""]
        if "two-sided lists" not in nc:
            tl = sl["two_sided_lists"]
            L += [f"**Lists that disagree ({len(tl)} pages)**", "",
                  f"Pages name this page in {spec_text(st['mirror_key'])}, and its \"{st['mirror_section']}\" section should "
                  "list them back. If the two lists mean different things, rename one instead of forcing them to match.", ""]
            for m in cap(tl):
                bits = []
                if m["naming_it_not_listed"]:
                    bits.append(f"{len(m['naming_it_not_listed'])} name it but aren't listed: {names(m['naming_it_not_listed'])}")
                if m["listed_not_naming_it"]:
                    bits.append(f"{len(m['listed_not_naming_it'])} listed don't name it: {names(m['listed_not_naming_it'])}")
                L.append(f"- `{m['page']}`: " + "; ".join(bits))
            more(tl)
            L.append("")
        if "unlinked mentions" not in nc:
            um = sl["unlinked_mentions"]
            by_page: dict[str, list] = defaultdict(list)
            for x in um:
                by_page[x["page"]].append(x)
            pages = sorted(by_page, key=lambda p: (-len(by_page[p]), p))
            words = f", {st['mention_min_words']}+ words" if st["mention_min_words"] > 1 else ""
            L += [f"**Unlinked mentions ({len(um)} on {len(pages)} pages)**", "",
                  f"Another page's name or alias ({st['mention_min_chars']}+ characters{words}) written out on a page "
                  "that never links it. Link the first mention, or skip a name used in another sense.", ""]
            for p in cap(pages):
                xs = by_page[p]
                L.append(f"- `{p}`: " + ", ".join(f"**{x['name']}** (line {x['line']})" for x in xs[:8])
                         + (f" and {len(xs) - 8} more" if len(xs) > 8 else ""))
            more(pages)
            L.append("")
        if "own notes" not in nc:
            on = sl["own_notes"]
            where = f"\"{st['own_section']}\" section" if st["own_section"] else "text"
            L += [f"**Your notes no concept page links ({len(on['unlinked'])} of {on['checked']})**", "",
                  f"Link each from a concept page's {where}; never edit the note itself.", ""]
            for o in cap(on["unlinked"]):
                bits = ([f"same name as {names(o['same_name'])}"] if o["same_name"] else []) + \
                       ([f"mentions {names(o['mentions'])}"] if o["mentions"] else [])
                L.append(f"- `{o['note']}`: " + ("; ".join(bits) if bits else "no concept page matches; judge by content"))
            more(on["unlinked"])
            L.append("")
        if "shared sources" not in nc:
            ss = sl["shared_sources"]
            L += [f"**Pages that share sources but don't link each other ({len(ss['pairs'])} pairs)**", "",
                  f"They name {st['cocite_min_shared']}+ of the same pages in {spec_text(st['cocite_key'])}. "
                  f"{ss['too_broad_to_count']} sources named by more than {st['cocite_max_cited']} pages are too broad "
                  "to count.", ""]
            L += [f"- `{stem(p['a'])}` ↔ `{stem(p['b'])}`: {p['shared']} shared" for p in cap(ss["pairs"])]
            more(ss["pairs"])
            L.append("")

    L += ["## Left for Claude", "",
          "- Near-duplicates: notes covering the same idea under different names (start from the alias collisions).",
          "- Evidence leaks: confirm which candidates cite an analysis as evidence.",
          "- Misplaced material: notes the vault's CLAUDE.md sends somewhere else."]
    if parts:
        L.append("- Suggested links: decide which leads are worth proposing.")
    hand = sorted(nc - {"unlinked mentions", "two-sided lists", "own notes", "shared sources"})  # leads are optional
    if hand:
        L.append(f"- Not configured here, so check by hand: {', '.join(hand)}.")
    L.append("")
    return "\n".join(L)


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


def main() -> int:
    ap = argparse.ArgumentParser(description="Read-only mechanical checks for /tidy.")
    ap.add_argument("vault", nargs="?", help="the vault to check (default: the vault you're in, then $VAULT_ROOT_DIR)")
    ap.add_argument("--config", help=f"TOML settings (default: VAULT/{CONFIG_NAME})")
    ap.add_argument("--json", action="store_true", help="print the full findings as JSON")
    ap.add_argument("--limit", type=int, default=30, help="items shown per section (0 = all)")
    ap.add_argument("--stale-days", type=int, help="override [projects] stale_days")
    args = ap.parse_args()
    found = resolve_vault(args.vault, Path.cwd(), os.environ, Path(__file__).resolve().parent)
    vault = os.path.abspath(found or Path.cwd())
    if not os.path.isdir(vault):
        print(f"Not a folder: {vault}", file=sys.stderr)
        return 2
    if meta_marker(Path(vault)) is not None:
        print("This is a module vault: /tidy runs only in a Root Vault, so run it from one that holds this module.",
              file=sys.stderr)
        return 2
    cfg, source, unknown = load_config(vault, args.config)
    result = run(vault, cfg, args.stale_days)
    result["config"] = {"file": source, "unknown_keys": unknown}
    note = (f"Settings: `{source}`." if source else
            f"No settings file (`{CONFIG_NAME}`), so only the convention-free checks ran.")
    if cfg["scan"]["skip"]:
        note += " Not read: " + ", ".join(f"`{p}`" for p in cfg["scan"]["skip"]) + " and hidden folders."
    if unknown:
        note += " Unknown settings ignored: " + ", ".join(f"`{u}`" for u in unknown) + "."
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    print(json.dumps(result, indent=2, ensure_ascii=False) if args.json
          else render(result, args.limit, note, cfg["links"]["wanted_min_notes"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
