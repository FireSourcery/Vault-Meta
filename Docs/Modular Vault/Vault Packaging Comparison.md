---
type: doc
fileClass: Doc.class
created: 2026-12-09
updated: 2026-12-11
status: stable
domain:
  - "[[AI.domain]]"
inputs:
  - "[[Modular Vault]]"
  - "[[Modular Vault Constraints]]"
tags:
  - vault-design
created_by: claude
---

# Vault Packaging Comparison

> [!abstract] Decision
> **Meta is a repository of its own** (adopted, 30 of 34). Two layouts score lower: Meta **under a framework repository** that is the vault root (rejected, 21), and **Meta's work tree at the root**, whose `.git` stays in `Meta/` while it checks out from the vault root, all of its tree in a new vault or only `Meta/` in an existing one (25 in folder mode, 21 in root mode). Both put the owner's files inside the framework's working tree, so personal files stay out of its origin only by configuration. The framework layout also makes an existing vault become its clone and merges every update into the owner's tree; the work-tree layout avoids both, but its checkout rests on settings a plain clone doesn't make. Where the outer folders keep their history is a separate choice, open to all three. How the adopted layout works: [[Modular Vault]].

## Scores
2 meets it · 1 partly · 0 doesn't. The work-tree layout is scored for each mode: folder · root.

| | Weight | **Meta as a repository** | Meta under a framework repository | Meta's work tree at the root (folder · root) |
|---|---|:-:|:-:|:-:|
| G1 One version | gate | **✓** | ✓ | ✓ |
| G2 Personal stays | gate | **✓**, by structure | ✓, by configuration: a whitelist, each machine's exclude, or a private fork | ✓, by configuration: a whitelist in Meta's own exclude |
| C1 Setup | 2 | **2**, a clone of MetaVault and one command | 2, with the local files | 2 · 2, with the setup script |
| C2 Existing vault | 3 | **2** | 1: the root must become the framework's clone | 2 · 2: an existing vault takes folder mode, and its `.gitignore` can't name `Meta/` |
| C3 Updating | 3 | **2** | 1: merges into the owner's tree; tracked `.obsidian/` files conflict | 2 · 1: root mode pulls the tracked `.obsidian/` files too |
| C4 Privacy by structure | 3 | **2** | 1: personal files sit in the framework's tree | 1 · 1: personal files sit in Meta's work tree |
| C5 Obsidian settings | 1 | **1** | 2 | 1 · 2 |
| C6 Guides load | 2 | **2** | 1: the owner's guide from `CLAUDE.local.md`, untested in Claudian | 2 · 1: root mode, as the framework |
| C7 Friction | 2 | **1** | 1 | 0 · 0: four settings a plain clone doesn't make; one wrong command overwrites the vault's own guide |
| C8 Fewer moving parts | 1 | **1**, one more repository at the root if tracked | 2 | 1 · 1 |

```
Meta as a repository                     ██████████████████████████████  30
Meta's work tree at the root, folder     █████████████████████████       25
Meta under a framework repository        █████████████████████           21
Meta's work tree at the root, root       █████████████████████           21
                                                                       of 34
```

> [!question] Scores that could move
> - **C2** is 0 for the framework layout in a vault whose root is already a repository, and 2 for a new vault.
> - **C3** rises toward 2 for the framework layout and root mode if they track fewer `.obsidian/` files.
> - **C6** is 2 for the framework layout and root mode if `CLAUDE.local.md` loads in Claudian.
> - **C7** of the work-tree layout rises to 1 if its sharp edge is guarded, so that no checkout can run before the sparse patterns apply.
>
> At its best on all of these, the framework layout reaches 29 of 34, root mode 26 and folder mode 27, each still short of 30.

**Criteria**, with their weights:

| | Criterion | Weight | Why it matters |
|---|---|---|---|
| G1 | Rules, templates and tools change together | gate | One layout change touched 4 templates, the `/ingest` command, 13 Bases and a rule file at once[^layout]. Every layout keeps the core in one repository |
| G2 | Personal notes never reach the framework's origin | gate | Not scored: an option that fails it is out |
| C1 | Fast setup on a new machine | 2 | A second machine should be a few commands, not a checklist |
| C2 | Adopting into an existing vault | 3 | Meta is published for vaults that already exist, many with a repository of their own |
| C3 | Updating the framework | 3 | Meta changes often, and an update should touch nothing of the owner's |
| C4 | Privacy by structure | 3 | A boundary drawn by the layout can't be undone by one missing ignore rule |
| C5 | Obsidian settings travel with the core | 1 | Template and class folders, plugin list |
| C6 | The right guides load in every kind of session | 2 | Claudian at the root, the CLI, an added folder, a module alone elsewhere |
| C7 | Friction afterwards | 2 | Unusual git setups, extra commands, Obsidian side effects |
| C8 | Fewer moving parts | 1 | Each repository is one more thing to commit and keep in sync |

No criterion counts the one-time work of moving from one layout to another, such as Meta's tree gaining a `Meta/` folder for the work-tree layout.

## The three layouts
![[Layout Comparison.canvas]]

Where the outer folders keep their history, in the root's repository, a repository of their own or none, is open to all three layouts, so it isn't scored.

### Meta as a repository (adopted)
- `Root Vault/`, the vault's own repository or none: its guide, which imports Meta's shared rules, `.obsidian/`, Meta and the modules recorded as submodules or listed in its `.gitignore`, and the outer folders
  - `Meta/`, a repository of its own: the plugins, rules, templates, classes, Bases, default domain hubs and tools
  - `Coding/`, `Knowledge/` …, a repository each
- `Second Vault/`, cloned from the MetaVault starter, then pointed at the owner's remote: its root guide and `.obsidian/`, copied once
  - `Meta/` and `Coding/`, clones of the same repositories, `Meta/` as a submodule

Three things follow from Meta being a repository of its own:
- **Adoption.** An existing vault adds `Meta/` beside its folders and runs the setup script. Its root, and its repository if it has one, stay as they are; the root records `Meta/` and each module as a submodule, or its `.gitignore` lists them.
- **Updates.** A pull inside `Meta/` changes Meta's files and nothing else, so an update never meets the owner's edits.
- **Privacy by structure.** Meta's tree holds only Meta, so nothing personal can reach its origin, whatever the owner's ignore rules say.

What it lacks is a root of its own on a new machine. A second package supplies it: MetaVault, a starter holding the root's first files with Meta as a submodule. A new vault is then one clone and one command that registers Meta as the plugin marketplace, about as many steps as the framework's clone and its local files ([[Modular Vault#A new vault starts from MetaVault]]). The price is that the starter's Obsidian settings are copied once and drift instead of staying in step.

### Meta under a framework repository (rejected)
- `Root Vault/`, the framework's repository: `CLAUDE.md` (the shared rules), `.claude/`, chosen `.obsidian/` files, and `Meta/`, a folder with no `.git` of its own. Not in git: `CLAUDE.local.md` (the owner's guide), `.claude/settings.local.json` (the vault's path) and `.git/info/exclude`, which ignores or includes the outer folders
  - `Coding/`, `Knowledge/` …, a repository each
- `Second Vault/`, the same framework clone, with its own local files and `.obsidian/` workspace
  - `Coding/`, a clone

This layout makes the vault root the framework's repository. `Meta/` is one of its folders, tracked together with the shared root guide, the Claude settings and chosen `.obsidian/` files. The owner's files share the tree: their guide moves to `CLAUDE.local.md`, the vault's path to `.claude/settings.local.json`, and the outer folders are kept out by a whitelist `.gitignore` or each machine's `.git/info/exclude`, or included in a private fork of the framework. Its strengths are real: one clone brings the guide, the settings and Meta, the shared Obsidian settings stay in step, and there is one repository fewer. It loses on four points.

- **Adoption.** An existing vault has to become the framework's clone. A repository already at its root either merges the framework's unrelated history or gives way, and the root guide is replaced by the shared rules.
- **Updates.** A pull at the root merges the framework's changes into the owner's tree. Tracked files the owner also changes conflict, above all the `.obsidian/` files that Obsidian rewrites as it runs.
- **Privacy by configuration.** Personal files sit inside the framework's tree, kept out of its origin only by ignore rules. One missing rule, or a `git add -A` at the root, sends them to the framework's origin. The rules also bind each other: a tracked `.gitignore` outranks `.git/info/exclude`[^gitignore], so a whitelist leaves a machine nothing to include, and including the outer folders takes a framework `.gitignore` that doesn't list them, a private fork in effect.
- **Guides.** The owner's guide loads from `CLAUDE.local.md`, which hasn't been tested in Claudian.

If new machines become frequent, or copied Obsidian settings start to drift in practice, this layout is still reachable. Meta's paths (`Meta/Templates/`, `Meta/Classes/`, `Meta/vault-plugin/`) are the same in both, so the switch is folding Meta's history into a root repository and moving the owner's guide into `CLAUDE.local.md`.

### Meta's work tree at the root (scored lower)
```
Root Vault/                    the owner's repository, or none
├─ CLAUDE.md .claude/ .obsidian/   root mode: Meta's shared files · folder mode: the owner's own
├─ CLAUDE.local.md             root mode: the owner's guide, not in git
├─ Meta/                       holds Meta's .git, whose work tree is Root Vault/
│  └─ Claude/ Templates/ Classes/ Bases/ vault-plugin/ …
├─ Inbox/ Daily/ Thinking/ …   inside Meta's work tree, kept out by its whitelist
└─ Coding/ …                   modules, a repository each
```

| Mode | For | Checks out | Root files |
|---|---|---|---|
| **Root mode** | A new vault | All of Meta's tree | Meta's: the shared guide, `.claude/`, chosen `.obsidian/` files; the owner's guide is `CLAUDE.local.md` |
| **Folder mode** | An existing vault | Only `/Meta/` | The vault's own, left alone by every pull |

Meta's repository holds what a framework repository would, the shared root files and `Meta/`, but its `.git` stays inside `Meta/` and `core.worktree` points it at the vault root. The repository's `Meta/` folder is therefore checked out at `Root Vault/Meta/`, never at `Meta/Meta/`, and the paths are `Meta/…` in both modes. The root's `.git` stays free for the owner's repository, and git commands inside `Meta/` work as in a plain clone. The modes differ by one sparse-checkout pattern; the git behaviours it rests on are in [[Modular Vault Constraints#Git's constraints]].

| Tested[^worktree] | Result |
|---|---|
| A pull bringing a new template and a change to the shared guide, in folder mode | The template arrived; the vault's own `CLAUDE.md` and `.obsidian/` were left alone |
| A new template and a new personal note, then `git add -A` inside `Meta/` | Only the template was added |
| `git status`, `commit` and `pull` inside `Meta/` | Worked as in a plain clone, with no alias |
| A checkout made before the sparse pattern applied | Overwrote the vault's own `CLAUDE.md` and `.obsidian/app.json` |
| A plain clone of the repository as a new folder | A root-mode vault: the shared files and `Meta/` |

What the setup script would make, in order:
1. Clone Meta into `Meta/` without checking out.
2. Point `core.worktree` at the vault root.
3. Set `sparse.expectFilesOutsideOfPatterns`, so the vault's own root files stay unmarked.
4. In folder mode, set the sparse pattern `/Meta/`, from the vault root.
5. Write a whitelist into `Meta/.git/info/exclude`: `/*`, then Meta's own paths.
6. Check out.

Its gain is one repository for both kinds of vault, with the same paths: root mode gives a new vault the framework's tracked settings without taking the root's `.git`, and folder mode lets an existing vault adopt Meta as the adopted layout does. It loses on three points.

- **Privacy by configuration, in both modes.** Meta's work tree is the vault root, so every personal file sits in it, kept out only by the whitelist in Meta's `info/exclude`. A whitelist is the stronger form, since a new folder stays out until it is named, but it is a file outside git that the setup script writes, and `git add -f` passes it. In the adopted layout nothing personal is ever in Meta's tree.
- **Friction.** The checkout rests on four settings a plain clone doesn't make, and one wrong command overwrites the vault's own guide and settings: a checkout before the pattern applies did in testing, and turning sparse checkout off would. The root's `.gitignore` can't name `Meta/` or anything under it, because Meta's repository reads it too and would stop seeing new files there[^gitignore], so the vault keeps `Meta/` out of its own repository through `.git/info/exclude`.
- **Root mode is the framework layout.** It tracks the shared guide and `.obsidian/` files, so it scores what the framework layout does on updates (C3) and guides (C6).

Folder mode gains nothing over the adopted layout: it is the adopted layout with Meta's work tree widened to the vault root, and that widening costs its five points. The two modes together are not the best of both, because every vault pays for root mode being possible.

### Also considered
Dropped earlier: the plugin in a general plugin collection outside the vault, which split the core across repositories. Two variants of the work-tree layout:
- **Meta's `.git` beside the owner's**, as `.meta.git/` at the vault root. It works, with each repository's ignore rules in its own `info/exclude`, but every Meta command needs an alias such as `git --git-dir=.meta.git --work-tree=.`, the way the team wikis' commands do. Keeping the `.git` in `Meta/` shares the root the same way without one.
- **Meta's folders at the vault root itself**, `Templates/` instead of `Meta/Templates/`. Every path would differ between a root-mode vault and a folder-mode one, and Meta's folders would crowd the root beside the modules.

## A new machine, an update, an existing vault
| | **Meta as a repository** | Meta under a framework repository | Meta's work tree at the root |
|---|---|---|---|
| 1 | Clone MetaVault with its submodules as `Second Vault/` | Clone the framework as `Second Vault/` | Clone Meta into `Second Vault/Meta/` without checking out |
| 2 | Register Meta as the plugin marketplace, in this machine's local settings, and point the history at the owner's remote | Write the local files: the owner's guide, the vault's path, the exclude | Run Meta's setup script: work tree, mode, whitelist, checkout; in folder mode also the root guide and Obsidian settings |
| 3 | Clone the modules it wants | Clone the modules it wants | Clone the modules it wants |
| Obsidian settings | Copied once from MetaVault: they drift | Tracked by the framework: they stay in step | Root mode: tracked, in step · folder mode: copied, they drift |
| Updating Meta | A pull inside `Meta/`, which touches nothing else | A pull at the vault root, merged into the owner's tree | A pull inside `Meta/`: only `Meta/` in folder mode, the shared guide and settings too in root mode |
| An existing vault | `Meta/` is added beside its folders, as a submodule or ignored; the root, and its repository if any, stay | The root becomes the framework's clone; a repository already at the root merges histories or gives way | Folder mode: `Meta/` is added beside its folders; the root stays, but its `.gitignore` can't name `Meta/` |

## The question
Meta's core, the plugins, rules, templates, classes, Bases and tools, could be tracked three ways: as a repository of its own that each vault clones, under a framework repository that is the vault root itself, or as a repository that keeps its `.git` in `Meta/` and checks out from the vault root. What the core holds and why it is one repository: [[Modular Vault]]. The constraints all three respect: [[Modular Vault Constraints]].

The first scoring also counted a move of the owner's outer folders into a repository of their own as part of the framework option. That move is open to every layout and costs the same in each, so the scoring leaves it out and compares only how Meta is tracked.

## One repository either way
All three layouts keep the whole core in one repository, which is gate G1. Why the core's parts belong together: [[Modular Vault#Meta, the core]]. The layouts differ on everything else: how a vault adopts the core, how it updates, and where the line between the core and the owner's files is drawn.

[^layout]: The two-layer wiki layout, applied on 2026-12-03: four templates, the `/ingest` command, thirteen Bases and the Wiki Pages rule changed together, and the command's edit waited uncommitted in the plugin collection's repository.
[^gitignore]: [gitignore documentation](https://git-scm.com/docs/gitignore): patterns from `.gitignore` files take precedence over `$GIT_DIR/info/exclude`. Tested on 2026-12-11: a rule in a root `.gitignore` hid a new file from a second repository sharing the root.
[^worktree]: Tested on 2026-12-11 with git 2.51 in scratch folders: an upstream holding root files and `Meta/`, cloned without checkout into the `Meta/` folder of a vault that had its own `.git`, `CLAUDE.md` and `.obsidian/`, with `core.worktree` set to the vault root and the sparse pattern `/Meta/`.
