---
type: note
created: 2026-12-03
domain:
  - "[[AI.domain]]"
  - "[[Coding.domain]]"
tags:
  - meta
created_by: claude
---

# Vault Outside Sessions

How a Claude Code session started in another project, such as a firmware repo in VS Code or a research agent, uses `Motor/`, `Coding/` and `Knowledge/` without seeing the rest of the vault.

## What the session gets
```
<your project>\            session starts here: its own CLAUDE.md and settings
  + <vault>\Motor\         ┐
  + <vault>\Coding\        ├ added with --add-dir: each loads its own CLAUDE.md
  + <vault>\Knowledge\     ┘   read everything · add sources to raw\ · wiki\ refused
    <vault>\ everything else   reads and writes refused · the vault guide isn't loaded
```

| Part of the vault | In an outside session |
|---|---|
| [[Motor/CLAUDE]], [[Coding/CLAUDE]], [[Knowledge/CLAUDE]] | Loaded at start, one per added folder |
| `<folder>/raw/` | Read; new sources added at the top |
| `<folder>/wiki/`, `<folder>/.claude/` | Read only |
| The vault guide (the root `CLAUDE.md`), rule files, templates | Not loaded; reads refused |
| Every other folder, private folders included | Reads and writes refused |

Add only the folders a task needs: Motor and Coding for firmware work, Knowledge for general research.

A session started inside a vault folder would load the vault guide from its parent folder and none of the vault's settings. A session started in its own project, with the folders added, loads only their own guides and its own settings. How Claude Code, Obsidian and git each draw these boundaries, and the other ways of mounting a folder: [[Modular Vault Constraints]].

## The settings
The same settings serve a project and an agent:
```json
{
  "env": { "CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD": "1" },
  "permissions": {
    "blockReadsOutsideWorkingDirectories": true,
    "blockWritesOutsideWorkingDirectories": true,
    "deny": [
      "Edit(//<vault>/*/wiki/**)",
      "Edit(//<vault>/*/.claude/**)",
      "Edit(//<vault>/*/CLAUDE.md)",
      "Edit(//<vault>/*/SCHEMA.md)",
      "Edit(//<vault>/*/Thinking/**)",
      "Bash(*<vault name>*)"
    ]
  }
}
```
- `<vault>` is the vault's path in permission-rule form: drive letter in lower case, no colon, forward slashes. `D:\Notes\MyVault` becomes `d/Notes/MyVault`.
- `<vault name>` is the vault folder's own name, `MyVault` in that example.

| Setting | What it does |
|---|---|
| `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD` | Loads each added folder's `CLAUDE.md`. Without it, an added folder brings no guide |
| `blockReadsOutsideWorkingDirectories` | Read, Grep and Glob refuse anything outside your project and the added folders |
| `blockWritesOutsideWorkingDirectories` | The edit tools refuse the same |
| `Edit(...)` rules | Wiki pages, the modules' guides, schemas and settings, and the owner's own notes inside the added folders can't be changed |
| `Bash(*<vault name>*)` | Refuses any shell command that names the vault, including the added folders. Claude reads those with Read, Grep and Glob instead |

## Use it
**In a project**, such as a repo you open in VS Code:
1. Save the settings as `<project>/.claude/settings.local.json`.
2. Start with the folders added: `claude --add-dir <vault>/Motor --add-dir <vault>/Coding`. In a running session, use `/add-dir <vault>/Motor` and so on.

**For an agent**:
1. Save the settings as a file outside the vault, such as `vault-mounts.settings.json`.
2. Run it with the folders added, and the task after `--`:
   ```
   claude -p --settings vault-mounts.settings.json --add-dir <vault>/Knowledge -- "<task>"
   ```

**For an agent or project that keeps its own folder**, with no launch flags, in any client:
1. Run the setup script's `mount` step with the modules it reads: `mount <folder> Meta Personal`. It finds the vault root and each module as the README in `Meta/vault-plugin/` says, then writes an `@` import of each module's guide into the agent's `CLAUDE.local.md` and the module folders into `additionalDirectories` in its `settings.local.json`, with the vault's own deny rules.
2. Approve the imports in the first interactive session.

Adding `Meta` this way brings the shared rules (`Meta/CLAUDE.md`) as well.

> [!warning] A folder in the settings brings no guide
> Folders listed under `additionalDirectories` become readable, but their guides don't load. Load a guide with `--add-dir` or `/add-dir`, or with an `@` import as above. Imports take no variables, which is why the setup script writes the paths out.

> [!question] Not yet tested
> `/add-dir` typed in a running session. If the folder's guide doesn't load, start the session with `--add-dir` instead.

## A session with no vault mapped
A session started in a folder that nothing maps, with no guide (`CLAUDE.md`, `CLAUDE.local.md`), no git repository and no vault at or above it, can still keep what's worth keeping. With `VAULT_DEFAULT_DIR` set in the user settings and the `vault-default` plugin on, its session-start hook names that folder, usually one module, and tells Claude to file there by its guide, as a session in that vault would; with `VAULT_DEFAULT_FILING` set to `inbox`, it queues captures in the folder's `Inbox/` instead, for a vault session to file later. The hook names the folder rather than importing its guide, so nothing from the module enters the session until something is filed. Setup and opting a folder out: the README in `Meta/vault-default/`.

## A vault outside the Root Vault
> [!question] Not yet designed: recorded as it stands
> A project, such as a firmware repository, can map a vault of its own instead of the Root Vault: a smaller vault beside it, holding only what the project needs. Today that runs on the same `mount` step, pointed at the other vault with `--vault <folder>` or with `VAULT_ROOT_DIR` in the project's `.claude/settings.local.json`. Two limits shape it:
> - **One vault per folder.** `mount` writes one block of imports into `CLAUDE.local.md`, naming one vault. Running it for another vault replaces those imports.
> - **Meta comes from the mapped vault.** The shared rules, templates and plugins load only from a `Meta/` in that vault, and scripts and the `vault-default` hook recognize a vault by its `Meta/CLAUDE.md`.
>
> So, for now, such a vault keeps its own clone of Meta, pulled from Meta's origin like any other. [[Modular Vault.canvas]] shows the case.

## Limits
- **Read and add sources only.** Wiki pages follow [[Wiki Pages]], the templates and the classes, and all of them sit outside the added folders. New sources wait in `raw/` for `/ingest` in a vault session. The shared rules, templates and classes are all in Meta now, which an outside session can add; what still holds this back is the routines, which take the folder the session starts in as the vault.
- **The shell fence works by name.** It catches commands that spell out the vault's folder name. A command that reaches the vault without naming it, through a relative path for example, isn't caught.
- **The blocks cover everything outside the project,** such as an SDK or toolchain folder. Add each folder a project needs with `--add-dir` as well.
- **Links can be followed only into added folders.** A link to a domain hub or into a personal folder can't be. The modules' guides tell the session to say so when an answer depends on one.
- **The three modules' guides share their Finding and Writing sections.** Change all three together.
- `blockWritesOutsideWorkingDirectories` needs Claude Code v2.1.314 or later.
