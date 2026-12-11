---
type: doc
fileClass: Doc.class
created: 2026-12-04
updated: 2026-12-11
status: stable
domain:
  - "[[AI.domain]]"
aliases:
  - Vault Packaging
inputs:
  - "[[Modular Vault Constraints]]"
  - "[[Vault Outside Sessions]]"
  - "[[Vault Packaging Comparison]]"
tags:
  - vault-design
created_by: claude
---

# Modular Vault

> [!abstract] Summary
> A **modular vault** is one Obsidian vault made of many git repositories. **Meta**, the shared core, is one repository, cloned into every Root Vault. Each **module**, the wiki of one domain, team or subject, is another. The **vault root** stays the owner's: a repository of its own, or none. A new vault starts as a clone of **MetaVault**, a starter holding the root's first files with Meta as a submodule, and the owner then points its history at their own remote. A module is the unit of sharing: another machine clones it, a team syncs it, a project or an agent maps it, and a session that nothing maps files into the default one. A module with a wiki can also open on its own as a **module vault**, with Meta mapped in or cloned in.
>
> The terms: [[#Terms]]. What each tool allows: [[Modular Vault Constraints]]. Sessions in other projects and module vaults: [[Vault Outside Sessions]]. Why Meta is a repository of its own: [[Vault Packaging Comparison]].

## Decisions
| Decided | Instead of | Because | More |
|---|---|---|---|
| **Meta is a repository of its own**, cloned into every Root Vault | A framework repository at the vault root, with Meta one of its folders; a repository whose work tree is the vault root | An existing vault keeps its root, an update touches only `Meta/`, and nothing personal can reach Meta's origin | [[Vault Packaging Comparison]] |
| **A new vault starts from MetaVault**, a starter with Meta as a submodule | Meta's setup script writing the root from nothing | One clone brings the root's first files and Meta, and Meta stays only Meta | [[#A new vault starts from MetaVault]] |
| **One repository per module**, recorded by the vault's repository as a submodule, or ignored by it | `git subtree`, sparse copies of one repository | Each module commits, syncs and is cloned on its own; as a submodule, each vault commit also pins the module's commit | [[Modular Vault Constraints#Git's constraints]] |
| **One Obsidian vault** around everything | A nested vault per module, or sibling vaults | Links, Bases and backlinks work across modules; nested vaults fail on mobile for some users | [[Modular Vault Constraints#Obsidian's constraints]] |
| **A module never names its own folder** | Bases that name `Coding/wiki/…`, path links | A clone works at any path, under any name | [[Base Filters and Views]] |
| **Sessions elsewhere map the modules they use** | Starting a session inside a module of the main vault | That session loads the root guide from the parent folder, and none of the root's settings | [[Vault Outside Sessions]] |
| **A session that nothing maps files into the default vault** | Losing what the session learns | One folder, usually the Personal module, catches it | [[Vault Outside Sessions#A session with no vault mapped]] |
| **A module vault maps Meta from wherever it sits**, read only; a clone of Meta inside it stays an option | The vault plugin loading Meta; a junction to a shared Meta | Meta's location becomes one setting, which can later point into plugin space; a junction loads the guide above Meta's real folder | [[Vault Outside Sessions#A module vault]] |

## Terms
| Term | Means | Example |
|---|---|---|
| modular vault | The design: one Obsidian vault made of many git repositories | — |
| **Root Vault** | A vault that hosts modules: a clone of Meta and module repositories, beside the owner's own folders | `my-vault/` |
| **MetaVault** | The starter a new Root Vault is cloned from: a root guide, `.claude/`, `.obsidian/`, and Meta as a submodule | `MetaVault/` |
| vault root | The top folder of any vault, `VAULT_ROOT_DIR` | — |
| vault | A Root Vault or a module vault | — |
| module | A git repository with its own `CLAUDE.md` and `SCHEMA.md`: Meta, or a module vault | `Meta/`, `Coding/` |
| **module vault** (also vault module) | A module holding a wiki or records, and a vault in its own right: inside a Root Vault, or opened on its own with Meta mapped or cloned in | `Coding/`, `Personal/` |
| Meta | The core module every vault uses | `Meta/` |
| **workspace** | A folder outside any vault whose sessions map modules | — |
| project workspace | A project's own folder | a firmware repository |
| agent workspace | The folder an agent harness runs one agent in | — |

**Casing:** "Root Vault" is capitalized, which also keeps it apart from "vault root", the folder. Every other term is lowercase; Meta is a name. "Module vault" is preferred over "vault" wherever the kind matters.

Two established names come close, and neither is adopted:
- A Root Vault is a **meta repo** in the sense of `mateodelnorte/meta`: a git repository that lists the others and keeps their folders out of its own history[^meta-readme].
- A workspace that maps several folders is close to a VS Code **multi-root workspace**, several project folders in one window[^vscode-multi-root].

## Where everything goes
| What | Where |
|---|---|
| Shared always-on rules | `Meta/CLAUDE.md`, imported by each vault's root guide |
| Routines and rule files | `Meta/vault-plugin/`, `Meta/Claude/` |
| Templates, classes, Bases, the default domain hubs | `Meta/`; a vault's own hubs can sit in any folder |
| Wiki tools: covers, figures, indexes | `Meta/Claude/Wiki Layout/` |
| The plugins' marketplace (`vault`, `vault-default`) | `Meta/.claude-plugin/`, declared in each vault's project settings |
| A new vault's root guide, Obsidian settings and plugin setting | MetaVault, the starter, copied once; this machine's paths go in its `.claude/settings.local.json` |
| Knowledge: sources and their wiki | One module per domain or subject |
| Personal records | A Personal module, with a private origin |
| One vault's own setup: its guide, `.obsidian/`, deny rules, `VAULT_ROOT_DIR`, `wiki-layout.toml` | The vault root (`wiki-layout.toml` sits in Meta's folder, ignored by Meta's git) |
| Which modules a workspace or a module vault maps, Meta among them | Its own `settings.local.json`, with `CLAUDE.local.md` for imports: written by `vault_setup.py mount`, or by hand in a project workspace. Examples for each starting point: `Meta/vault-plugin/examples/` |
| Which folder is the default vault | `VAULT_DEFAULT_DIR`, in each machine's user settings |

## Across machines
![[Modular Vault.canvas]]

| Root Vault | Second Vault | Synced |
|---|---|---|
| Its root | Its root, cloned from MetaVault, then its own | Neither: each root stays on its own machine |
| `Meta/` | `Meta/` | Through Meta's origin |
| `Coding/` | `Coding/` | Through Coding's origin |
| `Knowledge/`, `Personal/` | (not cloned) | Only where cloned |
| `Project/Graphics/` | `Marketing/Graphics/` | Through the team's remote, under different parent folders |

## Modules
### A module can sit anywhere
| Must hold | Why |
|---|---|
| Each vault records the module where it sits, as a submodule or a `.gitignore` line | `Project/Graphics/` in one vault, `Marketing/Graphics/` in another |
| The module never names its own folder | Its Bases find notes by property, or by a path relative to the note that shows them ([[Base Filters and Views]]) |
| Its links are name links | Names are unique, so `[[Page]]` resolves wherever the module sits |
| Settings that list module paths belong to the vault | `wiki-layout.toml` is each vault's own; Meta ships an example |
| The module's own `CLAUDE.md` goes with it | The guide in its parent folder differs per vault |

Each module is its own repository, so git doesn't care where it sits or what its folder is called. The same clone can be `Project/Graphics/` in one vault and `Marketing/Graphics/` in another, both pushing to and pulling from one origin. What breaks a module that moves is anything that names its folder: a Base that filters on a path from the vault root, a path link, or a setting in the module that lists where modules sit.

### A module is the unit of sharing
| Shared with | How | More |
|---|---|---|
| Another machine | Clone it into that machine's vault, under any folder | [[#Across machines]] |
| A team | A folder the team syncs, with its history on a remote whose permissions decide who reads and pushes | [[LLM Wikis by Purpose]] |
| A project or an agent | `vault_setup.py mount <folder> <module>…`, or start the session with `--add-dir` | [[Vault Outside Sessions]] |
| A session that nothing maps | `VAULT_DEFAULT_DIR` and the `vault-default` plugin | `vault-default/README.md` |

A module is to a vault what a repository is to a codebase: one unit with its own subject, guide and history, handed whole to whoever needs it. A team wiki is a module in a folder the team syncs, with its history on a remote the team shares, so the remote's permissions decide who reads and changes it, and the vault has nothing to enforce. That is the access model [[LLM Wikis by Purpose]] sets out for team wikis: one module per team or area.

### Modules link back to one central wiki
Modules link to the central wiki, the Knowledge module, and to the domain hubs, which ship in Meta, so `domain` links resolve in any vault that has Meta. A name link into another module resolves where that module is present and stays unresolved where it isn't. Only the full vault sees every module, so connections across wikis are found and filed there ([[Modular Vault Constraints#How modules connect back]]).

## Meta, the core
- **One repository.** The core's parts change together. One layout change rewrote four templates, the `/ingest` command, thirteen Bases and a rule file at once, and while the plugin lived in another repository, its part of the change sat uncommitted there[^layout]. In one repository, a vault always has one version of the core.
- **Cloned as `Meta/`.** Meta is also the plugins' marketplace, through `.claude-plugin/marketplace.json` at its root. A vault declares its Meta folder as a directory marketplace in its project settings, and Claude Code installs a copy keyed by the plugin's version, so a change ships as a version bump. The same marketplace holds `vault-default`, which can be on in every session without the vault's routines.
- **Setup and updates.** A new vault comes from MetaVault ([[#A new vault starts from MetaVault]]). In an existing vault, Meta's setup script writes the root guide, mostly the import line, and declares the marketplace, and the vault keeps its own Obsidian settings; the commands are in `vault-plugin/README.md`. Updating Meta is a pull inside `Meta/`, which touches nothing else; a vault that holds Meta as a submodule then records Meta's new commit. The copied Obsidian settings drift instead of staying in step.
- **Seen by Obsidian.** The plugin's files are notes too. Each skill is a `SKILL.md`, which breaks the unique-names rule, and commands are notes without properties. `/tidy` skips the plugin's folder, and Obsidian's excluded files should too.
- **Not the vault root.** A framework repository that is the vault root, with Meta one of its folders, sets up a machine in one clone and keeps Obsidian settings in step. But an existing vault would have to become its clone, updates would merge into the owner's tree, and personal files would stay out of its origin only while every ignore rule held. It scored 21 of 34 against 30. Meta's repository with its work tree at the vault root scored 25 and 21: [[Vault Packaging Comparison]].

## A new vault starts from MetaVault
```
MyVault/                     a clone of MetaVault, then the owner's
├─ .git/                     MetaVault's history, until the owner points it elsewhere
│  └─ modules/Meta/          Meta's repository, where a clone with submodules puts it
├─ Meta/                     Meta, a submodule
├─ CLAUDE.md                 the vault's guide, importing Meta's shared rules
├─ .claude/settings.json     turns the vault plugin on; this machine's paths go in settings.local.json
├─ .obsidian/                Obsidian's settings, copied once
└─ obsidian-plugins.json     the community plugins they turn on, installed by Meta's plugin_manifest.py
```

| Step | Done by |
|---|---|
| Clone MetaVault with its submodule | git, in one command |
| Install the Obsidian plugins | Meta's `plugin_manifest.py install`; optional |
| Register Meta as this machine's plugin marketplace | `claude plugin marketplace add ./Meta --scope local`; the shared settings already turn the plugin on |
| Make the history the owner's | Changing or removing `origin` |
| Update Meta | `git submodule update --remote Meta` at the root, then a commit |

The commands are in [MetaVault's README](https://github.com/FireSourcery/MetaVault).

Meta is published as two packages: Meta, the core, and MetaVault, the root a new vault starts from. Meta stays only Meta, so an update touches nothing of the owner's and nothing personal can reach its origin; MetaVault holds what a vault starts with and nothing flows back into it. This replaces the setup script's job of writing a root from nothing, and it holds only for new vaults: an existing vault adds `Meta/` beside its folders as before.

- **No setup script.** Every step is a git or Claude Code command. A clone leaves Meta at the commit MetaVault records, on no branch, and updating from the root with `--remote` needs none. Only someone who changes Meta itself switches it to `main` first.
- **Meta's repository stays in `.git/modules/Meta`.** Deleting the root's `.git` would delete it too, so the owner changes `origin` rather than starting the repository over ([[Modular Vault Constraints#Git's constraints]]). A Root Vault that adopted Meta in place keeps it in `Meta/.git` instead.
- **This machine's paths stay out of the shared settings.** A directory marketplace takes an absolute path[^marketplace-path], so the tracked settings only turn the plugin on, and each machine registers its Meta in its own `settings.local.json`.
- **MetaVault holds the starting Obsidian settings.** Its `.obsidian/` and `obsidian-plugins.json` are the only copy; Meta keeps none. A vault's copy drifts like any copy: a new MetaVault release reaches new vaults, not old ones.
- **MetaVault is cloned, not generated.** GitHub's *Use this template* has been reported to break submodules in the repository it creates[^template-submodules].

## The vault root stays the owner's
The root holds what is particular to one vault. Its guide imports Meta's shared rules and adds the vault's folders, modules and owner. The vault's absolute path is written only in its own Claude settings, `settings.local.json` in a vault started from MetaVault, and its `.obsidian/` starts as MetaVault's or Meta's copy. The outer folders, such as `Inbox/`, `Daily/` and `Thinking/`, are features some rules use; a vault keeps the ones it wants. The root can be a repository of its own, recording Meta and every module as submodules or ignoring them; a vault started from MetaVault is one from its first commit. Without one, the root is whatever MetaVault or the setup script wrote, outside git.

## Personal records and the default vault
The owner's records form a module like any other, Personal, with a private origin. It is usually the **default vault** as well. A session started in a folder that no guide, repository or vault maps would otherwise lose what it learns. With `VAULT_DEFAULT_DIR` set in the user settings and the `vault-default` plugin on, a session-start hook names that folder and tells Claude to file there by its guide. With `VAULT_DEFAULT_FILING` set to `inbox`, it queues captures in the folder's `Inbox/` instead. The hook names the folder rather than importing its guide, so nothing from the module enters the session until something is filed.

## Sessions see only what they map
- **At the root of the Root Vault**, a session loads the vault's guide, Meta's shared rules through it, and the vault's settings.
- **In a project workspace**, a session adds only the module folders it needs, by hand from an example, and loads no guide of theirs: the project's own `CLAUDE.md` comes first, and one line in it says when to look in the vault. A firmware project adds Coding and sees nothing else.
- **In an agent workspace**, a session maps the modules it needs and imports their guides: `vault_setup.py mount` writes an `@` import of each into the folder's `CLAUDE.local.md`, and the folders and the denies into its `settings.local.json`; `--add-dir` works too. An agent harness can give each agent its own set.
- **In a module vault opened on its own**, such as `Coding/` cloned alone, a session maps Meta, and the module vault is its own vault root: Meta's rules load, and the routines and scripts work on its own wiki, `/tidy` aside. Meta comes one of two ways:
  - **Mapped:** `mount` imports Meta's guide from wherever Meta sits, with or without a Root Vault on the machine, and makes Meta read only there.
  - **Cloned:** a clone of Meta inside the module vault, mapped the same way. Obsidian then gets Meta's templates, classes and Bases too.
- **Not inside a module of the Root Vault.** A session started there loads the root guide from the parent folder and none of the root's settings, so `mount` refuses such a folder.

The four places a session starts, each with its configuration, how each way loads guides and settings, the two ways for a module vault side by side, and the limits of each: [[Vault Outside Sessions]].

## Why it works this way
### Three kinds of content
A vault that Claude helps keep holds three kinds of content, with different lives:
- **Knowledge**: sources and their wiki, one domain or subject at a time. It is useful on any machine, to coding and research sessions, and sometimes to a team.
- **Personal material**: the journal, Thinking notes, projects, and records about health, money and home. It is useful to the owner, and must stay in the owner's hands.
- **The core**: the plugins, the rules, the templates and classes the rules name, the Bases and the page tools. Every vault needs it, in the same version.

One repository can't serve all three. It would carry the personal history to every machine that wants a wiki, and a session that needs one domain would load the guide for everything. A modular vault gives each its own repository, so each travels as far as it should. On the main machine it is still one Obsidian vault, with every link, Base and backlink. The requirements in full: [[Modular Vault Constraints#The goal]].

### Three boundaries, drawn separately
Obsidian, git and Claude Code each draw a boundary, and a modular vault lets them differ: one Obsidian vault around everything, one repository for Meta and each module, and one Claude context per session holding only the modules it uses. A separate vault would change only Obsidian's behaviour; git decides what travels together. What each boundary controls: [[Modular Vault Constraints#Three boundaries, drawn separately]].

## Open
> [!question] Not yet tested
> - **To test:** the root guide's `@Meta/…` import loads in Claudian, as it does in the CLI.
> - **To test:** Obsidian's excluded files keep the plugin's notes (commands, `SKILL.md` files) out of search and the graph.
> - **To test:** a module's Bases still show their notes after the module moves.
> - **To test:** a fresh clone of MetaVault: the marketplace added with `--scope local`, and the vault plugin installed by the next session.
> - **To test:** two vaults on one machine each declare `modular-vault` from their own Meta. Claude Code re-fetches a marketplace whose declared source changes, so switching between them may re-point it each time.


[^layout]: The two-layer wiki layout, applied on 2026-12-03: four templates, the `/ingest` command, thirteen Bases and the Wiki Pages rule changed together, and the command's edit waited uncommitted in the plugin collection's repository.
[^marketplace-path]: [Claude Code docs: Settings reference, allowed source types](https://code.claude.com/docs/en/settings-reference#allowed-source-types), read 2026-12-11: a `directory` source's `path` is "the absolute path to a directory containing `.claude-plugin/marketplace.json`".
[^template-submodules]: Reports, not GitHub's documentation: [52ForPeerReview/gh-pages-template, issue 1](https://github.com/52ForPeerReview/gh-pages-template/issues/1), "Template repositories break Git Submodules", and [Research IT, University of Manchester: Advanced GitHub, creating template repositories](https://research-it.manchester.ac.uk/news/advanced-github-creating-template-repositories/), which lists broken submodule links as a limitation. Both are several years old.
[^meta-readme]: `mateodelnorte/meta`, README: a meta repo is "a git repo holding a `.meta.yaml` that lists the others", and its setup example writes the child folders into `.gitignore`, since "the child repos keep their own history". https://github.com/mateodelnorte/meta
[^vscode-multi-root]: Visual Studio Code documentation, *Multi-root Workspaces*: "You can work with multiple project folders in Visual Studio Code with multi-root workspaces." https://code.visualstudio.com/docs/editing/workspaces/multi-root-workspaces
