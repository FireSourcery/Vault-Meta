#!/usr/bin/env python3
"""Record and install the Obsidian community plugins a vault built on Meta starts with.

    python -I plugin_manifest.py export [--from OBSIDIAN_DIR] [--vault VAULT] [--out FILE]
    python -I plugin_manifest.py install VAULT [--manifest FILE] [--force] [--enable] [--dry-run]

export   Writes the manifest (default: obsidian-plugins.json in the vault you
         run it in) from the plugins turned on in
         OBSIDIAN_DIR/community-plugins.json (default: that vault's .obsidian):
           name, version   from each plugin's manifest.json, in
                           OBSIDIAN_DIR/plugins/<id>/, else in the vault's
                           .obsidian/plugins/<id>/ (--vault, else the vault
                           you're in, then $VAULT_ROOT_DIR)
           repo            from Obsidian's community plugin list; a plugin
                           outside the list keeps the repo set by hand
         Any other field set by hand on an entry is kept. It then checks the
         settings files (OBSIDIAN_DIR/plugins/<id>/data.json) for a filled-in
         key, token, secret or password, names each one found, and exits 1.

install  Downloads each plugin in the manifest from its GitHub release, at the
         version recorded, into VAULT/.obsidian/plugins/<id>/: main.js,
         manifest.json, and styles.css where the release has one. Settings
         already there (data.json) are kept. A plugin already installed at the
         recorded version is skipped unless --force. --enable also turns the
         plugins on in VAULT/.obsidian/community-plugins.json. Exits 1 if any
         plugin could not be installed. The manifest defaults to
         VAULT/obsidian-plugins.json.

A vault is the nearest folder at or above the current one that holds
Meta/CLAUDE.md, or maps Meta (a module vault). MetaVault, the starter a new
vault is cloned from, keeps the manifest beside its .obsidian/.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from collections.abc import Mapping
from pathlib import Path

MANIFEST_NAME = "obsidian-plugins.json"
REGISTRY = "https://raw.githubusercontent.com/obsidianmd/obsidian-releases/HEAD/community-plugins.json"
RELEASE = "https://github.com/{repo}/releases/download/{tag}/{file}"
ABOUT = ("Obsidian community plugins a new vault starts with. Written by "
         "vault-plugin/scripts/plugin_manifest.py export; set repo by hand only for a plugin "
         "outside Obsidian's plugin list. Installed by plugin_manifest.py install.")
NO_SOURCEMAP = b"/* nosourcemap */"
FIELDS = ("id", "name", "version", "repo")
SECRET_KEY = re.compile(r"api_?key|token|secret|password", re.I)
REFERENCE_KEY = re.compile(r"(id|source|url|name|path|file|mode)$", re.I)


class NotFound(Exception):
    pass


def read_json(path: Path, default=None):
    if not path.is_file():
        return {} if default is None else default
    text = path.read_text(encoding="utf-8-sig").strip()
    return json.loads(text) if text else ({} if default is None else default)


def write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def fetch(url: str, timeout: int = 60) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "modular-vault-plugin-manifest"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        if e.code == 404:
            raise NotFound(url) from e
        raise
    except urllib.error.URLError as e:
        if url.startswith("file:"):
            raise NotFound(url) from e
        raise


# ---------------------------------------------------------------- export

def load_registry(url: str) -> dict[str, str] | None:
    try:
        return {p["id"]: p["repo"] for p in json.loads(fetch(url)) if "id" in p and "repo" in p}
    except (OSError, ValueError, NotFound) as e:
        print(f"Warning: couldn't read Obsidian's plugin list ({e}); repos kept as they were.", file=sys.stderr)
        return None


def plugin_info(pid: str, *obsidian_dirs: Path | None) -> dict:
    for d in obsidian_dirs:
        if d and (d / "plugins" / pid / "manifest.json").is_file():
            return read_json(d / "plugins" / pid / "manifest.json")
    return {}


def ordered(entry: dict) -> dict:
    return {**{k: entry[k] for k in FIELDS if k in entry}, **{k: v for k, v in entry.items() if k not in FIELDS}}


def secret_fields(data, path: str = "") -> list[str]:
    """Key paths in a settings file whose key names a secret and whose value is filled in."""
    found = []
    items = data.items() if isinstance(data, dict) else enumerate(data) if isinstance(data, list) else []
    for k, v in items:
        here = f"{path}.{k}" if path else str(k)
        if isinstance(v, (dict, list)):
            found += secret_fields(v, here)
        elif (isinstance(k, str) and isinstance(v, str) and v.strip()
              and SECRET_KEY.search(k) and not REFERENCE_KEY.search(k)):
            found.append(here)
    return found


def find_secrets(obsidian: Path) -> list[str]:
    found = []
    for f in sorted((obsidian / "plugins").glob("*/data.json")):
        try:
            data = read_json(f)
        except ValueError:
            continue
        found += [f"{f.parent.name}/data.json: {key}" for key in secret_fields(data)]
    return found


def export(src: Path, vault: Path | None, out: Path, registry_url: str) -> int:
    ids = read_json(src / "community-plugins.json", default=[])
    if not ids:
        sys.exit(f"No plugins turned on in {src / 'community-plugins.json'}")
    old = {p["id"]: p for p in read_json(out).get("plugins", []) if "id" in p}
    repos = load_registry(registry_url)
    vault_obsidian = vault / ".obsidian" if vault else None
    entries, notes = [], []
    for pid in ids:
        entry = dict(old.get(pid, {}), id=pid)
        info = plugin_info(pid, src, vault_obsidian)
        if info:
            entry["name"], entry["version"] = info.get("name", pid), info.get("version", "")
        elif not entry.get("version"):
            notes.append(f"{pid}: no manifest.json found; version unknown")
        if repos and repos.get(pid):
            entry["repo"] = repos[pid]
        elif not entry.get("repo"):
            entry["repo"] = ""
            notes.append(f"{pid}: not in Obsidian's plugin list; set its repo by hand")
        entries.append(ordered(entry))
    write_json(out, {"about": ABOUT, "plugins": entries})
    print(f"Wrote {out}: {len(entries)} plugins")
    for n in notes:
        print(f"  {n}")

    secrets = find_secrets(src)
    if secrets:
        print(f"Settings under {src / 'plugins'} hold filled-in secrets; clear them before publishing:", file=sys.stderr)
        for s in secrets:
            print(f"  {s}", file=sys.stderr)
        return 1
    return 0


# ---------------------------------------------------------------- install

def without_sourcemap(js: bytes) -> bytes:
    """main.js as Obsidian's own installer leaves it: a trailing inline source map
    dropped, and the /* nosourcemap */ marker appended."""
    if js.rstrip().endswith(NO_SOURCEMAP):
        return js
    head, _, last = js.rstrip().rpartition(b"\n")
    if last.lstrip().startswith(b"//# sourceMappingURL="):
        js = head
    return js.rstrip() + b"\n\n" + NO_SOURCEMAP


def download(repo: str, version: str, release: str) -> dict[str, bytes]:
    """main.js, manifest.json and, if the release has one, styles.css, from the release
    tagged with the version (or v + version)."""
    for tag in (version, f"v{version}"):
        url = lambda f: release.format(repo=repo, tag=tag, file=f)
        try:
            files = {"main.js": fetch(url("main.js")), "manifest.json": fetch(url("manifest.json"))}
        except NotFound:
            continue
        try:
            files["styles.css"] = fetch(url("styles.css"))
        except NotFound:
            pass
        files["main.js"] = without_sourcemap(files["main.js"])
        return files
    raise NotFound(f"no release {version} with main.js and manifest.json in {repo}")


def install(vault: Path, manifest: Path, force: bool, enable: bool, dry: bool, release: str) -> int:
    plugins = read_json(manifest).get("plugins", [])
    if not plugins:
        sys.exit(f"No plugins in {manifest}")
    obsidian = vault / ".obsidian"
    failed = []
    for p in plugins:
        pid, version, repo = p["id"], p.get("version", ""), p.get("repo", "")
        target = obsidian / "plugins" / pid
        if not force and read_json(target / "manifest.json").get("version") == version and (target / "main.js").is_file():
            print(f"  {pid} {version}: already installed")
            continue
        if not repo or not version:
            failed.append(f"{pid}: the manifest has no {'repo' if not repo else 'version'}")
            continue
        if dry:
            print(f"  {pid} {version}: would download from {repo}")
            continue
        try:
            files = download(repo, version, release)
            got = json.loads(files["manifest.json"]).get("id")
        except (OSError, ValueError, NotFound) as e:
            failed.append(f"{pid}: {e}")
            continue
        if got != pid:
            failed.append(f"{pid}: the release in {repo} is for plugin {got!r}")
            continue
        target.mkdir(parents=True, exist_ok=True)
        if "styles.css" not in files and (target / "styles.css").is_file():
            (target / "styles.css").unlink()
        for name, data in files.items():
            (target / name).write_bytes(data)
        print(f"  {pid} {version}: installed")

    if enable and not dry:
        enabled_file = obsidian / "community-plugins.json"
        enabled = read_json(enabled_file, default=[])
        added = [p["id"] for p in plugins if p["id"] not in enabled]
        write_json(enabled_file, enabled + added)
        print(f"Turned on {len(added)} plugins in {enabled_file}")

    for f in failed:
        print(f"Not installed: {f}", file=sys.stderr)
    return 1 if failed else 0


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


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="command", required=True)
    e = sub.add_parser("export", help="write the manifest from the plugins turned on")
    e.add_argument("--from", dest="src", help="an .obsidian folder (default: the .obsidian of the vault you're in)")
    e.add_argument("--vault", help="a vault whose installed plugins give name and version (default: the vault you're in, then $VAULT_ROOT_DIR)")
    e.add_argument("--out", help=f"the manifest to write (default: {MANIFEST_NAME} in the vault you're in)")
    e.add_argument("--registry", default=REGISTRY, help="URL of Obsidian's community plugin list")
    i = sub.add_parser("install", help="download the manifest's plugins into a vault")
    i.add_argument("vault")
    i.add_argument("--manifest", help=f"the manifest to read (default: VAULT/{MANIFEST_NAME})")
    i.add_argument("--force", action="store_true", help="download even plugins already at the recorded version")
    i.add_argument("--enable", action="store_true", help="also turn the plugins on")
    i.add_argument("--dry-run", action="store_true")
    i.add_argument("--release", default=RELEASE, help="URL template for release files: {repo}, {tag}, {file}")
    args = ap.parse_args()
    if args.command == "export":
        here = enclosing_vault(Path.cwd())
        if here is None and not (args.src and args.out):
            sys.exit("Not in a vault: run it in the vault whose plugins to record, or pass --from and --out.")
        src = Path(args.src) if args.src else here / ".obsidian"
        out = Path(args.out) if args.out else here / MANIFEST_NAME
        vault = resolve_vault(args.vault, Path.cwd(), os.environ, Path(__file__).resolve().parent)
        sys.exit(export(src, Path(vault) if vault else None, out, args.registry))
    manifest = Path(args.manifest) if args.manifest else Path(args.vault) / MANIFEST_NAME
    sys.exit(install(Path(args.vault), manifest, args.force, args.enable, args.dry_run, args.release))


if __name__ == "__main__":
    main()
