---
type: doc
fileClass: Doc.class
created: 2026-12-14
tags:
  - vault-design
  - decision
created_by: claude
description: "A comparison of where a module keeps the notes that are their own source of truth, records and live work: in the wiki, marked by type (adopted), or in a notes/ folder beside raw/, with the wiki compiled only."
status: stable
updated: 2026-12-14
domain:
  - "[[AI.domain]]"
inputs:
  - "[[Access First Wiki Layout]]"
  - "[[Meta/Docs/Object Notes/Object Notes|Object Notes]]"
  - "[[Reference Material in a Module]]"
  - "[[Element First Wiki Layout]]"
---

# Access First Layout Comparison

> [!abstract] Summary
> Some notes are **their own source of truth**: a meeting page written from rough notes, a decision, an issue, an equipment sheet. Nothing in `raw/` stands behind them, and other pages cite them as sources. This compares where a module keeps them. **A** keeps them in the wiki beside the compiled pages, and a page's `type` says which kind it is. **B** moves them to `notes/`, beside `raw/`, edited by people and Claude, and keeps the wiki compiled only. **A is the adopted layout** ([[Access First Wiki Layout]]). B's gains, one writer per top folder, review by path and a wiki that can be rebuilt, are taken up by [[Element First Wiki Layout]], together with feature folders at the module root. Filing what people write in `raw/`, as published LLM-wiki templates do, is set aside ([[#Set aside]]). The research behind the comparison: [[Notes That Are Their Own Source of Truth.html]].

## Comparison
|                                         | A · in the wiki (adopted)                                                                                 | B · in `<notes>/`                                                                                                                      |
| --------------------------------------- | --------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| Marks a note as its own source of truth | Its `type`                                                                                                | Its folder                                                                                                                             |
| The wiki holds                          | Compiled pages and every authored record                                                                  | Compiled pages only: concepts, entities, sources, analyses                                                                             |
| Who writes each top folder              | `raw/` no one; `wiki/` Claude, and people for live work and records                                       | `raw/` no one; `notes/` people and Claude; `wiki/` Claude                                                                              |
| Rebuild the wiki from its sources       | No: the records sit inside it                                                                             | Yes                                                                                                                                    |
| A wiki claim traces to                  | A source, or a page that is its own source                                                                | A file in `raw/`, or a note in `notes/`                                                                                                |
| A thing kept current, such as a motor   | One page: its specifications and what runs observed                                                       | A sheet in `notes/` for its specifications; what runs observed goes on a wiki entity page, or stays on the sheet as a compiled section |
| What a run or meeting settles           | Written into the wiki pages it bears on                                                                   | Needs a file the wiki compiles from ([[#Results]])                                                                                     |
| Claude's index                          | Covers the records already                                                                                | Needs an index for `notes/`                                                                                                            |
| Bases                                   | Unchanged: they find notes by `type`                                                                      | Unchanged                                                                                                                              |
| Meta's shared rules                     | Fit as they are: the Inbox rule and the Meeting template use `wiki/meetings/`                             | The Inbox rule sends meetings to `notes/Meetings/`, and Meta names a third area beside `raw/` and `wiki/`                              |
| Patterns behind it                      | Object types marked by property (Capacities, Tana, Steph Ango's categories); Kleppmann's "how you use it" | Systems of record vs derived data (Kleppmann); the filesystem standard's static `/usr` vs variable `/var`                              |

## A · In the wiki, marked by type
```
Module/
├─ raw/            received, fixed
└─ wiki/           compiled + authored records + live work
   ├─ concepts/  entities/  sources/  analyses/
   ├─ meetings/    ← the record
   ├─ decisions/   ← the record
   ├─ issues/      ← the record
   ├─ equipment/   ← the record
   └─ projects/    ← the record
```

### A page says whether it is its own source of truth.
A compiled page cites the files it was compiled from; a record cites nothing behind it and is cited as a source. Meta already marks a page's kind twice, in `type` and `fileClass`, so Bases, the index and a check that every claim cites a source can tell records from compiled pages without a folder. The wiki stays the one place where Claude and people read what is known.

### A thing kept current keeps one page.
An equipment sheet is partly authored, its specifications, and partly compiled, the observations added from each run's source page. In the wiki, both halves sit on one page. Data management calls this master data: one maintained record per thing, enriched from transactions.

### A gives up the rebuild and a single writer for the wiki.
- **No rebuild:** the wiki can't be regenerated from `raw/`, since the records are the only copy. That is already so once the wiki holds settled content whose source can leave ([[Access First Wiki Layout#The wiki holds settled content]]).
- **The writer depends on type:** Claude writes compiled pages, and people write issues, projects and equipment sheets. The wiki's rule "written by Claude" becomes a rule per type.
- **A type can be wrong where a folder can't.** A page of a compiled type that cites nothing, or a record that was recompiled, is a mistake only a check finds, so a health check looks for pages of a compiled type that cite no source.

## B · In `notes/`, beside `raw/`
```
Module/
├─ raw/            received, fixed
├─ notes/          every authored note, edited by people and Claude
│  ├─ Equipment/
│  ├─ Meetings/
│  ├─ Decisions/
│  ├─ Issues/
│  └─ Projects/
└─ wiki/           compiled only
   └─ concepts/  entities/  sources/  analyses/
```

### Each top folder has one writer.
No one edits `raw/`, people and Claude edit `notes/`, and Claude writes `wiki/`. The notes are object notes and records at once: each has its type, template and Base, and each is the record of what it describes. That is the split Kleppmann draws between a system of record and derived data, and the filesystem standard draws between read-only `/usr` and `/var`, where everything that changes lives. The wiki can be rebuilt from `raw/` and `notes/`.

### Inside `notes/`, the kinds change differently.
| Kind | Notes | After it's written |
|---|---|---|
| Records | Meetings, decisions | Fixed: a decision is replaced, never rewritten |
| Reference | Equipment sheets | Kept current as the equipment changes |
| Work | Issues, projects | Changed constantly, until completed |

So each subfolder carries its own rules in the module's `SCHEMA.md`, as the wiki's folders do under A. A sheet holds only what is authored, unless it keeps a compiled section for what runs observed, against the area's rule.

### Results
Under B the wiki compiles only from what it can cite, so what is settled, such as a run's conclusion, a calibration's values or the answer to an issue, needs a file the wiki compiles from: a result.
```
Module/
├─ raw/            received, fixed
│  └─ Results/     compiles into the wiki
└─ wiki/           compiled only
```
In `raw/Results/` a result is fixed once filed, like any upload. That is the pure view, where every settled fact needs a record first. Kept in `notes/` instead, a result can be corrected in place, and the wiki recompiles from it.

### `notes/` says who edits, not what it holds.
It drops the stretch `reference/` would have: every definition of "reference" found, in Diátaxis, DAMA and Steph Ango's vault, excludes meetings. But in a vault every file is a note, wiki pages included, so the name marks an editing rule rather than a kind of content.

## Set aside
| Option | Layout | Why it's set aside |
|---|---|---|
| C · Feature folders at the module root | `Equipment/`, `Meetings/`, `Issues/` beside `raw/` and `wiki/`, each with its own rules and object type; the wiki is one more feature, the one that compiles `raw/` | Halfway to features first, so it is explored as part of [[Element First Wiki Layout]]. A team module tried it for meetings alone and moved them into the wiki |
| D · Rough notes in `raw/` | Meeting notes frozen in `raw/Meetings/`, the meeting page compiled from them, decisions extracted into `wiki/` | What published LLM-wiki templates do. Not used: two copies of each meeting, and rough notes kept as evidence; a module's Inbox rule formalizes rough notes into pages instead |

## Open
> [!question] Still to work out
> - **Extracts of originals**, proposed in [[Reference Material in a Module]] as `reference/<Publisher>/`. Derived from `raw/` by page, they would go in `wiki/` under A; that they are also annotated, with errata and our notes, is a question for the features-first exploration.
> - **A module's own record types**, such as a team's `motor-testbench` for equipment, stay in the module, with their templates in `reference/Templates/`, until Meta has a class for them.

## Known patterns
- **Systems of record and derived data** (Martin Kleppmann, *Designing Data-Intensive Applications*, Part III): B's split, by folder. He adds that the split "depends not on the tool, but on how you use it", which is A's case for marking it page by page.
- **Object types marked by property** (Capacities object types, Tana supertags, Steph Ango's categories): a meeting is a type, not a location, as in A.
- **Filesystem Hierarchy Standard**, static and variable files: `raw/` and `notes/` in B.
- **Master data** (DAMA-DMBOK): one maintained record per thing, enriched from transactions, as an equipment sheet is in A.
