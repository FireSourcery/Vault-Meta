---
type: doc
fileClass: Doc.class
created: 2026-12-09
updated: 2026-12-09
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
> **Meta is a repository of its own** (adopted, 30 of 34), not a folder **under a framework repository** that is the vault root (rejected, 21). The framework layout sets up a machine in one clone and keeps the shared settings in step, but an existing vault has to become the framework's clone, every update merges into the owner's tree, and personal files stay out of the framework's origin only by configuration. Where the outer folders keep their history is a separate choice, open to both. How the adopted layout works: [[Modular Vault]].

## Scores
2 meets it · 1 partly · 0 doesn't

| | Weight | **Meta as a repository** | Meta under a framework repository |
|---|---|:-:|:-:|
| G1 One version | gate | **✓** | ✓ |
| G2 Personal stays | gate | **✓**, by structure | ✓, by configuration: a whitelist, each machine's exclude, or a private fork |
| C1 Setup | 2 | **2**, with the setup script | 2, with the local files |
| C2 Existing vault | 3 | **2** | 1: the root must become the framework's clone |
| C3 Updating | 3 | **2** | 1: merges into the owner's tree; tracked `.obsidian/` files conflict |
| C4 Privacy by structure | 3 | **2** | 1: personal files sit in the framework's tree |
| C5 Obsidian settings | 1 | **1** | 2 |
| C6 Guides load | 2 | **2** | 1: the owner's guide from `CLAUDE.local.md`, untested in Claudian |
| C7 Friction | 2 | **1** | 1 |
| C8 Fewer moving parts | 1 | **1**, one more repository at the root if tracked | 2 |

```
Meta as a repository                 ██████████████████████████████  30
Meta under a framework repository    █████████████████████           21
                                                                   of 34
```

> [!question] Scores that could move
> - **C2** is 0 for a vault whose root is already a repository, and 2 for a new vault.
> - **C3** rises toward 2 if the framework tracks fewer `.obsidian/` files.
> - **C6** is 2 for both if `CLAUDE.local.md` loads in Claudian.
>
> At its best on all three, the framework layout reaches 29 of 34, still one short.

**Criteria**, with their weights:

| | Criterion | Weight | Why it matters |
|---|---|---|---|
| G1 | Rules, templates and tools change together | gate | One layout change touched 4 templates, the `/ingest` command, 13 Bases and a rule file at once[^layout]. Both layouts keep the core in one repository |
| G2 | Personal notes never reach the framework's origin | gate | Not scored: an option that fails it is out |
| C1 | Fast setup on a new machine | 2 | A second machine should be a few commands, not a checklist |
| C2 | Adopting into an existing vault | 3 | Meta is published for vaults that already exist, many with a repository of their own |
| C3 | Updating the framework | 3 | Meta changes often, and an update should touch nothing of the owner's |
| C4 | Privacy by structure | 3 | A boundary drawn by the layout can't be undone by one missing ignore rule |
| C5 | Obsidian settings travel with the core | 1 | Template and class folders, plugin list |
| C6 | The right guides load in every kind of session | 2 | Claudian at the root, the CLI, an added folder, a module alone elsewhere |
| C7 | Friction afterwards | 2 | Unusual git setups, extra commands, Obsidian side effects |
| C8 | Fewer moving parts | 1 | Each repository is one more thing to commit and keep in sync |

## The two layouts
![[Layout Comparison.canvas]]

Where the outer folders keep their history, in the root's repository, a repository of their own or none, is open to both layouts, so it isn't scored.

### Meta as a repository (adopted)
- `Root Vault/`, the vault's own repository or none: its guide, which imports Meta's shared rules, `.obsidian/`, a `.gitignore` that ignores Meta and the modules, and the outer folders
  - `Meta/`, a repository of its own: the plugins, rules, templates, classes, Bases, default domain hubs and tools
  - `Coding/`, `Knowledge/` …, a repository each
- `Second Vault/`, not in git: its root guide and `.obsidian/`, written by Meta's setup script
  - `Meta/` and `Coding/`, clones of the same repositories

Three things follow from Meta being a repository of its own:
- **Adoption.** An existing vault adds `Meta/` beside its folders and runs the setup script. Its root, and its repository if it has one, stay as they are; the root's `.gitignore` gains `Meta/` and each module.
- **Updates.** A pull inside `Meta/` changes Meta's files and nothing else, so an update never meets the owner's edits.
- **Privacy by structure.** Meta's tree holds only Meta, so nothing personal can reach its origin, whatever the owner's ignore rules say.

What it lacks is a root of its own on a new machine, which Meta's setup script writes. Setting up a machine is then one clone and one script, about as many steps as the framework's clone and its local files. The price is that copied Obsidian settings drift instead of staying in step.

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

### Also considered
Dropped earlier: the plugin in a general plugin collection outside the vault, which split the core across repositories, and two repositories sharing the vault root, which neither can give a root `.gitignore`.

## A new machine, an update, an existing vault
| | **Meta as a repository** | Meta under a framework repository |
|---|---|---|
| 1 | Clone Meta into `Second Vault/Meta/` | Clone the framework as `Second Vault/` |
| 2 | Run Meta's setup script: root guide, Obsidian settings, plugin marketplace | Write the local files: the owner's guide, the vault's path, the exclude |
| 3 | Clone the modules it wants | Clone the modules it wants |
| Obsidian settings | Copied once from Meta: they drift | Tracked by the framework: they stay in step |
| Updating Meta | A pull inside `Meta/`, which touches nothing else | A pull at the vault root, merged into the owner's tree |
| An existing vault | `Meta/` is added beside its folders; the root, and its repository if any, stay | The root becomes the framework's clone; a repository already at the root merges histories or gives way |

## The question
Meta's core, the plugins, rules, templates, classes, Bases and tools, could be tracked two ways: as a repository of its own that each vault clones, or under a framework repository that is the vault root itself. What the core holds and why it is one repository: [[Modular Vault]]. The constraints both layouts respect: [[Modular Vault Constraints]].

The first scoring also counted a move of the owner's outer folders into a repository of their own as part of the framework option. That move is open to either layout and costs the same in both, so the scoring leaves it out and compares only how Meta is tracked.

## One repository either way
Both layouts keep the whole core in one repository, which is gate G1. Why the core's parts belong together: [[Modular Vault#Meta, the core]]. The layouts differ on everything else: how a vault adopts the core, how it updates, and where the line between the core and the owner's files is drawn.

[^layout]: The two-layer wiki layout, applied on 2026-12-03: four templates, the `/ingest` command, thirteen Bases and the Wiki Pages rule changed together, and the command's edit waited uncommitted in the plugin collection's repository.
[^gitignore]: [gitignore documentation](https://git-scm.com/docs/gitignore): patterns from `.gitignore` files take precedence over `$GIT_DIR/info/exclude`.
