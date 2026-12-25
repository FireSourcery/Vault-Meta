# Subject module

Claude's instructions for this module, a hobby or course learned over time. Its structure and conventions are in `wiki/SCHEMA.md`, loaded here:

@wiki/SCHEMA.md

If the schema isn't in your context, read `wiki/SCHEMA.md` before anything else. A session that added this folder from another project doesn't load its imports.

Paths in this file and in the schema are relative to this module's folder, wherever it sits; a path starting `Meta/` is in Meta's folder. The originals are in `wiki/_raw/`, which is the folder the vault's rules call "raw".

## Which guide to follow
| Your session                                                                                                     | Follow                                                                                                                                                                       |
| ---------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| The vault's own guide, headed "Vault guide for Claude", is also in your context                                  | That guide, with this file for what is particular to this module                                                                                                             |
| Started in another project with this folder added                                                                | This file, even with Meta's rules in your context. Add sources to `wiki/_raw/` and read the wiki; ingesting waits for a session in the vault, which holds the rules for wiki pages |
| Started in this folder, with Meta's shared rules in your context but not the Root Vault's guide (a module vault) | This file and Meta's rules, as a vault's own guide: compile the wiki as Meta's rules say                                                                                     |
| Started in this folder, without Meta's rules                                                                     | This file. Add sources to `wiki/_raw/` and read the wiki; ingesting waits for a session in the vault, which holds the rules for wiki pages                                         |

## Ingesting a lesson or reading
1. Its source page, from `Meta/Templates/Source Summary.template.md`, sits in the mirror of its `wiki/_raw/` folder: what it teaches, step by step, citing the source's own places (timestamps, pages).
2. A course folder in `wiki/_raw/Lessons/` has one cover page, which is the syllabus: its lessons in order, each linking its source page once ingested, and what the course expects by the end.
3. Each technique, skill or idea it teaches gets its concept page, created or updated, with `prerequisites` naming what to learn first.
4. Teachers, channels, gear and materials get entity pages as the vault's rules for entities say.
5. `wiki/Subject overview.md` is updated: where the new concepts sit on the map.
6. Where two sources disagree, such as a teacher and a manual, a `> [!question]` callout goes on both pages.

## Filing a practice record
1. Rough notes from a session wait in `Inbox/`. When asked, Claude polishes them as they leave (order and wording, nothing added) and files them in `wiki/_raw/Practice/`, named by the session's date. From then on they are a record and never change.
2. The record's source page holds what was tried, what went well and what didn't, any feedback or grade, and the questions it raised.
3. Each technique practised gets a row in its concept page's practice log.
4. Gear and materials used get a row on their entity pages: what they were used for, and any trouble.
5. The overview marks how far practice has got.

## Answers worth keeping
They go in `wiki/analyses/`, as the vault's rules for analyses say. Kinds this module expects:
- Comparisons and buying decisions: gear, materials, courses.
- Study sheets and practice questions for a course, built from its concept pages.
- What to practise next: steps on the map whose `prerequisites` are already practised, and techniques whose practice keeps failing.

## Rules
- Lessons and readings say how it's done; practice records say how it went. A claim about the owner's results cites a practice record, never a lesson.
- The owner's practice is compiled only from `wiki/_raw/Practice/`. `Thinking/`, the journal and project coversheets never are. A build or assignment with a goal and an end has a project coversheet in the vault, which links its practice records.
- Read `wiki/.index.md` first: every page with its one-line description, as plain text. [[Subject Dashboard]] shows the same pages through a Base, which only Obsidian can display.
- Lint looks for techniques a lesson names that have no page, concepts taught but never practised, practice that failed with no later try, a course's lessons not yet ingested, gear named in practice records without a page, and sources that disagree.
