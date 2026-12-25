#!/usr/bin/env python3
"""Set up a vault built on Meta, or a project, agent or module vault that uses its modules.

    python vault_setup.py vault VAULT_ROOT [--dry-run]
    python vault_setup.py mount TARGET MODULE [MODULE ...] [--vault VAULT] [--meta META] [--plugin] [--notes-only]
                                [--dry-run]

vault   A vault that adopts Meta: VAULT_ROOT holds a clone of Meta and the
        modules this machine uses. Writes the root guide, CLAUDE.md, importing
        Meta/CLAUDE.md, where it is missing, and sets, in .claude/settings.json,
        VAULT_ROOT_DIR (removing an old VAULT_DIR) and the vault plugin's
        marketplace (Meta, whose .claude-plugin/marketplace.json lists
        Meta/vault-plugin) with the plugin enabled. The vault keeps its own
        Obsidian settings. A new vault starts from MetaVault instead, which
        brings Obsidian's settings and the plugin manifest.

mount   A project, agent or module vault outside the Root Vault, that reads some
        modules, named on the command line, and Meta, the shared core. TARGET is
        its folder. A module vault is a module cloned outside the Root Vault: a
        folder that holds CLAUDE.md and a wiki/ folder. A Root Vault is a folder
        that holds Meta/CLAUDE.md and a CLAUDE.md importing it (@Meta/CLAUDE.md),
        as the vault command writes. A MODULE is a name or a path:
          Meta                    --meta, else $VAULT_META_DIR, else the Meta
                                  that holds this script, else the Root Vault's
                                  Meta
          an absolute path, or one starting with .
                                  that folder, which must hold a CLAUDE.md; the
                                  guide block labels it with its folder's name.
                                  A path to a Meta (a folder holding CLAUDE.md
                                  and vault-plugin/) is mapped as Meta, and
                                  must agree with --meta and $VAULT_META_DIR
          any other name          the folder of that name directly under the
                                  Root Vault that holds a CLAUDE.md; failing
                                  that, the one such folder a level further
                                  down, skipping dot-folders
        Writes:
          CLAUDE.local.md         one block of its own, text outside it kept:
                                  a table of local paths, then an @ import of
                                  each module's CLAUDE.md; with --notes-only,
                                  of Meta's SCHEMA.md in place of its
                                  CLAUDE.md, for a folder that uses the notes
                                  system (what a note carries, the note types
                                  and their classes) without the vault's
                                  rules. The table's rows:
                                  TARGET, as a module vault, its own vault root
                                  (when it is one and Meta is among the
                                  modules); the Root Vault (when one is used:
                                  --vault names it, a name resolves under it,
                                  or a mapped folder, Meta among them, is
                                  inside it; one merely found isn't used, and a
                                  module vault that takes only Meta from one
                                  doesn't name it); the folder that a path
                                  starting Meta/ means (when Meta is among the
                                  modules); and each other module
          .claude/settings.local.json
                                  permissions.additionalDirectories: each module
                                  folder not inside TARGET, replacing the
                                  folders an earlier run imported and every
                                  folder inside the Root Vault, the rest kept;
                                  permissions.deny: Edit on Meta, so that Meta
                                  is read only here, and, when a Root Vault is
                                  used, its project-relative Read and Edit
                                  denies, rewritten as absolute rules (rules
                                  already absolute in its settings aren't
                                  carried); the Meta deny of an earlier run is
                                  replaced, and a deny added by hand is kept;
                                  env, when TARGET is a module vault and Meta
                                  is among the modules: VAULT_ROOT_DIR (TARGET)
                                  and VAULT_META_DIR (Meta), the marker the
                                  vault scripts read to treat TARGET as a vault
                                  root that maps Meta, removed again by a run
                                  that doesn't map Meta, unless VAULT_ROOT_DIR
                                  names another folder; with --plugin, the vault
                                  plugin as well, its marketplace being Meta

The Root Vault comes from --vault, then the one holding this script, then
$VAULT_ROOT_DIR, then the env block of TARGET/.claude/settings.local.json; each
must be a Root Vault and not be TARGET. Names other than Meta need one.
mount stops, writing nothing, when TARGET isn't a folder, is a Root Vault or
is inside one; when --vault names TARGET or a folder that isn't a Root Vault;
when --meta holds no CLAUDE.md; when --notes-only is given and the Meta found
holds no SCHEMA.md; when a path names a Meta that --meta or
$VAULT_META_DIR contradicts, or two paths name two Metas; when a name has no
Root Vault to look in (naming each candidate passed over, and why), or is in
two places under it; when no module is named; and when the used Root Vault's
own .claude/settings.json isn't valid JSON, since it holds the denies mount
would carry over. A module that isn't found is reported and skipped. A
malformed TARGET/.claude/settings.local.json is kept as .bak and replaced.
Claude Code doesn't expand variables in @ imports or settings, so the resolved
paths are written out; run mount again after something moves. Both files are
machine-local and belong in .gitignore; mount names each one that git, when it
is there, doesn't ignore.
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
# One import line of mount's block: its label, then the folder's guide, or Meta's schema under --notes-only.
IMPORT_LINE = re.compile(r"^- [^:]+: @(.+)/(?:CLAUDE|SCHEMA)\.md$")
# What the row of mount's block that says where Meta is mapped from is named.
META_ROW = "A path starting `Meta/`, in any guide or command"
# That row, or the line that said it in blocks from before the table.
META_LINE = re.compile(r"^(?:\| " + re.escape(META_ROW) + r" \| |Meta is mapped from )`([^`]+)`")
LOCAL_GUIDE_NAME = "CLAUDE.local.md"
LOCAL_SETTINGS_NAME = ".claude/settings.local.json"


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


def is_meta_folder(folder: Path) -> bool:
    """A Meta, known by its guide and its vault-plugin/ folder."""
    return (folder / "CLAUDE.md").is_file() and (folder / "vault-plugin").is_dir()


def own_meta(script_dir: Path) -> Path | None:
    """The Meta that holds the running script: script_dir is Meta/vault-plugin/scripts."""
    meta = script_dir.parent.parent
    return meta if is_meta_folder(meta) else None


def find_root_vault(arg: str | None, target: Path, env: Mapping[str, str],
                    script_dir: Path) -> tuple[Path | None, list[str]]:
    """The Root Vault to use, if any: --vault, else the one holding the running script, else
    $VAULT_ROOT_DIR, else VAULT_ROOT_DIR in target's own settings. A candidate must be a Root
    Vault (is_root_vault) and not be target. With it, each candidate passed over and why, for the
    error a name gives when there is no Root Vault."""
    if arg:
        vault = Path(arg).resolve()
        if norm(vault) == norm(target):
            sys.exit(f"--vault {arg} is the target folder itself: a Root Vault must hold the target, not be it.")
        problem = root_vault_problem(vault)
        if problem:
            sys.exit(f"--vault {arg} is not a Root Vault: {problem}")
        return vault, []

    settings = target / LOCAL_SETTINGS_NAME
    block = read_json(settings).get("env")
    candidates = (
        ("the Root Vault holding this script", root_vault_of(script_dir)),  # None, or a Root Vault
        ("$VAULT_ROOT_DIR", env.get("VAULT_ROOT_DIR", "").strip()),
        (f"VAULT_ROOT_DIR in {settings}", block.get("VAULT_ROOT_DIR") if isinstance(block, dict) else None),
    )
    passed_over = []
    for source, c in candidates:
        if isinstance(c, (str, Path)) and c:
            vault = Path(c).resolve()
            why = "it is the target folder itself" if norm(vault) == norm(target) else root_vault_problem(vault)
            if why is None:
                return vault, []
            passed_over.append(f"{source} names {vault}, which isn't a Root Vault here: {why}")
    return None, passed_over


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


def meta_by_path(modules: list[str], meta_arg: str | None, env: Mapping[str, str]) -> Path | None:
    """The Meta a MODULE path names, if one does (is_meta_folder), so that it is mapped as Meta is:
    its deny, the marker, the plugin. It must be the only one, and agree with --meta and with a
    $VAULT_META_DIR that find_meta would take; otherwise the script stops."""
    metas = {}
    for arg in modules:
        if is_path(arg):
            folder = Path(arg).resolve()
            if is_meta_folder(folder):
                metas.setdefault(norm(folder), folder)
    if not metas:
        return None
    if len(metas) > 1:
        sys.exit("More than one Meta named: " + ", ".join(str(f) for f in metas.values()) + ". Name one.")
    folder = next(iter(metas.values()))
    env_meta = env.get("VAULT_META_DIR", "").strip()
    if env_meta and not (Path(env_meta) / "CLAUDE.md").is_file():
        env_meta = ""  # find_meta skips it too
    for source, value in (("--meta", meta_arg), ("$VAULT_META_DIR", env_meta)):
        if value and safe_norm(value) != norm(folder):
            sys.exit(f"{folder} is a Meta, but {source} names another: {value}. Name one Meta.")
    return folder


def resolve_module(arg: str, root_vault: Path | None, meta: Path | None,
                   passed_over: list[str] | None = None) -> Path | None:
    """A MODULE argument's folder: Meta, a path (absolute, or starting with .), or a name under
    the Root Vault. None when nothing holds a CLAUDE.md there."""
    if is_meta(arg):
        return meta
    if is_path(arg):
        folder = Path(arg).resolve()
        return folder if (folder / "CLAUDE.md").is_file() else None
    if root_vault is None:
        sys.exit(f"Module {arg} needs a Root Vault: pass --vault or set VAULT_ROOT_DIR."
                 + "".join(f" {p}." for p in passed_over or ()))
    return find_module(root_vault, arg)


def is_module_vault(folder: Path) -> bool:
    """A module cloned outside a Root Vault: a guide and a wiki/ folder."""
    return (folder / "CLAUDE.md").is_file() and (folder / "wiki").is_dir()


def safe_norm(path: str) -> str | None:
    """norm(path), or None for an entry that isn't a path at all, so a bad entry never stops mount."""
    try:
        return norm(path)
    except (ValueError, OSError, RuntimeError):
        return None


def local_guide(old: str, found: list[tuple[str, Path]], root_vault: Path | None, meta: Path | None,
                module_vault: Path | None, notes_only: bool = False) -> str:
    """CLAUDE.local.md with mount's block written or replaced: a table of local paths, each row only
    when it applies, then the imports, which stay outside the table so that Claude Code reads them.
    With notes_only, Meta's import is its schema, the notes system, in place of its guide, the vault's rules."""
    def imported(folder: Path) -> str:
        schema = notes_only and meta is not None and norm(folder) == norm(meta)
        return (folder / ("SCHEMA.md" if schema else "CLAUDE.md")).as_posix()

    rows = [("This folder, a module vault: it is its own vault root", module_vault),
            ("The Root Vault", root_vault), (META_ROW, meta)]
    rows += [(name, folder) for name, folder in found if meta is None or norm(folder) != norm(meta)]
    rows = [f"| {name} | `{folder.as_posix()}` |" for name, folder in rows if folder]
    lines = [BLOCK_START]
    if rows:
        lines += ["| Where | Local path |", "| --- | --- |", *rows]
    if found:
        # A colon in a label would end it early in previous_mounts' parse.
        lines += ["", *(f"- {name.replace(':', '_')}: @{imported(folder)}" for name, folder in found)]
    block = "\n".join([*lines, BLOCK_END])
    if BLOCK.search(old):
        return BLOCK.sub(lambda _: block, old, count=1)
    return (old.rstrip() + "\n\n" if old.strip() else "") + block + "\n"


def previous_mounts(old: str) -> list[Path]:
    """The folders an earlier block imported, read line by line so a space in a path survives."""
    block = BLOCK.search(old)
    if not block:
        return []
    hits = (IMPORT_LINE.match(line.strip()) for line in block.group(0).splitlines())
    return [Path(m.group(1)) for m in hits if m]


def previous_meta(old: str) -> Path | None:
    """The Meta an earlier block said it mapped. That row is written exactly when the Meta deny is,
    so it names the one deny mount wrote; an entry added by hand is never named by it."""
    block = BLOCK.search(old)
    hits = (META_LINE.match(line.strip()) for line in block.group(0).splitlines()) if block else ()
    return next((Path(m.group(1)) for m in hits if m), None)


def meta_deny(meta: Path) -> str:
    """The rule that makes Meta read only in a folder that maps it."""
    return f"Edit({rule_path(meta)}/**)"


def git_ignores(folder: Path, name: str) -> bool | None:
    """Whether git ignores name in folder: True or False, or None when it can't say (no git, no repository)."""
    try:
        done = subprocess.run(["git", "-C", str(folder), "check-ignore", "-q", name],
                              capture_output=True, stdin=subprocess.DEVNULL, timeout=15)
    except (OSError, subprocess.SubprocessError):
        return None
    return {0: True, 1: False}.get(done.returncode)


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
          plugin: bool, dry: bool, notes_only: bool = False) -> None:
    target = target.resolve()
    if not modules:
        leftover = target / ".claude" / "vault.json"
        note = f" {leftover} is no longer read: name its modules here instead." if leftover.is_file() else ""
        sys.exit("usage: vault_setup.py mount TARGET MODULE [MODULE ...] [--vault VAULT] [--meta META] [--plugin]"
                 f" [--notes-only] [--dry-run]\nName at least one module.{note}")
    if not target.is_dir():
        sys.exit(f"Not a folder: {target}")
    enclosing = root_vault_of(target)
    if enclosing and norm(enclosing) == norm(target):
        sys.exit(f"{target} is a Root Vault, whose guide already loads Meta: mount is for a workspace or a module vault.")
    if enclosing:
        sys.exit(f"{target} is inside the Root Vault at {enclosing}, whose guide already loads Meta.")

    script_dir = Path(__file__).resolve().parent
    vault, passed_over = find_root_vault(vault_arg, target, os.environ, script_dir)
    meta = meta_by_path(modules, meta_arg, os.environ) or find_meta(meta_arg, os.environ, script_dir, vault)
    found, missing, seen, named = [], [], set(), False
    for arg in modules:
        folder = resolve_module(arg, vault, meta, passed_over)
        if not folder:
            missing.append(arg)
            continue
        named = named or not (is_meta(arg) or is_path(arg))
        if norm(folder) in seen:
            continue
        seen.add(norm(folder))
        # Meta's import is labelled Meta however it was given; another path is labelled with its folder's
        # name, since a path would put its colon and slashes in the block's name column.
        is_the_meta = meta is not None and norm(folder) == norm(meta)
        found.append(("Meta" if is_the_meta else folder.name if is_path(arg) else arg, folder))
    folders = [f for _, f in found]
    meta_found = meta is not None and norm(meta) in seen
    # A Root Vault is used when --vault names it, a name resolves under it, or a mapped folder (Meta
    # among them) is inside it. One merely found, such as an unrelated $VAULT_ROOT_DIR, is neither
    # named in the block nor fenced.
    if vault and not (vault_arg or named or any(inside(str(f), vault) for f in folders)):
        vault = None
    # Everything that can stop the script comes before the first write; the Root Vault's own
    # settings are read strictly, since losing their denies would do harm.
    fence = vault_fence(vault) if vault else []
    if notes_only and meta_found and not (meta / "SCHEMA.md").is_file():
        sys.exit(f"--notes-only imports Meta's SCHEMA.md, and {meta} holds none.")

    guide_file = target / LOCAL_GUIDE_NAME
    old = guide_file.read_text(encoding="utf-8") if guide_file.is_file() else ""
    mounted = previous_mounts(old)
    marker = meta_found and is_module_vault(target)
    # A module vault that takes nothing but Meta from a Root Vault is set up without one: it gets the
    # fence, since Meta's folder leads there, but its guide doesn't name it.
    from_vault = vault and (vault_arg or named or any(
        inside(str(f), vault) for f in folders if not (marker and norm(f) == norm(meta))))
    guide = local_guide(old, found, vault if from_vault else None, meta if meta_found else None,
                        target if marker else None, notes_only)

    settings_file = target / LOCAL_SETTINGS_NAME
    settings = read_json(settings_file)
    perms = settings.get("permissions")
    if not isinstance(perms, dict):
        perms = settings["permissions"] = {}

    # The folders an earlier run mounted go, wherever they were, however their paths were spelled.
    earlier = {n for n in map(safe_norm, map(str, mounted)) if n}
    dirs = perms.get("additionalDirectories")
    kept = [d for d in (dirs if isinstance(dirs, list) else [])
            if not (isinstance(d, str) and ((vault and inside(d, vault)) or safe_norm(d) in earlier))]
    have = {n for n in (safe_norm(d) for d in kept if isinstance(d, str)) if n}
    added = []
    for folder in folders:
        # A folder inside TARGET is already in reach, and one already listed needs no second entry.
        if not inside(str(folder), target) and norm(folder) not in have:
            have.add(norm(folder))
            added.append(folder.as_posix())
    perms["additionalDirectories"] = kept + added

    # Only the Meta deny mount wrote goes; a rule that is still wanted stays where it was, so a rerun
    # changes nothing, and no rule is written twice.
    wanted = ([meta_deny(meta)] if meta_found else []) + fence
    earlier_meta = previous_meta(old)
    gone = {meta_deny(earlier_meta)} - set(wanted) if earlier_meta else set()
    deny = perms.get("deny")
    deny = [r for r in (deny if isinstance(deny, list) else []) if r not in gone]
    for rule in wanted:
        if rule not in deny:
            deny.append(rule)
    perms["deny"] = deny

    env = settings.get("env")
    if marker:
        if not isinstance(env, dict):
            env = settings["env"] = {}
        env["VAULT_ROOT_DIR"], env["VAULT_META_DIR"] = str(target), str(meta)
    elif isinstance(env, dict) and isinstance(env.get("VAULT_ROOT_DIR"), str) \
            and safe_norm(env["VAULT_ROOT_DIR"]) == norm(target):
        # The marker an earlier run wrote no longer applies; a VAULT_ROOT_DIR naming another folder isn't ours.
        env.pop("VAULT_ROOT_DIR")
        env.pop("VAULT_META_DIR", None)
        if not env:
            del settings["env"]
    if plugin and meta_found:
        declare_plugin(settings, meta)

    keep_malformed_aside(settings_file, dry)
    if not dry:
        guide_file.write_text(guide, encoding="utf-8")
    write_json(settings_file, settings, dry)
    if plugin and not meta_found:
        print("--plugin did nothing: Meta isn't among the modules found, and the plugin lives in Meta.")
    if notes_only and not meta_found:
        print("--notes-only did nothing: Meta isn't among the modules found, and the schema it imports is Meta's.")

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
    if marker:
        print(f"{target} is a module vault: its settings name it as the vault root, and Meta at {meta}.")
    if not dry and found:
        print("The next session asks once to approve the imports from outside its folder.")
    # Both files hold this machine's paths, and the settings may hold the module vault marker: no clone may carry them.
    for name in (LOCAL_GUIDE_NAME, LOCAL_SETTINGS_NAME):
        if git_ignores(target, name) is False:
            print(f"{name} isn't ignored by git here: add it to .gitignore.")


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


def new_vault(root: Path, dry: bool) -> None:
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

    print(f"Vault: {root}; modules: {', '.join(modules) or 'none'}")
    for path in done:
        print(("Would write " if dry else "Wrote ") + path)

    print(f"Then, in {root}: claude plugin install {PLUGIN} --scope project, and "
          f"claude plugin enable {PLUGIN} --scope project")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="command", required=True)
    v = sub.add_parser("vault", help="set up a new vault root")
    v.add_argument("root")
    v.add_argument("--dry-run", action="store_true")
    m = sub.add_parser("mount", help="let a project, agent or module vault read modules and Meta")
    m.add_argument("target", help="the project, agent or module vault to map the modules into")
    m.add_argument("modules", nargs="*", metavar="MODULE",
                   help="the modules to read: a name, such as Meta or Personal, or a path to a module's folder")
    m.add_argument("--vault", help="the Root Vault that holds the modules named by name")
    m.add_argument("--meta", help="Meta's folder, wherever it is")
    m.add_argument("--plugin", action="store_true", help="also declare and turn on the vault plugin")
    m.add_argument("--notes-only", action="store_true",
                   help="import Meta's SCHEMA.md, the notes system, in place of its CLAUDE.md, the vault's rules")
    m.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    if args.command == "vault":
        new_vault(Path(args.root), args.dry_run)
    else:
        mount(Path(args.target), args.modules, args.vault, args.meta, args.plugin, args.dry_run, args.notes_only)


if __name__ == "__main__":
    main()
