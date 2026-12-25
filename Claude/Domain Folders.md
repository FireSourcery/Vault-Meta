---
type: agent-context
fileClass: Agent Context.class
created: 2026-11-21
updated: 2026-12-25
domain:
  - "[[AI.domain]]"
description: "Filing into a domain folder, proposing a domain, or a new domain folder appears"
tags: []
created_by: claude
---

# Domain Folders

Part of [[CLAUDE]]. Read it before filing a source or wiki page whose domain has a module, before proposing a new domain or module, and when a new module appears. Follow it as you follow CLAUDE.md. Why modules: [[Modular Vault]].

## Domains and hubs
- A domain is a broad subject or part of my life: Motor, Coding, Health. Domains are a property first, because many notes belong to more than one. A few large domains also get a module of their own.
- Each domain has one hub note, named `<Domain>.domain.md` (`type: domain`, from `Meta/Templates/Domain.template.md`). A hub can sit in any folder, since notes reach it by link; the default hubs are in `Meta/Domains/`. It embeds `Meta/Domains/Domain.tracker.base`, whose views list every note that names it, and, on trial, every note that carries one of its `domain_tags` (CLAUDE.md, Domains). `Meta/Domains/Domains.md` lists every hub, wherever it is, through `Meta/Bases/Domains.base`.

## A domain's module
- A domain's folder is a **module**: a folder with a git repository of its own, which the vault's repository records as a submodule or ignores, so it can be cloned onto another machine, shared with a team, or mapped into a project, at any path ([[Modular Vault]]). A domain has a module when the vault's own guide lists one for it.
- I choose which domains get a module. Never create one yourself; suggest one when a domain's pages start to crowd `Knowledge/`.
- A new module starts from `Meta/Module Templates/`: `Knowledge/` for a knowledge domain, `Subject/` for a subject learned over time (a hobby, a course), `Team/` or `Dev Team/` for a team wiki, `Personal/` for personal records. Whatever its template, it has this shape:
  - `CLAUDE.md` and `SCHEMA.md`: the module's guide, which loads its schema, the module's structure and conventions. The schema sits beside the guide, since its paths start at the module's folder, with frontmatter that says `type: schema`. The guide serves a session from another project that maps this folder, or one started in the folder when it's cloned on its own ([[Vault Outside Sessions]]). A session that also has the vault's guide follows that guide and reads this one as a description of the folder. These are the two file names the vault repeats: `[[CLAUDE]]` still opens the vault's guide.
  - `Inbox/`: quick captures, filed as CLAUDE.md's Inboxes rules say.
  - `Thinking/`: my own ideas and analysis about this domain, with the same `stage` property and the same threads ([[Thinking Threads]]). Mine, apart from your callouts in threads.
  - `wiki/`: the module's wiki, laid out as [[Type First Layout]] describes, with the wiki in a folder of the module. It holds:
    - `_raw/`: sources for this domain only. Never edit, rename or delete them. It is the folder CLAUDE.md, the files in `Meta/Claude/` and the commands call `raw/`.
    - `sources/`, `entities/`, `concepts/`, `analyses/` and `figures/`, and `synthesis/` once it holds a synthesis besides the overview.
    - `<Module> overview.md` (its overview synthesis), `<Module> Dashboard.md` with the module's Bases, and `.index.md`, which holds the wiki's `name` and which `wiki_index.py` writes once the wiki is listed under `wikis` in `Meta/Claude/Wiki Layout/wiki-layout.toml`.
  - **A module made before the wikis became bundles keeps its older shape until I ask to move it:** `raw/` beside `wiki/`, and `<Module> index.md` unless its wiki holds an `.index.md`. The module's Bases find pages by property or relative to the note that shows them ([[Base Filters and Views]]), so they work wherever the module sits. `Meta/Bases/All Wikis.base` and the `All <Category>` Bases pick up a new wiki on their own.
  - Folders only this domain needs, such as `Coding/Snippets/`. Propose new ones instead of creating them.
- A new module also needs, in the vault: a submodule entry (`git submodule add <origin> <folder>`) or a line in the vault's `.gitignore`, whichever the vault's other modules have; a line in the vault guide's list of modules, its wiki under `wikis` in `wiki-layout.toml`, and a line in [[Knowledge Dashboard]]. Its repository and origin are mine to create.

## Where notes go
- A wiki page lives in the module of its first domain, if that domain has one. Otherwise it goes where the vault's guide says, and if nothing says, it waits in the Inbox for me to decide (CLAUDE.md, its opening bullets). A source is filed the same way, in that module's `raw/`, which is `wiki/_raw/` in a module laid out as above. Its source page then follows the raw file, as [[Knowledge Objects]] says, even if the file is re-filed later. Its other domains go in the `domain` property only. Never copy a note into two folders.
- Saves stay in their platform's folder (`Media/X/`, `Media/Instagram/`, `Media/Pinterest/`, `Media/YouTube/`) whatever their domain, with nothing behind them in `raw/`.
- Wherever CLAUDE.md, a file in `Meta/Claude/` or a command names a shared folder (`raw/`, `wiki/sources/`, `wiki/concepts/`…), use the module's matching folder for a note that belongs to that domain.
- A module doesn't take its domain's hub: the hub stays where it is, and dev logs stay in `Projects/`.
- When a new module appears, propose moving that domain's existing notes into it. Moves of more than 10 files wait for my OK.
- File names stay unique across the vault, so a name link resolves wherever a module sits. A module never names its own folder, because a clone can sit at any path under any name (CLAUDE.md, Paths).
