---
type: doc
fileClass: Doc.class
created: 2026-12-03
updated: 2026-12-22
domain:
  - "[[AI.domain]]"
  - "[[Coding.domain]]"
tags:
  - meta
created_by: claude
---

# Vault Outside Sessions

How a Claude Code session started outside the Root Vault, in a project, an agent's folder, a module vault or a folder nothing maps, reaches the modules it needs without seeing the rest of the vault. A project workspace maps folders only and keeps its own guide first; an agent workspace and a module vault also **import** the guides they need. The terms are defined in [[Modular Vault#Terms]].

## Where a session starts
| Starting point | Starts in | Loads at start | Reaches the vault through | Set up with | Example, in `Meta/vault-plugin/examples/` |
|---|---|---|---|---|---|
| **Project workspace** | A project's own folder, its own repository | Its own `CLAUDE.md`, with one line saying when to look in the vault | `additionalDirectories` and the fence; no imports | The example, by hand | `project-workspace/` |
| **Agent workspace** | One folder per agent, started by a harness | Meta's shared rules and the guides of the modules it uses | `@` imports in `CLAUDE.local.md`, `additionalDirectories`, the fence | `mount <agent folder> Meta Knowledge` | `agent-workspace/` |
| **Module vault** | A module's own folder, such as `Coding/` cloned anywhere | The module's guide and Meta's shared rules | Meta mapped read only, and the module vault marker | `mount <module vault> Meta` | `module-vault/` |
| **Unmapped folder** | Any folder with no guide, repository or vault at or above it | Nothing from the vault | The default-vault hook, which names `VAULT_DEFAULT_DIR` | User settings and the `vault-default` plugin | `unmapped-folder/` |

Each example holds the files the starting point needs, named `*.example.*`: copy one, drop `.example`, and put it where the table below says. Replace the sample paths (`D:/Notes/MyVault` for the Root Vault, `D:/repos/Coding` for a module vault cloned elsewhere).

| Example file | Goes to |
|---|---|
| `CLAUDE.example.md` | A line in the project's own `CLAUDE.md` |
| `CLAUDE.local.example.md` | The folder's `CLAUDE.local.md`. `mount` writes it |
| `settings.local.example.json` | The folder's `.claude/settings.local.json`. `mount` writes it, except in a project workspace |
| `user-settings.example.json` | Merged into `~/.claude/settings.json` |

### Any starting point can reach a vault outside the Root Vault.
A workspace's folders can be module vaults cloned anywhere, not only modules of the Root Vault; a module vault maps any Meta, the Root Vault's or a clone of its own; and the default vault can be a module vault too. The Root Vault is only where everything sits together on the main machine.

### A project workspace keeps its own docs first.
Claude Code loads no guide from a folder in `additionalDirectories` ([[Modular Vault Constraints]]), so a project that only adds the folders starts with its own `CLAUDE.md` alone. Its one line says when the vault matters, and sends the session to a module's own `CLAUDE.md` before it writes there; that guide then decides what the session may do. An agent workspace that works in the wiki all the time imports the guides instead, so they load every session.

## Two ways to import
|  | **Main: settings and an import** (Meta's way) | Alternate: `--add-dir` |
|---|---|---|
| Folders added by | `additionalDirectories` in the project's `.claude/settings.local.json` | `--add-dir` at launch, or `/add-dir` in a running session |
| Guides loaded by | An `@` import of each module's `CLAUDE.md` in the project's guide | `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD` set in `env` |
| `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD` | No effect | Required |
| Set up | Once per machine, by the setup script's `mount` step | On every launch |
| Launch flags | None, so it works in any client | One per folder |

Meta adopts the main way because an agent workspace or a module vault keeps its mounts in its own folder and needs nothing at launch, which a client such as Claudian or VS Code can't pass anyway. The alternate suits a one-off CLI session, or an agent a script launches.

### Main: settings and an import
For an agent workspace or a module vault, which keeps its own folder:
1. Run the setup script's `mount` step with the modules it reads: `mount <folder> Meta Personal`. It finds Meta, the Root Vault and each module as the README in `Meta/vault-plugin/` says, then writes:
   - an `@` import of each module's guide into the folder's `CLAUDE.local.md` (an import in its `CLAUDE.md` would work the same);
   - the module folders into `additionalDirectories` in its `.claude/settings.local.json`, with an `Edit` deny that keeps Meta read only and, when it uses a Root Vault, that vault's project-relative `Read` and `Edit` denies, rewritten as absolute rules.
2. Approve the imports in the first interactive session. Until then, print-mode runs (`claude -p`) skip them.

Adding `Meta` this way brings the shared rules (`Meta/CLAUDE.md`) as well. Imports and settings take no variables, which is why the script writes the paths out; run it again after the vault or Meta moves.

### Alternate: `--add-dir`
The folders come from the launch flag, and their guides from the environment variable:
```json
{ "env": { "CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD": "1" } }
```
Without it, a folder added with `--add-dir` brings no guide.

> [!warning] The variable doesn't reach `additionalDirectories`
> `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD` loads the guides of folders added with `--add-dir` or `/add-dir` only. Folders listed under `additionalDirectories` become readable, but their guides don't load, with the variable or without it ([[Modular Vault Constraints]]). So the two halves don't mix: a folder in the settings needs an `@` import.

**In a project**, such as a repo you open in VS Code:
1. Save the variable, with the fence below, as `<project>/.claude/settings.local.json`.
2. Start with the folders added: `claude --add-dir <vault>/Motor --add-dir <vault>/Coding`. In a running session, use `/add-dir <vault>/Motor` and so on.

**For an agent**:
1. Save the same settings as a file outside the vault, such as `vault-mounts.settings.json`.
2. Run it with the folders added, and the task after `--`:
   ```
   claude -p --settings vault-mounts.settings.json --add-dir <vault>/Knowledge -- "<task>"
   ```

> [!question] Not yet tested
> `/add-dir` typed in a running session. If the folder's guide doesn't load, start the session with `--add-dir` instead.

## What the session gets
```
<your project>\            session starts here: its own guide and settings
  + <vault>\Motor\         ┐
  + <vault>\Coding\        ├ added: each brings its own CLAUDE.md
  + <vault>\Knowledge\     ┘   read everything · add sources to raw\ · wiki\ refused
    <vault>\ everything else   reads and writes refused · the vault guide isn't loaded
```

| Part of the vault | In an outside session, with the fence below |
|---|---|
| [[Motor/CLAUDE]], [[Coding/CLAUDE]], [[Knowledge/CLAUDE]] | In an agent workspace, loaded at start, one per added folder: through the import, or through the variable with `--add-dir`. In a project workspace, read when its line sends the session there |
| `<folder>/raw/` | Read; new sources added at the top |
| `<folder>/wiki/`, `<folder>/.claude/` | Read only |
| The vault guide (the root `CLAUDE.md`), rule files, templates | Not loaded; reads refused |
| Every other folder, private folders included | Reads and writes refused |

Add only the folders a task needs: Motor and Coding for firmware work, Knowledge for general research.

A session started inside a vault folder would load the vault guide from its parent folder and none of the vault's settings. A session started in its own project, with the folders added, loads only their own guides and its own settings. How Claude Code, Obsidian and git each draw these boundaries, and the other ways of mounting a folder: [[Modular Vault Constraints]].

## The fence
The same permissions serve either way in, for a project and an agent alike:
```json
{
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
- `mount` writes the `Edit` deny that keeps Meta read only and, when it uses a Root Vault, that vault's project-relative `Read` and `Edit` denies, such as its private folders, rewritten as absolute rules. Rules the Root Vault's settings already write with an absolute path (`//…`), such as a deny on another drive, aren't carried. Add those you need, and the rest of the fence, to the same `settings.local.json` by hand.

| Setting | What it does |
|---|---|
| `blockReadsOutsideWorkingDirectories` | Read, Grep and Glob refuse anything outside your project and the added folders |
| `blockWritesOutsideWorkingDirectories` | The edit tools refuse the same |
| `Edit(...)` rules | Wiki pages, the modules' guides, schemas and settings, and the owner's own notes inside the added folders can't be changed |
| `Bash(*<vault name>*)` | Refuses any shell command that names the vault, including the added folders. Claude reads those with Read, Grep and Glob instead |

## A session with no vault mapped
A session started in a folder that nothing maps, with no guide (`CLAUDE.md`, `CLAUDE.local.md`), no git repository and no vault at or above it, can still keep what's worth keeping. With `VAULT_DEFAULT_DIR` set in the user settings and the `vault-default` plugin on, its session-start hook names that folder, usually one module, and tells Claude to file there by its guide, as a session in that vault would; with `VAULT_DEFAULT_FILING` set to `inbox`, it queues captures in the folder's `Inbox/` instead, for a vault session to file later. The hook names the folder rather than importing its guide, so nothing from the module enters the session until something is filed. Setup and opting a folder out: the README in `Meta/vault-default/`.

## A module vault
A module with a wiki, such as `Coding/`, cloned on its own and opened as a vault of its own. It gets Meta one of two ways:

|  | **Mapped** (Meta's way) | **Cloned** (an option) |
|---|---|---|
| Where Meta sits | Anywhere: in a Root Vault, or a clone of its own; no Root Vault is needed | Inside the module vault, as `<module vault>/Meta/` |
| Set up | `mount <module vault> Meta`. Meta is `--meta`, else `$VAULT_META_DIR`, else the Meta whose script you ran, else the Root Vault's (the README in `Meta/vault-plugin/`) | `git clone <Meta's origin> <module vault>/Meta`, then `mount <module vault> Meta --meta <module vault>/Meta` |
| Claude gets | Meta's shared rules beside the module's guide, and the routines and scripts, working on the module vault's own wiki (`/tidy` aside, below) | The same |
| Obsidian gets | The module's own notes. Meta's templates, classes, Bases and the cover script don't work there | Meta's object-note system too: its templates, classes and Bases |
| Meta in the session | Read only: `mount` writes an `Edit` deny on it, and it is changed where it lives | Read only the same way; updated with a pull inside `Meta/` |
| Costs | Run `mount` again after Meta moves | One more clone to pull |

### Both ways mark the folder as its own vault root.
`mount` takes a target that holds a `CLAUDE.md` and a `wiki/` folder as a module vault. When Meta is among the modules it maps there, it writes `VAULT_ROOT_DIR` (the module vault) and `VAULT_META_DIR` (Meta's folder) into the `env` block of the module vault's `.claude/settings.local.json`: the **module vault marker**. The vault scripts read it, or find the cloned `Meta/CLAUDE.md`, and treat the module vault as the vault root, so they never reach a Root Vault that `VAULT_ROOT_DIR` in the user settings may name. The table of local paths in `CLAUDE.local.md` says that a path starting `Meta/` means the mapped folder, so Meta's rules read the same in either way.

### Mapped, module vaults can share one Meta; cloned gives Obsidian the rest.
Mapped, the module vaults on a machine can all read the same Meta, so one pull updates them all, though each `mount` can name a different one. But Obsidian's vault ends at the module vault's folder, so a Meta mapped from elsewhere is outside it: the templates, the Fileclass classes and the Bases are missing, and wiki covers can't be rendered there. A clone puts them back, at the price of one more repository to pull. A junction to a shared Meta would give Obsidian the same files without a clone, but Claude follows a junction to the real folder and loads the guides above it ([[Modular Vault Constraints]]), so a junction into a Root Vault would bring the Root Vault's guide too.

### The module vault's own files stay out of its repository.
`CLAUDE.local.md` and `.claude/settings.local.json` hold this machine's paths, and a cloned `Meta/` is a repository of its own, so none of the three belongs in the module's history. The module templates' `.gitignore` lists all three. `mount` warns about each of the two files when the target is in a git repository that doesn't ignore it, and leaves `.gitignore` to you.

## Limits
- **A workspace reads and adds sources only.** Wiki pages follow [[Knowledge Objects]], the templates and the classes, and all of them sit outside the added folders. New sources wait in `raw/` for `/ingest` in a vault session. The shared rules, templates and classes are all in Meta now, which a workspace can map; what still holds this back is the routines, which take the folder the session starts in as the vault.
- **A module vault with Meta compiles its own wiki.** Its session follows the module's guide with Meta's rules, as a vault's own guide, and `/ingest`, `/ask` and the index script work on its `wiki/`. The index keeps the name the wiki already uses, else the folder's name.
- **`/tidy` runs from the Root Vault.** In a module vault, mapped or cloned, its checks stop and say so. With Meta mapped, every link into Meta would show as missing.
- **The shell fence works by name.** It catches commands that spell out the vault's folder name. A command that reaches the vault without naming it, through a relative path for example, isn't caught.
- **The blocks cover everything outside the project,** such as an SDK or toolchain folder. Add each folder a project needs to `additionalDirectories`, or with `--add-dir`, as well.
- **Links can be followed only into added folders.** A link to a domain hub or into a personal folder can't be. The modules' guides tell the session to say so when an answer depends on one.
- **The three modules' guides share their Finding and Writing sections.** Change all three together.
- `blockWritesOutsideWorkingDirectories` needs Claude Code v2.1.314 or later.
