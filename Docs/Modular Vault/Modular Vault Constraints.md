---
type: doc
fileClass: Doc.class
created: 2026-12-03
updated: 2026-12-11
status: draft
domain:
  - "[[AI.domain]]"
inputs:
  - "[[Vault Outside Sessions]]"
  - "[[Modular Vault]]"
tags:
  - vault-design
created_by: claude
---

# Modular Vault Constraints

> [!abstract] The constraints of a modular vault
> A modular vault splits into git repositories: a framework (Meta), knowledge modules such as Coding and Motor, and the personal notes. Each module can be used on its own, by an IDE session that sees only `Coding/` or by another machine that clones only what it needs, while every module still links back to one central wiki. This note holds what Obsidian, Claude Code and git each allow. The design built on them: [[Modular Vault]]; why Meta is a repository of its own: [[Vault Packaging Comparison]].

## The goal
![[Modular Vault.canvas]]

| #   | Requirement                                                                      |
| --- | -------------------------------------------------------------------------------- |
| R1  | A session sees only the folders it uses: no personal guide, no personal notes    |
| R2  | Modules still link to the central wiki                                           |
| R3  | Knowledge never sees personal notes. Personal notes may see everything           |
| R4  | One Obsidian vault on the main machine, with every link, Base and backlink       |
| R5  | Shared rules, templates and classes reach every session, as wiki pages need them |
| R6  | A module is available on its own on another machine, with its own history        |

Knowledge, compiled from sources, is useful to coding and research sessions on any machine; personal material (the journal, Thinking notes, projects, records) is useful only to its owner. A firmware session should see the modules it needs and nothing else: no personal guide in its context, no route to personal notes. Another machine takes only the modules it wants, and on the main machine everything stays one Obsidian vault, linking to one central wiki. Visibility runs one way: knowledge never sees personal notes, and personal notes see everything.

## Three boundaries, drawn separately
| Boundary | Drawn by | Controls |
|---|---|---|
| **Obsidian vault** | The folder that holds `.obsidian/` | Which links resolve, renames, Bases, plugins, Sync |
| **Claude context** | The folder a session starts in, plus the folders it adds | Which guides load, which files it can reach |
| **Git repository** | The folder that holds `.git/` | History, sync, what can be cloned or published |

A modular vault draws one Obsidian vault around everything, one git repository per module, and a Claude context per session. A module may also carry an `.obsidian/` of its own, which draws a second vault around it.

Earlier designs treated a separate vault as the way to separate a folder, but a vault boundary changes only Obsidian's behaviour. The git boundary decides what travels together.

## Obsidian's constraints
| Behaviour | What it means |
|---|---|
| A vault is everything under the folder holding `.obsidian/`, dot-folders included while Unhide is on | Each module's `CLAUDE.md` is a note too, sharing its name with the root guide. `[[CLAUDE]]` still opens the root one[^checks] |
| `.git` folders aren't indexed, even with Unhide on[^checks] | A module's repository inside the vault changes nothing in Obsidian |
| Links resolve only inside the open vault[^nested] | A module opened as a vault of its own shows its links outward as unresolved, and tapping one creates an empty note |
| Only moves made in Obsidian rewrite links | A move by shell or `git mv` breaks path links. Name links survive, because names are unique |
| Bases filter by folder strings | A Base that names `Coding/wiki/…` shows nothing once the module sits elsewhere[^checks] |
| Nested vaults are advised against, and fail on mobile for some users[^forum] | A module's own `.obsidian/` stays optional: the main vault holds every module as a folder either way |
| Sync has one remote per vault; excluded folders are set per device[^sync] | A phone can skip modules without any vault boundary |

In short, one vault keeps every link working, git inside it is invisible to Obsidian, and Bases are the weak point: no move rewrites the folder strings they filter by.

## Claude Code's constraints: guides load up the tree, settings don't
```
drive/
└─ Root Vault/                 CLAUDE.md ......... loads for every session started anywhere below
   ├─ .claude/settings.json    ................... read only by a session started right here
   └─ Coding/                  ← start here: Coding's CLAUDE.md and settings.json load too
      └─ wiki/                 CLAUDE.md ......... loads once Claude works on a file here

project/                       ← start here, then add Root Vault/Coding
   + Root Vault/Coding/        its own guide files: only with CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD
                               its parents' guides: never · its settings: never
```

| Tested[^tests] | Start at the vault root | Start inside `Coding/` | Start in a project, add `Coding/` |
|---|---|---|---|
| Root guide | ✓ | ✓, from the parent folder | ✗ |
| Coding's own `CLAUDE.md` | Once Claude works in `Coding/` | ✓ | ✓, with the variable |
| Root `settings.json` | ✓ | ✗ | ✗ |
| Coding's own `settings.json` | ✗ | ✓ (docs) | ✗ |
| The project's settings | | | ✓ |

| Mechanism                                                                     | Behaviour                                                                                                                                                                                                                      |
| ----------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `@path` imports                                                               | Resolve from the importing file. An import from outside the working folders asks for approval once[^memory]                                                                                                                    |
| A guide reached twice, by an `@` import and again up the tree                 | Loads once. Claude Code tracks loaded guides by path, so a guide imported by the root (`@Meta/CLAUDE.md`) needs no workaround[^tests]                                                                                          |
| `claudeMdExcludes`                                                            | Drops named guide files, matched by absolute-path glob, from any settings level[^memory]                                                                                                                                       |
| `blockReadsOutsideWorkingDirectories`, `blockWritesOutsideWorkingDirectories` | The file tools refuse paths outside the working folders, in every permission mode. Shell commands aren't covered[^settings]                                                                                                    |
| `additionalDirectories` in settings                                           | Still an option, less needed once modules are cloned through git. Tested: from an untrusted project's own settings the folders weren't added, and through `--settings` they were readable but their guides didn't load[^tests] |
| A junction to a module folder                                                 | The session follows it to the real folder and loads the guides above it, so it separates nothing[^tests]                                                                                                                       |
| Auto memory                                                                   | One memory folder per git repository, unless `autoMemoryDirectory` names another[^memory]                                                                                                                                      |

Guide files load from the folder a session starts in and every folder above it, joined from the drive root down, so the closest is read last. A `CLAUDE.md` in a subfolder loads only when Claude first works on a file there[^memory], in the CLI and in Claudian alike[^tests]. Settings don't follow the tree: `.claude/settings.json` is read only from the starting folder[^settings]. So a session started inside a module of the main vault gets the root guide but none of the root's settings, its deny rules included.

An added folder brings its own guide files (`CLAUDE.md`, `.claude/CLAUDE.md`, `.claude/rules/*.md`) only with `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD` set[^memory], and never its parents' guides or its settings. A machine that wants one module alone clones it and starts a session inside it, so the added-folder routes matter mainly for sessions in other projects on the main machine.

## Git's constraints
| Behaviour | What it means |
|---|---|
| A repository inside another is either ignored by the outer one or recorded as a submodule | Either way each module commits and syncs on its own; as a submodule, each vault commit also pins the module's commit |
| A clone with submodules puts each submodule's repository in the outer one's `.git/modules/`, and leaves a `.git` file in its folder that points there[^starter] | Deleting the outer `.git`, as when a vault replaces a starter's history, deletes the submodule's history too, unless its repository has first moved into its own folder |
| `git submodule add` on a folder that already holds a repository records it in place, without cloning[^starter] | A vault can record a module, or Meta, that is already there |
| Where an ignored repository sits is the outer vault's business | One module can sit at `Project/Branding/` in one vault and `Marketing/Branding/` in another, pulling from the same origin |
| A root `.gitignore` is read by every repository whose tree holds it, and outranks each one's `info/exclude`[^gitignore] | Two repositories can't share a root and both carry their own `.gitignore` |
| A repository's work tree can sit above its `.git` (`core.worktree`), and a sparse checkout leaves out the files its patterns don't name[^worktree] | Meta's `.git` can stay in `Meta/` while its work tree is the vault root, and a vault can check out only `Meta/` of a tree that also holds root files |
| A sparse checkout clears the skip mark on a left-out file that is already present, unless `sparse.expectFilesOutsideOfPatterns` is set[^sparse]. Patterns outside cone mode are set only from the work tree's top[^worktree] | A vault's own files at the same paths as the repository's left-out ones show as changed without that setting. A checkout made before the patterns apply overwrites them: in testing it replaced the vault's own `CLAUDE.md` and `.obsidian/app.json` |
| Git records no renames. It infers them from file contents[^diff] | `git mv` and Obsidian's move give the same history. Commit a large move apart from edits: past about 1,000 changed files git can skip pairing them |
| Pushes to an origin must be fast-forwards | Each clone pulls before it pushes |

## Ways to use a module
| Way | How | Guides | Settings | For |
|---|---|---|---|---|
| **Clone it** | `git clone <module origin>` into a folder of any vault | Its own `CLAUDE.md`, plus whatever guide sits in the folders above it | Its own, when a session starts inside it | Another machine: the main way |
| **Add it to a session** | `--add-dir`, or `/add-dir` in a running session | Its own `CLAUDE.md`, with the variable; never its parents' | The project's | An IDE session in another project on the same machine ([[Vault Outside Sessions]]) |
| **Mount it** | `vault_setup.py mount <folder> <module>…` | Its own `CLAUDE.md`, through an `@` import in the folder's `CLAUDE.local.md`, approved once | The folder's own, with the module in `additionalDirectories` | A project or agent that keeps its own folder, with no launch flags ([[Vault Outside Sessions]]) |
| **List it in settings** | `additionalDirectories` | Readable, but its guide didn't load in tests | The project's | A standing setup, less needed once modules are cloned |
| **Be the default** | `VAULT_DEFAULT_DIR` and the `vault-default` plugin | None: a session-start hook names the folder, and Claude reads its guide only to file there | The session's own | A session that no guide, repository or vault maps |
| **Start inside it** | Open a session in the module's folder, or open the folder as a vault, with its own `.obsidian/`, so Claudian starts there | Its own, plus the root guide when it sits inside the main vault | Its own | Working on one module. Inside the main vault, the root guide comes along |

## How modules connect back
| Connection | Works in | Breaks when |
|---|---|---|
| Name links, `[[Concept]]` | The full vault, and any session that has the target's module too | The target's module isn't there |
| `domain` links to hubs | Any vault with Meta | Meta isn't cloned |
| Bases | Obsidian | A Base names a module's path and the module sits elsewhere |
| Finding connections across wikis | A full-vault session: `/tidy` link suggestions, graphify, a pass over every page's `description` | |

The full vault is the master wiki: only it sees every module, so it finds the connections and files them in the central wiki's `analyses/`. Sessions with one module draw on that work; they don't produce it.

## Considered and dropped
| Approach                                                   | Why it went                                                                   |
| ---------------------------------------------------------- | ----------------------------------------------------------------------------- |
| Sibling vaults beside a central wiki vault                 | Links break between vaults, so there is no one vault                          |
| Sparse copies of the one vault repository                  | Every copy carries the whole history, personal notes included                 |
| A folder mirrored out with `git subtree`                   | Synced by hand, and the vault stays one repository                            |
| A junction as a mount point                                | The session follows it to the real folder, guides and all                     |

## What others do
Karpathy's pattern keeps one wiki per purpose, each with its own schema file, and lists personal tracking and research as separate uses[^karpathy]. One guide builds a single brain with project folders that each carry their own `CLAUDE.md`, and opens a project folder as its own vault so that "Claude sees one project, not the chaos"[^0xkkai]. Another advises "don't build a second brain per project": every repository's `CLAUDE.md` points at the one vault, with "Do NOT read the wiki for general coding questions" as the cost control[^danikkk]. The Grok guide keeps one shared vault split into folders, with one bot per job, because one bot holding "rules for five jobs" makes the rules fight[^grok]. They converge on one knowledge base with a small, job-specific context per session, which is what modules give.

> [!question] Not yet tested
> - `/add-dir` typed in a running session: does the folder's guide load?
> - `additionalDirectories` once a project is trusted interactively.
> - A module's Bases, filtering relative to the note that shows them, after the module moves.

[^memory]: [Claude Code docs: How Claude remembers your project](https://code.claude.com/docs/en/memory), read 2026-12-03.
[^settings]: [Claude Code docs: Settings files and precedence](https://code.claude.com/docs/en/settings), read 2026-12-03.
[^tests]: Headless Claude Code sessions (v2.1.331) started from scratch folders on 2026-12-03 and 2026-12-04, and a Claudian session at the vault root. On 2026-12-10 a Claudian session at the vault root read files in `Meta/`: `Meta/CLAUDE.md`, already imported by the root guide, didn't load again, and `Meta/Module Templates/Subject/CLAUDE.md` loaded once a file beside it was read.
[^nested]: [Obsidian forum: Are nested vaults still not recommended?](https://forum.obsidian.md/t/are-nested-vaults-still-not-recommended-supported/42211).
[^forum]: [Obsidian forum: Nested vaults, usage and risks](https://forum.obsidian.md/t/nested-vaults-usage-and-risks/6360).
[^sync]: [Obsidian help: Sync settings](https://help.obsidian.md/sync/settings).
[^checks]: Checked on 2026-12-03 and 2026-12-04: Obsidian's file index holds nothing under `.git/`, `[[CLAUDE]]` resolves to the root guide from notes in every folder, and the filters in `Coding/wiki/*.base` name `Coding/wiki/…`.
[^gitignore]: [gitignore documentation](https://git-scm.com/docs/gitignore): patterns from `.gitignore` files take precedence over `$GIT_DIR/info/exclude`.
[^worktree]: Tested on 2026-12-11 with git 2.51 in scratch folders: an upstream holding root files and `Meta/`, cloned without checkout into the `Meta/` folder of a vault that had its own `.git`, `CLAUDE.md` and `.obsidian/`, with `core.worktree` set to the vault root and the sparse pattern `/Meta/`.
[^starter]: Tested on 2026-12-11 with git 2.51 in scratch folders: a starter repository holding Meta as a submodule, cloned with `--recurse-submodules`. Meta's repository was in `.git/modules/Meta` and `Meta/.git` was a file pointing there. Deleting the root's `.git` left `Meta/` without a repository. With Meta's repository first moved into `Meta/.git`, it survived, and `git submodule add` recorded it again ("Adding existing repo at 'Meta' to the index").
[^sparse]: [git-config documentation](https://git-scm.com/docs/git-config), `sparse.expectFilesOutsideOfPatterns`.
[^diff]: [git-diff documentation](https://git-scm.com/docs/git-diff): rename detection (`-M`) and its limit (`-l`, `diff.renameLimit`).
[^karpathy]: [[LLM Wiki idea file (Andrej Karpathy)]].
[^0xkkai]: [[Second brain built around a CLAUDE.md file (0xkkai)]].
[^danikkk]: [[Four repos for a Claude second brain (danikkk_wqs)]].
[^grok]: [[My Grok Bot Personal Team 6 Bots, 1 Vault, 1 Master Prompt (Full Guide)]], a saved web page not yet in the wiki.
