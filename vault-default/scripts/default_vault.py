#!/usr/bin/env python3
"""SessionStart hook: name a default vault folder to a session that nothing maps.

A folder is mapped when it, or any folder above it, holds a guide (CLAUDE.md,
CLAUDE.local.md or .claude/CLAUDE.md, not counting the user's own memory file),
a .git (a repository), or Meta/CLAUDE.md (a vault). For a session started in a
folder that nothing maps, and with VAULT_DEFAULT_DIR set to an existing folder,
the hook adds context naming that folder: file there by its guide, as a session in
that vault would, or, with VAULT_DEFAULT_FILING=inbox, queue captures in its Inbox.

Prints nothing otherwise, and always exits 0, so a broken install never blocks a
session from starting.
"""
from __future__ import annotations

import json
import os
import sys
from collections.abc import Mapping
from pathlib import Path

GUIDES = ("CLAUDE.md", "CLAUDE.local.md", ".claude/CLAUDE.md")


def user_memory_file(env: Mapping[str, str]) -> Path:
    """The user's own memory file, which every session loads and which maps nothing."""
    config = env.get("CLAUDE_CONFIG_DIR", "")
    return (Path(config) if config.strip() else Path.home() / ".claude") / "CLAUDE.md"


def _same(a: Path, b: Path) -> bool:
    try:
        return a.resolve() == b.resolve()
    except OSError:
        return False


def is_mapped(folder: Path, user_memory: Path) -> bool:
    for d in (folder, *folder.parents):
        for name in GUIDES:
            guide = d / name
            if guide.is_file() and not _same(guide, user_memory):
                return True
        if (d / ".git").exists() or (d / "Meta" / "CLAUDE.md").is_file():
            return True
    return False


def meta_marker(folder: Path) -> Path | None:
    """The Meta folder a module vault maps: VAULT_META_DIR in the env block of folder/.claude/settings.local.json."""
    try:
        data = json.loads((folder / ".claude" / "settings.local.json").read_text(encoding="utf-8-sig"))
    except (OSError, ValueError, RecursionError):
        return None
    env = data.get("env") if isinstance(data, dict) else None
    value = env.get("VAULT_META_DIR") if isinstance(env, dict) else None
    return Path(value) if isinstance(value, str) and value.strip() else None


def _is_file(path: Path) -> bool:
    try:
        return path.is_file()
    except (OSError, ValueError):
        return False


def meta_guide(default: Path) -> Path | None:
    """Meta's guide for the default vault: the Meta it maps, else the nearest Meta at or above it."""
    mapped = meta_marker(default)
    if mapped is not None and _is_file(mapped / "CLAUDE.md"):
        return mapped / "CLAUDE.md"
    for d in (default, *default.parents):
        if _is_file(d / "Meta" / "CLAUDE.md"):
            return d / "Meta" / "CLAUDE.md"
    return None


def context(default: Path, inbox: bool = False) -> str:
    meta = meta_guide(default)
    guide = default / "CLAUDE.md"
    if inbox:
        rules = f" and the Inboxes rules in `{meta}`" if meta else ""
        filing = (f"file it as a capture in `{default / 'Inbox'}`, creating the folder if needed, "
                  f"after reading `{guide}`{rules}. A vault session files captures later. ")
    else:
        rules = f" and the shared rules in `{meta}`" if meta else ""
        filing = f"file it there as a session in that vault would: read `{guide}`{rules} first, and follow them. "
    return (
        "No vault is mapped to this folder: it isn't in a project or a vault, and neither it nor any "
        "folder above it has a `CLAUDE.md` or `CLAUDE.local.md`. "
        f"The default vault folder is `{default}` (`VAULT_DEFAULT_DIR`). "
        "When the owner wants something from this session kept, such as notes on this project, "
        f"{filing}"
        "Open that folder only to file there, or when the owner asks."
    )


def session_folder(raw: str) -> Path:
    try:
        cwd = json.loads(raw).get("cwd")
    except (ValueError, AttributeError):
        cwd = None
    return Path(cwd) if cwd else Path.cwd()


def main() -> int:
    try:
        value = os.environ.get("VAULT_DEFAULT_DIR", "")
        if not value.strip():
            return 0
        # Claude Code sends UTF-8; a Windows pipe would otherwise be decoded as the ANSI code page.
        folder = session_folder(sys.stdin.buffer.read().decode("utf-8", "replace"))
        if not folder.is_dir() or is_mapped(folder, user_memory_file(os.environ)):
            return 0
        default = Path(value)
        if not default.is_dir():
            return 0
        inbox = os.environ.get("VAULT_DEFAULT_FILING", "").strip().lower() == "inbox"
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart",
                                                 "additionalContext": context(default, inbox)}}))
    except Exception:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
