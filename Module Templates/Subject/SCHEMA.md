---
type: schema
description: "What each folder of the Subject module holds and how its wiki pages are written."
---

# Subject module · schema

The structure and conventions of this module: what each folder holds and how its pages are written. It holds for any person or tool working here. Claude's instructions are in the module's `CLAUDE.md`, which loads this file.

This file sits in the module's folder, beside `wiki/`, and paths here start at that folder. `wiki/` is the module's wiki: an Open Knowledge Format bundle, with its originals in `_raw/` and one folder per type of page.

## What it is
A hobby or a course, learned over time: the lessons and readings it is learned from, the owner's records of practising it, and a wiki compiled from both. It is one module of an Obsidian vault: a folder with its own git repository, used inside a vault or cloned on its own, at whatever path suits that vault.

## Folders
| Folder | Holds | Who writes |
|---|---|---|
| `Inbox/` | Rough captures: notes taken during a lesson or a session, links to look at later | The owner. Claude files them when asked |
| `Thinking/` | The owner's own ideas and plans: things to try, questions. Never compiled | The owner |
| `wiki/_raw/Lessons/` | What a teacher made: lectures, tutorials, video transcripts, slides, handouts, assignments as set. A course gets a folder of its own, its lessons numbered in order: `wiki/_raw/Lessons/<Course>/03 <Lesson>.md` | Kept as they came. Never edited, renamed or deleted |
| `wiki/_raw/Readings/` | Books and chapters, articles, manuals, forum threads, reviews | As above |
| `wiki/_raw/Practice/` | The owner's records of doing it: session notes, builds, finished assignments, feedback and grades. Named by the session's date, not the day it was filed: `wiki/_raw/Practice/2026-12-07 <What>.md` | The owner, or Claude filing from `Inbox/`. Then never changed |
| `wiki/sources/` | One page per source, in folders that mirror `wiki/_raw/`. A course folder's cover page is its syllabus | Claude |
| `wiki/concepts/` | One page per technique, skill or idea: what the sources teach, then a practice log | Claude |
| `wiki/entities/` | Teachers (`person`), channels (`channel`), schools, clubs and makers (`organization`), gear and materials (`product`), software (`tool`), venues (`place`), contests and shows (`event`) | Claude |
| `wiki/analyses/` | Gear comparisons and buying decisions, study sheets and practice questions, what to practise next | Claude |
| `wiki/figures/` | The drawings and rendered diagrams that pages embed and use as covers | Claude |
| `wiki/Subject overview.md` | The map (synthesis): the syllabus or skill path in learning order, each step linking its concepts, and how far practice has got. Written at the first ingest | Claude |
| `wiki/.index.md` | For Claude: every wiki page with its one-line description, as plain text, generated from the pages. Its frontmatter holds the wiki's `name` | A script |
| `wiki/Subject Wiki.base`, `wiki/Subject Dashboard.md` | For the owner: Obsidian database views of the same pages | Claude |

**More folders can be added under `wiki/`** beside these when it makes sense, such as for a kind of page that none of them holds. Ask the user for permission first. Once added, a folder gets its row in this table and its line in `tree.txt`.

The same folders as a tree, for tools that build them: `tree.txt`, in the module's folder. Git keeps no empty folders, so the template ships none.

## Pages
- Every wiki page carries a `type`, a one-line `description`, and `domain: ["[[Subject.domain]]"]` naming its hub. Nothing in `wiki/_raw/` is a page: a lesson, a reading or a practice record is kept as it came.
- `status` says how far a page can be relied on: `draft`, `stable`, or `deprecated` for one kept only for links and history. A page whose content stops being current on a known date carries that date in `stale_after`.
- Links are Obsidian wikilinks by file name: `[[Page name]]` points to `Page name.md`. File names are unique across the vault, so a link resolves wherever the module sits; a link to a page outside the module resolves only in a vault that holds it.
- Citations are footnotes to source pages: `claim[^author-page]`, defined at the end of the page.
- Pages are laid out in parts split by `---`: a visual layer, the prose, a trailer of connections and sources, and a part that lists every page linking here. Which kinds of page have which parts is [[Knowledge Objects#Page layout]]'s call.
- A concept's `prerequisites` lists the concepts to learn before it. The overview's map follows these links.
- A concept page keeps teaching and practice apart: what the sources teach, then its practice log, a table with the newest row first: date, what was tried, how it went, and a footnote to the practice record's source page.
- Nothing in the module names its own path from the vault root.

The full rules for writing pages, and the templates and classes they use, are in Meta's folder ([[Knowledge Objects]]), not here.
