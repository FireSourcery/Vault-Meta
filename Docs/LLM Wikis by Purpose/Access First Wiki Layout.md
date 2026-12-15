---
type: doc
fileClass: Doc.class
created: 2026-12-11
updated: 2026-12-14
aliases:
  - Team wiki as a live workspace
tags:
  - vault-design
created_by: claude
description: "The adopted layout inside a module: top folders say who may write (Workbench, Inbox, raw, wiki); live work and records stay in the wiki, marked by type; finished runs leave the wiki through raw/Archive/."
status: stable
domain:
  - "[[AI.domain]]"
inputs:
  - "[[LLM Wikis by Purpose]]"
  - "[[Element First Wiki Layout]]"
  - "[[Access First Layout Comparison]]"
  - "[[llm-wiki (Clipping)]]"
  - "[[Meta/Docs/Object Notes/Object Notes|Object Notes]]"
  - "[[Reference Material in a Module]]"
---

# Access First Wiki Layout

> [!abstract] Summary
> Inside a module, the top folders say **who may write a file and how it may change**, and the subject comes second. Every module has `raw/` for uploads kept as received, `wiki/` for what is known, and `Inbox/` for hand-over. A module whose work is live adds `Workbench/` for work in progress, and `raw/Archive/` as the way out of the wiki. The wiki holds compiled pages and the notes that are **their own source of truth**, live work and records alike, and a page's `type` says which kind it is. This is the layout in use; [[Element First Wiki Layout]] is the alternative being explored. It was worked out in a firmware team's module, whose traffic arrives unfinished and keeps changing.

## Quick reference
```
Module/
├─ Workbench/   work in progress       edited freely; processing ignores it     the team
├─ Inbox/       hand-over              finished work, moved here to be filed    the team
├─ raw/         uploads, as received   never edited; only the folder changes    arrives, or filed when finished
│  ├─ Tests/       finished runs, whole, one folder each: YYYY-MM-DD <run>/      in the wiki
│  └─ Archive/     runs moved out of Tests/ unchanged                            out of the wiki
└─ wiki/        what is known          compiled pages, settled content, records  Claude; the team for live work and records
   ├─ concepts/  entities/  sources/  synthesis/  analyses/     compiled
   ├─ meetings/  decisions/                                     records, written once
   ├─ equipment/                                                records kept current
   └─ issues/  projects/                                        live work, until completed
```

| Kind of note | Examples | Folder | After it's written | Written by | Marked by |
|---|---|---|---|---|---|
| Work in progress | A run being recorded, a half-filled test form | `Workbench/` | Edited freely | The team | Its folder: processing ignores it |
| Upload | Run folders, transcripts, threads, specs | `raw/` | Never; a settled run moves to `raw/Archive/` | Arrives, or filed from `Inbox/` | Its folder |
| Compiled page | Concepts, entities, source pages, synthesis, analyses | `wiki/` | Recompiled, and edited for settled content | Claude | `type`; it cites its sources |
| Record | Meetings, decisions | `wiki/meetings/`, `wiki/decisions/` | Written once; a decision is replaced, never rewritten | Claude | `type` |
| Record kept current | Equipment sheets | `wiki/equipment/` | Edited as the thing changes; observations added from runs | The team and Claude | `type`, a module's own, such as `motor-testbench` |
| Live work | Issues, projects | `wiki/issues/`, `wiki/projects/` | Changes until completed | The team and Claude | `type`: `issue` or `project` |

**Inside the wiki, frontmatter decides, not the folder:** a page's `type` says whether it is compiled from other files or is its own source of truth, so records and live work sit beside the compiled pages.

## The areas
| | Workbench | raw | raw/Archive | wiki |
|---|---|---|---|---|
| Edited after it's written | Yes | Never | Never | Compiled pages are recompiled and edited for settled content; records as their type allows |
| One copy of its content | Yes | Yes | Yes | Its records and its own settled content |
| The wiki draws on it | No | Yes | No: moving a run here takes it out | — |
| Written by | The team | Arrives, or filed when finished | Moved from `raw/Tests/` | Claude; the team too for live work and records kept current |

### Each area answers one question about a file.
Is it still being worked on (Workbench)? Did it arrive as a file, or record finished work (raw)? Is a run still in play, or has its answer settled (`Tests/` or `Archive/`)? Or is it what is known, compiled or recorded (wiki)? `raw/` means raw file uploads: a run is filed whole, as uploaded, and after that only the folder it sits in changes.

## Live work and records
### Live work stays out of processing until it is handed over.
A run starts as a folder in `Workbench/`, its data beside its write-up. Processing never reaches into Workbench, and nothing outside it links in, so it can be cleared without breaking a link. When the work is finished, the team moves its folder into `Inbox/`, and `/process-inbox` files it: an upload goes whole to `raw/`, and writing is formalized into wiki pages. Work that spans weeks, such as a bug being fixed, is an issue or project page in the wiki instead: its tasks are its work, and it changes until it is completed.

### Records stay in the wiki, and a page's `type` says it is one.
A record is the note itself, not compiled from `raw/`: a meeting page written from the meeting's notes, a decision, an issue, an equipment sheet. Other pages cite it as they cite a source page. Records sit beside the compiled pages, so one index and one dashboard show what is known, and `type` tells the two apart: compiled pages cite their sources, and records cite nothing behind them. A check looks for pages of a compiled type that cite no source. The other places a record could live, a `notes/` folder beside `raw/` or feature folders at the module root, are compared in [[Access First Layout Comparison]].

### An equipment sheet is a record kept current, and partly compiled.
Its specifications are the record. Its Observations are added from each run's source page, under one line linking that page. One page per thing holds both, as master data keeps one maintained record per entity, enriched from transactions.

## The wiki holds settled content
| | Pure view | The wiki also holds settled content (adopted) |
|---|---|---|
| Every claim traces to | A dated, authored record in `raw/`, or a maintained page outside the wiki | Its source while the source is in the wiki; an archived run is cited by name as plain text |
| Settled content arrives as | A record (a memo, a conclusion), then compiled | An edit to the page |
| Changing a decision or a setup | A new record | A rewrite; git keeps the history |
| Rebuilding a page | Possible from its sources | Not for content whose source has left |
| Cost | One record per settled fact, and every debug run split in two | Lighter provenance on settled content |

### A pure view cost more than it gave.
Under it, every settled fact needed a record first, and a debug run's upload was split: its answer in `raw/`, the rest in an archive beside it, so one run lived in two places. Instead the wiki keeps what a run settled on its concept, entity and decision pages, and the run itself can leave. A page's `status` says how settled it is: `testing` while its matter is unsettled, `stable` once it settles.

## Leaving the wiki through raw/Archive/
1. When a run is finished, the team moves its folder from Workbench into the module's `Inbox/`. `/process-inbox` moves it whole to `raw/Tests/YYYY-MM-DD <run>/`, dated by the day of the run, and ingests it. Its properties go on its source page.
2. Once its answer is settled, a debug run moves, unchanged, to `raw/Archive/`.
3. The move takes it out of the wiki. It is never ingested or linked again, and its source page is removed. What it settled stays on the pages that hold it, citing the run by its folder name as plain text.
4. Calibration runs stay in `raw/Tests/`, since their values are looked up. They may get a folder of their own, such as `raw/Data/`, depending on how often their values change.

### The folder a run sits in is its retention class.
Moving between two subfolders of `raw/` keeps every upload as received, so telling temporary debug runs from lasting calibration runs costs one move, not a split. The alternative, keeping a debug run's answer in `raw/` and moving the rest to an `archive/` beside it, put the answer and its evidence in two places.

## Naming
| Name                     | Used or not                                                                                                                                                                                                                                                           |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `raw/Archive/`           | Used: inside `raw/`, it keeps uploads as received, and moving a run into it is what takes the run out of the wiki                                                                                                                                                     |
| `reference/`             | Used only for templates: maintained sheets are records, in the wiki                                                                                                                                                                                                   |
| `archive/` beside `raw/` | Not used: it held the other half of each debug run                                                                                                                                                                                                                    |
| `notes/`                 | Not used: it says who edits, not what it holds, and the layout it names, every authored note beside `raw/`, is the one not adopted                                                                                                                                    |
| `records/`               | Not used: [[Meta/Docs/Object Notes/Object Notes\|Object Notes]] calls typed notes records, but in records management a record is kept unaltered as evidence, which is `raw/`'s property, and a personal wiki already calls its uploads records (a bill, a lab result) |
| `resources/`             | Not used: PARA's Resources is a broad bucket, and causes friction in many note systems                                                                                                                                                                                |
| `data/`                  | Not used: it reads as measurement logs, which go in `raw/Tests/`                                                                                                                                                                                                      |
| `docs/`                  | Not used: it collides with the convention that `docs/` is for people, not agents                                                                                                                                                                                      |

## Element first
[[Element First Wiki Layout]] could express the same areas per element: `_draft/` for work in progress, `_raw/` for uploads, the page beside them, and an `_archive/` stage. A Workbench run folder is already element first: one folder holds a run's data and its write-up. Element first is also where the gains of the layout not adopted are taken up: one writer per top folder, review by path, and a wiki that can be rebuilt from its sources.

## Why: a live workspace rubs against the pattern
| The pattern assumes | A live team workspace also has |
|---|---|
| Sources arrive finished and never change (`raw/`) | Material still being written: test forms half filled, a note ending "update" |
| Pages converge on settled knowledge | Matters under investigation, such as a fault nobody has explained yet |
| One kind of input: sources about a subject | Work state: runs in progress, open issues, decisions pending |
| Sources accumulate and are kept | Temporary material, such as debug runs, retired once its answer is settled |

### The pattern fits research and knowledge best.
Karpathy's list of uses names the team case: "an internal wiki maintained by LLMs, fed by Slack threads, meeting transcripts, project documents, customer calls"[^karpathy-uses]. There, sources are finished and pages settle. A team's own traffic arrives unfinished and keeps changing, so the first team module rubbed against the pattern in its first week. The areas above are the answer, refined as the team uses them.

## Known patterns
- **Event Sourcing and CQRS** (Martin Fowler): an append-only log is the record, and read models are projections rebuilt from it[^fowler-es][^fowler-cqrs]. The pure view followed it, with `raw/` as the log and the wiki as the read model; it was not adopted, since the wiki holds content of its own.
- **Spike** (Extreme Programming), for the filing rule that split a debug run, not adopted[^spike].
- **File plan with a retention schedule** (records management, ISO 15489): each records series carries its retention rule. `raw/Tests/` and `raw/Archive/` are a light one: the folder a run sits in carries its retention.
- **Digital garden growth stages**, for the `status` marker: each note labelled by how settled it is[^garden].

## Open
> [!question] Still to work out
> - **Meta's rules name only `raw/` and `wiki/`:** compile only from `raw/`, which `raw/Archive/` excepts, and `raw/` never changed, which the move into it excepts. `Workbench/` and `raw/Archive/` are named only in a team module's schema; making them part of the shared layout is a Meta change.
> - **Clearing `raw/Archive/`:** whether it is ever emptied, and who decides.
> - **Issue notes:** a team module is trying an Issue type for new issues, beside the Project notes it used before.
> - **Where calibration runs go:** `raw/Tests/` for now, perhaps `raw/Data/`, depending on how often their values change.
> - **Domain placement** for a team wiki's pages.

[^karpathy-uses]: [[llm-wiki (Clipping)#The core idea]].
[^spike]: Agile Alliance glossary, "Spike" — https://www.agilealliance.org/glossary/spike/
[^fowler-es]: Martin Fowler, "Event Sourcing", martinfowler.com, 2005.
[^fowler-cqrs]: Martin Fowler, "CQRS", martinfowler.com, 2011.
[^garden]: Maggie Appleton, "A Brief History & Ethos of the Digital Garden" — https://maggieappleton.com/garden-history
