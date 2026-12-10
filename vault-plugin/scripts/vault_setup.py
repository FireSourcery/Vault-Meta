#!/usr/bin/env python3
"""Set up a vault built on Meta, or a project or agent that uses its modules.

    python vault_setup.py vault VAULT_ROOT [--no-plugins] [--dry-run]
    python vault_setup.py mount AGENT_DIR MODULE [MODULE ...] [--vault VAULT] [--plugin] [--dry-run]

vault   A new vault on a machine: VAULT_ROOT holds a clone of Meta and the
        modules this machine uses. Writes, only where missing:
          CLAUDE.md               the root guide, importing Meta/CLAUDE.md
          .obsidian/              copied from Meta/example.obsidian; the
                                  Obsidian plugins in Meta/obsidian-plugins.json
                                  are then downloaded into it (plugin_manifest.py
                                  install), unless --no-plugins
        and sets, in .claude/settings.json, VAULT_ROOT_DIR (removing an old
        VAULT_DIR) and the vault plugin's marketplace (Meta, whose
        .claude-plugin/marketplace.json lists Meta/vault-plugin) with the
        plugin enabled.

mount   A project or agent outside the vault that reads some of its modules,
        named on the command line. A module is the folder of that name directly
        under the vault root that holds a CLAUDE.md; failing that, the one such
        folder a level further down, skipping dot-folders. Writes:
          CLAUDE.local.md         a sentence naming the vault and an @ import of
                                  each module's CLAUDE.md, in a block of its
                                  own; text outside it is kept
          .claude/settings.local.json
                                  permissions.additionalDirectories: the module
                                  folders, replacing earlier ones in the vault;
                                  permissions.deny: the vault's own Read and
                                  Edit denies, as absolute rules; with --plugin,
                                  the vault plugin as well

The vault root comes from --vault, then $VAULT_ROOT_DIR, then the env block of
AGENT_DIR/.claude/settings.local.json, then the vault holding this script.
Claude Code doesn't expand variables in @ imports or settings, so the resolved
paths are written out; run mount again after the vault moves. Both files are
machine-local and belong in .gitignore.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

MARKETPLACE = "modular-vault"
PLUGIN = "vault@modular-vault"
BLOCK_START = "<!-- vault-mounts: written by vault_setup.py mount; run it again to change -->"
BLOCK_END = "<!-- /vault-mounts -->"
# Any block mount has written, whatever its start marker said in earlier versions.
BLOCK = re.compile(r"<!-- vault-mounts:[^>]*-->.*?" + re.escape(BLOCK_END), re.S)
GUIDE_HEADING = "# Vault guide for Claude"


def read_json(path: Path) -> dict:
    if not path.is_file():
        return {}
    text = path.read_text(encoding="utf-8").strip()
    return json.loads(text) if text else {}


def write_json(path: Path, data: dict, dry: bool) -> None:
    if dry:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def rule_path(path: Path) -> str:
    """A folder in permission-rule form: //c/Vault on Windows, //home/me/vault elsewhere."""
    s = path.as_posix()
    if re.match(r"^[A-Za-z]:/", s):
        return "//" + s[0].lower() + s[2:]
    return "/" + s


def inside(child: str, parent: Path) -> bool:
    try:
        Path(child).resolve().relative_to(parent)
        return True
    except (ValueError, OSError):
        return False


def declare_plugin(settings: dict, vault: Path) -> None:
    settings.setdefault("extraKnownMarketplaces", {})[MARKETPLACE] = {
        "source": {"source": "directory", "path": str(vault / "Meta")}}
    settings.setdefault("enabledPlugins", {})[PLUGIN] = True


# ---------------------------------------------------------------- mount

def enclosing_vault(start: Path) -> Path | None:
    """The vault start is in: the nearest folder at or above it that holds Meta/CLAUDE.md."""
    for d in (start, *start.parents):
        if (d / "Meta" / "CLAUDE.md").is_file():
            return d
    return None


def find_vault(arg: str | None, agent: Path, script_dir: Path) -> Path:
    settings = agent / ".claude" / "settings.local.json"
    local = read_json(settings).get("env", {}).get("VAULT_ROOT_DIR")
    value = arg or os.environ.get("VAULT_ROOT_DIR", "").strip() or local or enclosing_vault(script_dir)
    if not value:
        sys.exit(f"No vault: pass --vault, set VAULT_ROOT_DIR, or put VAULT_ROOT_DIR in the env block of {settings}")
    vault = Path(value).resolve()
    if not vault.is_dir():
        sys.exit(f"Vault folder not found: {vault}")
    return vault


def find_module(vault: Path, name: str) -> Path | None:
    """The module folder: name directly under the vault root, else the one match a level down."""
    if (vault / name / "CLAUDE.md").is_file():
        return vault / name
    hits = sorted(d / name for d in vault.iterdir()
                  if d.is_dir() and not d.name.startswith(".") and (d / name / "CLAUDE.md").is_file())
    if len(hits) > 1:
        sys.exit(f"Module {name} is in more than one place; pass --vault or move one: "
                 + ", ".join(str(h) for h in hits))
    return hits[0] if hits else None


def local_guide(old: str, vault: Path, found: list[tuple[str, Path]]) -> str:
    lines = [BLOCK_START, f"The vault at `{vault.as_posix()}` is mapped here; each module's guide loads below:"]
    lines += [f"- {name}: @{(folder / 'CLAUDE.md').as_posix()}" for name, folder in found]
    block = "\n".join([*lines, BLOCK_END])
    if BLOCK.search(old):
        return BLOCK.sub(lambda _: block, old, count=1)
    return (old.rstrip() + "\n\n" if old.strip() else "") + block + "\n"


def vault_fence(vault: Path) -> list[str]:
    """The vault's project-relative Read and Edit denies, rewritten as absolute rules."""
    rules = []
    for rule in read_json(vault / ".claude" / "settings.json").get("permissions", {}).get("deny", []):
        m = re.fullmatch(r"(Read|Edit)\(/([^/].*)\)", rule)
        if m:
            tool, rel = m.groups()
            rules.append(f"{tool}({rule_path(vault)}/{rel}{'**' if rel.endswith('/') else ''})")
    return rules


def mount(agent: Path, modules: list[str], vault_arg: str | None, plugin: bool, dry: bool) -> None:
    agent = agent.resolve()
    if not modules:
        leftover = agent / ".claude" / "vault.json"
        note = f" {leftover} is no longer read: name its modules here instead." if leftover.is_file() else ""
        sys.exit("usage: vault_setup.py mount AGENT_DIR MODULE [MODULE ...] [--vault VAULT] [--plugin]"
                 f" [--dry-run]\nName at least one module.{note}")
    vault = find_vault(vault_arg, agent, Path(__file__).resolve().parent)
    found, missing = [], []
    for name in modules:
        folder = find_module(vault, name)
        if folder:
            found.append((name, folder))
        else:
            missing.append(name)
    folders = [f for _, f in found]

    guide_file = agent / "CLAUDE.local.md"
    old = guide_file.read_text(encoding="utf-8") if guide_file.is_file() else ""
    if not dry:
        guide_file.write_text(local_guide(old, vault, found), encoding="utf-8")

    settings_file = agent / ".claude" / "settings.local.json"
    settings = read_json(settings_file)
    perms = settings.setdefault("permissions", {})
    dirs = [d for d in perms.get("additionalDirectories", []) if not inside(d, vault)]
    perms["additionalDirectories"] = dirs + [f.as_posix() for f in folders]
    deny = perms.setdefault("deny", [])
    deny += [r for r in vault_fence(vault) if r not in deny]
    meta_found = any(folder.name == "Meta" for _, folder in found)
    if plugin and meta_found:
        declare_plugin(settings, vault)
    write_json(settings_file, settings, dry)
    if plugin and not meta_found:
        print("--plugin did nothing: Meta isn't among the modules found, and the plugin lives in Meta.")

    print(f"Vault: {vault}")
    for name, folder in found:
        print(f"  {name}: {folder}")
    for name in missing:
        print(f"  {name}: not found under the vault; skipped")
    print(("Would write" if dry else "Wrote") + f" {guide_file} and {settings_file}")
    if not dry and found:
        print("The next session asks once to approve the imports from outside its folder.")


# ---------------------------------------------------------------- vault

def root_guide(modules: list[str]) -> str:
    lines = [GUIDE_HEADING, "",
             "This vault's own guide, written by Meta's setup script. The rules that every vault built on Meta "
             "shares are in Meta's guide, loaded here:", "", "@Meta/CLAUDE.md", "",
             "## Modules here", "Each module's own `CLAUDE.md` and `SCHEMA.md` describe it.", ""]
    lines += [f"- `{m}/`" for m in modules] or ["- (none yet)"]
    lines += ["", "## This vault",
              "Add what is particular to this vault here: its own folders, its owner and its rules.", ""]
    return "\n".join(lines)


def new_vault(root: Path, dry: bool, plugins: bool = True) -> None:
    root = root.resolve()
    meta = root / "Meta"
    if not (meta / "CLAUDE.md").is_file():
        sys.exit(f"No Meta clone with a CLAUDE.md in {root}")
    modules = sorted(p.name for p in root.iterdir()
                     if p.is_dir() and p.name != "Meta" and (p / "CLAUDE.md").is_file())
    done = []

    guide = root / "CLAUDE.md"
    if guide.is_file():
        if "@Meta/CLAUDE.md" not in guide.read_text(encoding="utf-8"):
            print(f"Note: {guide} exists and doesn't import @Meta/CLAUDE.md; add the import yourself.")
    else:
        if not dry:
            guide.write_text(root_guide(modules), encoding="utf-8")
        done.append(str(guide))

    settings_file = root / ".claude" / "settings.json"
    settings = read_json(settings_file)
    env = settings.setdefault("env", {})
    env.pop("VAULT_DIR", None)
    env["VAULT_ROOT_DIR"] = str(root)
    declare_plugin(settings, root)
    write_json(settings_file, settings, dry)
    done.append(str(settings_file))

    obsidian, example = root / ".obsidian", meta / "example.obsidian"
    fresh = not obsidian.exists() and example.is_dir()
    if fresh:
        if not dry:
            shutil.copytree(example, obsidian)
        done.append(str(obsidian))

    print(f"Vault: {root}; modules: {', '.join(modules) or 'none'}")
    for path in done:
        print(("Would write " if dry else "Wrote ") + path)

    manifest = meta / "obsidian-plugins.json"
    if manifest.is_file():
        install = [sys.executable, "-I", str(Path(__file__).resolve().with_name("plugin_manifest.py")),
                   "install", str(root), "--manifest", str(manifest)]
        if fresh and plugins and not dry:
            print("Obsidian plugins:")
            if subprocess.run(install).returncode:
                print(f"Some plugins weren't installed. Retry: python -I {install[2]} install {root}")
        else:
            print(f"Obsidian plugins: python -I {install[2]} install {root}")
    print(f"Then, in {root}: claude plugin install {PLUGIN} --scope project, and "
          f"claude plugin enable {PLUGIN} --scope project")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="command", required=True)
    v = sub.add_parser("vault", help="set up a new vault root")
    v.add_argument("root")
    v.add_argument("--no-plugins", action="store_true", help="don't download the Obsidian plugins")
    v.add_argument("--dry-run", action="store_true")
    m = sub.add_parser("mount", help="let a project or agent read the vault's modules")
    m.add_argument("agent")
    m.add_argument("modules", nargs="*", metavar="MODULE", help="the modules to read, such as Meta Personal")
    m.add_argument("--vault")
    m.add_argument("--plugin", action="store_true", help="also declare and turn on the vault plugin")
    m.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    if args.command == "vault":
        new_vault(Path(args.root), args.dry_run, not args.no_plugins)
    else:
        mount(Path(args.agent), args.modules, args.vault, args.plugin, args.dry_run)


if __name__ == "__main__":
    main()
