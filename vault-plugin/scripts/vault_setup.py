#!/usr/bin/env python3
"""Set up a vault built on Meta, or a project, agent or module vault that uses its modules.

    python vault_setup.py vault VAULT_ROOT [--no-plugins] [--dry-run]
    python vault_setup.py mount TARGET MODULE [MODULE ...] [--vault VAULT] [--meta META] [--plugin] [--dry-run]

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

mount   A project, agent or module vault outside the Root Vault, that reads some
        modules, named on the command line. TARGET must be a folder, and not
        inside a Root Vault, whose guide already loads Meta. A Root Vault is a
        folder that holds Meta/CLAUDE.md and a CLAUDE.md importing it
        (@Meta/CLAUDE.md), as the vault command writes. A MODULE is a name or a path:
          Meta                    --meta, else $VAULT_META_DIR, else the Meta
                                  that holds this script, else the Root Vault's
                                  Meta
          an absolute path, or one starting with .
                                  that folder, which must hold a CLAUDE.md
          any other name          the folder of that name directly under the
                                  Root Vault that holds a CLAUDE.md; failing
                                  that, the one such folder a level further
                                  down, skipping dot-folders
        Writes:
          CLAUDE.local.md         a sentence naming the Root Vault (when there is
                                  one) and an @ import of each module's
                                  CLAUDE.md, in a block of its own; text outside
                                  it is kept
          .claude/settings.local.json
                                  permissions.additionalDirectories: the module
                                  folders, replacing earlier ones in the vault;
                                  permissions.deny: the Root Vault's own Read
                                  and Edit denies, as absolute rules; with
                                  --plugin, the vault plugin as well

The Root Vault comes from --vault, then the one holding this script, then
$VAULT_ROOT_DIR, then the env block of TARGET/.claude/settings.local.json; each
must be a Root Vault and not be TARGET. Names other than Meta need one. A
malformed TARGET/.claude/settings.local.json is kept as .bak and replaced.
Claude Code doesn't expand variables in @ imports or settings, so the resolved
paths are written out; run mount again after something moves. Both files are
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
from collections.abc import Mapping
from pathlib import Path

MARKETPLACE = "modular-vault"
PLUGIN = "vault@modular-vault"
BLOCK_START = "<!-- vault-mounts: written by vault_setup.py mount; run it again to change -->"
BLOCK_END = "<!-- /vault-mounts -->"
# Any block mount has written, whatever its start marker said in earlier versions.
BLOCK = re.compile(r"<!-- vault-mounts:[^>]*-->.*?" + re.escape(BLOCK_END), re.S)
GUIDE_HEADING = "# Vault guide for Claude"
# What a Root Vault's root guide holds: the import of Meta's guide, as `vault` writes it.
ROOT_IMPORT = "@Meta/CLAUDE.md"


def json_object(text: str) -> dict:
    """The JSON object in text; empty text is {}. Anything else that isn't an object is a ValueError."""
    text = text.strip()
    data = json.loads(text) if text else {}
    if not isinstance(data, dict):
        raise ValueError("not a JSON object")
    return data


def read_json(path: Path, strict: bool = False) -> dict:
    """A settings file as a dict, read through a BOM. A missing or empty file is {}. A malformed one
    is {} too, and never raises, unless strict: then the script stops, for the files whose loss
    would do harm (a vault's settings.json holds its denies, and is rewritten by `vault`)."""
    try:
        return json_object(path.read_text(encoding="utf-8-sig"))
    except FileNotFoundError:
        return {}
    except (OSError, ValueError, RecursionError) as e:
        if strict:
            sys.exit(f"{path} isn't valid JSON ({e}): fix or remove it, then run this again.")
        return {}


def keep_malformed_aside(path: Path, dry: bool) -> None:
    """mount reads a malformed settings file as {} and writes a fresh one; keep its old text as .bak."""
    if not path.is_file():
        return
    try:
        json_object(path.read_text(encoding="utf-8-sig"))
        return
    except (OSError, ValueError, RecursionError):
        pass
    backup = path.with_name(path.name + ".bak")
    if not dry:
        shutil.copyfile(path, backup)
    print(f"{path} isn't valid JSON: {'would keep' if dry else 'kept'} its text as {backup.name}, "
          "and write a fresh file.")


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


def declare_plugin(settings: dict, meta: Path) -> None:
    settings.setdefault("extraKnownMarketplaces", {})[MARKETPLACE] = {
        "source": {"source": "directory", "path": str(meta)}}
    settings.setdefault("enabledPlugins", {})[PLUGIN] = True


# ---------------------------------------------------------------- mount

def norm(path: str | Path) -> str:
    """A path in the form two spellings of one folder share, to compare them."""
    return os.path.normcase(str(Path(path).resolve()))


def root_vault_problem(folder: Path) -> str | None:
    """What keeps folder from being a Root Vault, or None if it is one. A Root Vault holds Meta's
    guide and a root guide that imports it, as `vault` writes; a folder that only has a Meta
    cloned beside other repositories, or around a standalone clone, doesn't count."""
    if not (folder / "Meta" / "CLAUDE.md").is_file():
        return "it holds no Meta/CLAUDE.md"
    guide = folder / "CLAUDE.md"
    if not guide.is_file():
        return f"it holds no CLAUDE.md that imports {ROOT_IMPORT}"
    try:
        text = guide.read_text(encoding="utf-8-sig", errors="replace")
    except OSError:
        text = ""
    return None if ROOT_IMPORT in text else f"its CLAUDE.md doesn't import {ROOT_IMPORT}"


def is_root_vault(folder: Path) -> bool:
    return root_vault_problem(folder) is None


def root_vault_of(start: Path) -> Path | None:
    """The Root Vault start is in: the nearest folder at or above it that is one."""
    start = start.resolve()
    for d in (start, *start.parents):
        if is_root_vault(d):
            return d
    return None


def own_meta(script_dir: Path) -> Path | None:
    """The Meta that holds the running script: script_dir is Meta/vault-plugin/scripts."""
    meta = script_dir.parent.parent
    return meta if (meta / "CLAUDE.md").is_file() and (meta / "vault-plugin").is_dir() else None


def find_root_vault(arg: str | None, target: Path, env: Mapping[str, str], script_dir: Path) -> Path | None:
    """The Root Vault to use, if any: --vault, else the one holding the running script, else
    $VAULT_ROOT_DIR, else VAULT_ROOT_DIR in target's own settings. A candidate must be a Root
    Vault (is_root_vault) and not be target."""
    def usable(p: Path) -> bool:
        return is_root_vault(p) and norm(p) != norm(target)

    if arg:
        vault = Path(arg).resolve()
        if norm(vault) == norm(target):
            sys.exit(f"--vault {arg} is the target folder itself: a Root Vault must hold the target, not be it.")
        problem = root_vault_problem(vault)
        if problem:
            sys.exit(f"--vault {arg} is not a Root Vault: {problem}")
        return vault

    def candidates():
        yield root_vault_of(script_dir)
        yield env.get("VAULT_ROOT_DIR", "").strip()
        block = read_json(target / ".claude" / "settings.local.json").get("env")
        yield block.get("VAULT_ROOT_DIR") if isinstance(block, dict) else None

    for c in candidates():
        if isinstance(c, (str, Path)) and c:
            vault = Path(c).resolve()
            if usable(vault):
                return vault
    return None


def find_meta(arg: str | None, env: Mapping[str, str], script_dir: Path, root_vault: Path | None) -> Path | None:
    """Meta's folder: --meta, else $VAULT_META_DIR, else the Meta holding the running script, else
    the Root Vault's. Each must hold CLAUDE.md; a --meta that doesn't is an error, not skipped."""
    if arg:
        if not (Path(arg) / "CLAUDE.md").is_file():
            sys.exit(f"--meta {arg} holds no CLAUDE.md")
        return Path(arg).resolve()
    for c in (env.get("VAULT_META_DIR", "").strip(), own_meta(script_dir), root_vault and root_vault / "Meta"):
        if c and (Path(c) / "CLAUDE.md").is_file():
            return Path(c).resolve()
    return None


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


def is_meta(arg: str) -> bool:
    return arg.rstrip("/\\") == "Meta"


def is_path(arg: str) -> bool:
    """A MODULE argument that is a path: absolute, or starting with . (or a slash a drive didn't make absolute)."""
    return Path(arg).is_absolute() or arg.startswith((".", "/", "\\"))


def resolve_module(arg: str, root_vault: Path | None, meta: Path | None) -> Path | None:
    """A MODULE argument's folder: Meta, a path (absolute, or starting with .), or a name under
    the Root Vault. None when nothing holds a CLAUDE.md there."""
    if is_meta(arg):
        return meta
    if is_path(arg):
        folder = Path(arg).resolve()
        return folder if (folder / "CLAUDE.md").is_file() else None
    if root_vault is None:
        sys.exit(f"Module {arg} needs a Root Vault: pass --vault or set VAULT_ROOT_DIR.")
    return find_module(root_vault, arg)


def local_guide(old: str, vault: Path | None, found: list[tuple[str, Path]]) -> str:
    lines = [BLOCK_START]
    if vault:
        lines.append(f"The vault at `{vault.as_posix()}` is mapped here; each module's guide loads below:")
    lines += [f"- {name}: @{(folder / 'CLAUDE.md').as_posix()}" for name, folder in found]
    block = "\n".join([*lines, BLOCK_END])
    if BLOCK.search(old):
        return BLOCK.sub(lambda _: block, old, count=1)
    return (old.rstrip() + "\n\n" if old.strip() else "") + block + "\n"


def vault_fence(vault: Path) -> list[str]:
    """The vault's project-relative Read and Edit denies, rewritten as absolute rules."""
    rules = []
    for rule in read_json(vault / ".claude" / "settings.json", strict=True).get("permissions", {}).get("deny", []):
        m = re.fullmatch(r"(Read|Edit)\(/([^/].*)\)", rule)
        if m:
            tool, rel = m.groups()
            rules.append(f"{tool}({rule_path(vault)}/{rel}{'**' if rel.endswith('/') else ''})")
    return rules


def mount(target: Path, modules: list[str], vault_arg: str | None, meta_arg: str | None,
          plugin: bool, dry: bool) -> None:
    target = target.resolve()
    if not modules:
        leftover = target / ".claude" / "vault.json"
        note = f" {leftover} is no longer read: name its modules here instead." if leftover.is_file() else ""
        sys.exit("usage: vault_setup.py mount TARGET MODULE [MODULE ...] [--vault VAULT] [--meta META] [--plugin]"
                 f" [--dry-run]\nName at least one module.{note}")
    if not target.is_dir():
        sys.exit(f"Not a folder: {target}")
    enclosing = root_vault_of(target.parent)
    if enclosing:
        sys.exit(f"{target} is inside the Root Vault at {enclosing}, whose guide already loads Meta.")

    script_dir = Path(__file__).resolve().parent
    vault = find_root_vault(vault_arg, target, os.environ, script_dir)
    meta = find_meta(meta_arg, os.environ, script_dir, vault)
    found, missing = [], []
    for arg in modules:
        folder = resolve_module(arg, vault, meta)
        # A path would put its colon and slashes in the block's name column, so a path is named by its folder.
        if folder:
            found.append((folder.name if is_path(arg) else arg, folder))
        else:
            missing.append(arg)
    folders = [f for _, f in found]

    guide_file = target / "CLAUDE.local.md"
    old = guide_file.read_text(encoding="utf-8") if guide_file.is_file() else ""
    if not dry:
        guide_file.write_text(local_guide(old, vault, found), encoding="utf-8")

    settings_file = target / ".claude" / "settings.local.json"
    keep_malformed_aside(settings_file, dry)
    settings = read_json(settings_file)
    perms = settings.setdefault("permissions", {})
    dirs = perms.get("additionalDirectories", [])
    if vault:
        dirs = [d for d in dirs if not inside(d, vault)]
    perms["additionalDirectories"] = dirs + [f.as_posix() for f in folders]
    deny = perms.setdefault("deny", [])
    if vault:
        deny += [r for r in vault_fence(vault) if r not in deny]
    meta_found = meta is not None and any(norm(folder) == norm(meta) for folder in folders)
    if plugin and meta_found:
        declare_plugin(settings, meta)
    write_json(settings_file, settings, dry)
    if plugin and not meta_found:
        print("--plugin did nothing: Meta isn't among the modules found, and the plugin lives in Meta.")

    if vault:
        print(f"Vault: {vault}")
    for name, folder in found:
        print(f"  {name}: {folder}")
    for arg in missing:
        if is_meta(arg):
            why = "pass --meta or set VAULT_META_DIR"
        elif is_path(arg):
            why = "no CLAUDE.md there"
        else:
            why = "not under the vault"
        print(f"  {arg}: not found ({why}); skipped")
    print(("Would write" if dry else "Wrote") + f" {guide_file} and {settings_file}")
    if not dry and found:
        print("The next session asks once to approve the imports from outside its folder.")


# ---------------------------------------------------------------- vault

def root_guide(modules: list[str]) -> str:
    lines = [GUIDE_HEADING, "",
             "This vault's own guide, written by Meta's setup script. The rules that every vault built on Meta "
             "shares are in Meta's guide, loaded here:", "", ROOT_IMPORT, "",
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
        if ROOT_IMPORT not in guide.read_text(encoding="utf-8"):
            print(f"Note: {guide} exists and doesn't import {ROOT_IMPORT}; add the import yourself.")
    else:
        if not dry:
            guide.write_text(root_guide(modules), encoding="utf-8")
        done.append(str(guide))

    settings_file = root / ".claude" / "settings.json"
    settings = read_json(settings_file, strict=True)
    env = settings.setdefault("env", {})
    env.pop("VAULT_DIR", None)
    env["VAULT_ROOT_DIR"] = str(root)
    declare_plugin(settings, meta)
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
    m = sub.add_parser("mount", help="let a project, agent or module vault read modules and Meta")
    m.add_argument("target", help="the project, agent or module vault to map the modules into")
    m.add_argument("modules", nargs="*", metavar="MODULE",
                   help="the modules to read: a name, such as Meta or Personal, or a path to a module's folder")
    m.add_argument("--vault", help="the Root Vault that holds the modules named by name")
    m.add_argument("--meta", help="Meta's folder, wherever it is")
    m.add_argument("--plugin", action="store_true", help="also declare and turn on the vault plugin")
    m.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    if args.command == "vault":
        new_vault(Path(args.root), args.dry_run, not args.no_plugins)
    else:
        mount(Path(args.target), args.modules, args.vault, args.meta, args.plugin, args.dry_run)


if __name__ == "__main__":
    main()
