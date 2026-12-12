# Generic module

Claude's instructions for this module. Its structure and conventions are in `SCHEMA.md`, loaded here:

@SCHEMA.md

If the schema isn't in your context, read `SCHEMA.md` before anything else. A session that added this folder from another project doesn't load its imports.

Paths in this file and in `SCHEMA.md` are relative to this module's folder, wherever it sits; a path starting `Meta/` is in Meta's folder.

## Which guide to follow
| Your session | Follow |
|---|---|
| The vault's own guide, headed "Vault guide for Claude", is also in your context | That guide. This module's files only describe the folder |
| Started in another project, with this folder added (`--add-dir`) or this file imported | This file |
| Started in this folder, with Meta's shared rules in your context but not the Root Vault's guide (a module vault) | This file and Meta's rules, as a vault's own guide: compile the wiki as Meta's rules say. "What a session may do" and "Writing" apply where this table says only "This file" |
| Started in this folder, without Meta's rules | This file |

Setup for sessions from other projects: [[Vault Outside Sessions]].

## What a session may do
Only the folders in this session are part of it. The rest of the vault is personal.

| Folder | This session may |
|---|---|
| `raw/` | Read. Add a new source at the top of `raw/` |
| `wiki/` | Read |
| `Inbox/`, `Thinking/` | Read. They are the owner's notes, not sourced facts |
| `.claude/`, `CLAUDE.md`, `SCHEMA.md` | Nothing: never change them |

## Finding things
- Read `wiki/Generic index.md` first: every page with its one-line description, grouped by kind, as plain text. A large index lists its parts instead: open the part the question needs. Then open the pages that match.
- A link can be followed only if its target is in a folder of this session: this module, or another module added to it. Say so when an answer depends on one that can't.
- The `.base` files and `Generic Dashboard.md` show nothing as text: they are Obsidian views.
- Name the pages an answer draws on by their path.

## Writing
- Add sources only. Wiki pages follow the vault's shared rules, templates and classes, which sit outside this module, so a session at the vault root compiles new sources later with `/ingest`.
- Save a new source as a clean markdown copy at the top of `raw/`, with its URL in a `source` property and today's date in `created`. Save only material worth keeping for a year or more. A reference that only your project needs stays in your project.
- Never edit, rename or delete anything already in `raw/`, and never change anything in `Inbox/` or `Thinking/`.
- End the session with a list of the sources you added, for the next ingest.
