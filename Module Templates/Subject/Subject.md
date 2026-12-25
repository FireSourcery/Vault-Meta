---
type: note
created: 2026-12-07
domain:
  - "[[AI.domain]]"
tags:
  - vault-design
created_by: claude
---

# Subject - Hobby, Course

A module template for something learned over time, a hobby or a course: the "course notes, hobby deep-dives" in Karpathy's list of uses[^karpathy-uses]. It is a knowledge wiki that also compiles the owner's own practice.

```
Generic - Hobby, Course/
├── CLAUDE.md               Claude's instructions: ingesting, practice, answers, lint
├── Inbox/                  rough notes from lessons and sessions
├── Thinking/               the owner's ideas; never compiled
└── wiki/                   the wiki: an Open Knowledge Format bundle
    ├── _raw/
    │   ├── Lessons/        what a teacher made; one folder per course, lessons numbered
    │   ├── Readings/       books, articles, manuals, threads, reviews
    │   └── Practice/       the owner's session records, named by date
    ├── sources/  concepts/  entities/  analyses/  figures/
    ├── SCHEMA.md           the folders and the page conventions
    ├── .index.md           generated, for Claude
    ├── Subject Dashboard.md    for the owner
    └── Subject Wiki.base
```
The layout is [[Type First Layout]]'s, with the bundle in a folder of the module.

## How it differs from a knowledge module
| | Knowledge module | Hobby or course module |
|---|---|---|
| `wiki/_raw/` | Sources on a subject | Lessons and readings, plus the owner's practice records |
| Concept pages | What the sources say | What the sources teach, then a practice log |
| Overview | A sourced overview of the domain | A map in learning order, the syllabus or skill path, with how far practice has got |
| Analyses | Comparisons, answers | Also buying decisions, study sheets, what to practise next |
| Lint adds | | Taught but never practised, failed and never retried, a course's lessons not yet ingested |

## Making a module from it
1. Copy this folder without this note to where the module goes, named for the hobby or course: `Woodworking/`.
2. Replace `Subject` with that name everywhere, file names included: `Woodworking Dashboard.md`, `Woodworking Wiki.base`, `[[Woodworking.domain]]`, and `name: Woodworking` in `wiki/.index.md`.
3. Set it up as [[Domain Folders]] says for a new domain folder: its hub, its line in `wikis`, its line on [[Knowledge Dashboard]]. The Dashboard and the Base are already here, and the Base filters by its own folder, so it needs no path.
4. Make the folder a git repository, then add it to the vault as a submodule (`git submodule add <origin> <folder>`) or list it in the vault's `.gitignore`, as the vault's other modules are.

[^karpathy-uses]: [[LLM Wiki idea file (Andrej Karpathy)#The core idea]], the uses he lists.
