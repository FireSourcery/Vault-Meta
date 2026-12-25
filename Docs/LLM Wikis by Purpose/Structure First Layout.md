---
type: idea
created: 2026-12-09
updated: 2026-12-25
aliases:
  - Element First Wiki Layout
  - Inverted Raw Layout
tags:
  - idea
  - vault-design
created_by: claude
fileClass: Idea.class
status: idea
domain:
  - "[[AI.domain]]"
effort: unsized
inputs:
  - "[[LLM Wikis by Purpose]]"
  - "[[Folder tree is single axis]]"
---

%% Something to make or do, caught as it forms. Name the note after the idea, write the pitch, and add to Notes as it grows. status uses the project list (idea, planning, active, on-hold, completed, dropped, archived), so ideas and projects share one board in Meta/Bases/Project.base. effort is the time the work would take, each step about ×10: hours, days (~1), weeks (~10), months (~100), years (~1000 days). It starts at unsized: drag the card to its size on the Ideas Board. The Ideas view lists the smallest first. A thought to work out, not a thing to do, belongs in a Thinking thread. No checkboxes here: they would show up in Todo. %%

## Pitch
A layout option for a module's wiki. Each **element** (a legal matter's filings, a health record area, a course unit) gets one folder that holds its sources, its source pages and its drafts. That replaces `raw/<element>/` plus a mirrored `wiki/sources/<element>/`. Access then comes from a **configured path pattern** instead of the top folder. Today's access-first layout stays the default.

**Access by path pattern is the one step.** Once access is held by a pattern such as `**/_raw/` instead of the top folder `raw/`, the tree is free to follow the subject: space first, the way people think of things as places and objects, with qualifiers such as `_raw/` or `_draft/` as subfolders. Everything else in this note follows from that step ([[#Access by path pattern]]).

| | [[Type First Layout\|Access first]]: now, the default | Element first: this feature |
|---|---|---|
| Top folder inside a module says | Who may write: `raw/`, `wiki/` | What it is about: the element |
| One element's files | In two or three trees | In one folder |
| Read-only sources | `raw/` | `*/_raw/`, or another configured pattern |
| Folder trees kept in step | `raw/` and `wiki/sources/` | None |
| Pages that span elements (concepts, entities) | `wiki/<kind>/` | `wiki/<kind>/`, unchanged |
| Access held by | The folder it's in | A path pattern in settings |
| Software analogue | Package by layer | Package by feature |

## The two layouts
A legal matter as one module. Access first, as a module is laid out today:
```
Matter/                                 one module
├─ Drafts/                              the owner's own writing
│  └─ Reply brief.md
├─ raw/                                 read-only
│  ├─ Filings/
│  │  ├─ 2026-03-01 Complaint.pdf
│  │  └─ 2026-04-15 Motion to dismiss.pdf
│  └─ Correspondence/
│     └─ 2026-02-10 Demand letter.pdf
└─ wiki/                                the agent's
   ├─ sources/
   │  ├─ Filings/                       ← repeats raw/Filings/
   │  │  ├─ Complaint.md
   │  │  └─ Motion to dismiss.md
   │  └─ Correspondence/                ← repeats raw/Correspondence/
   │     └─ Demand letter.md
   ├─ entities/                         parties, counsel, the court
   └─ concepts/                         claims, doctrines
```

Element first:
```
Matter/
├─ Filings/
│  ├─ _raw/                             read-only, by path pattern
│  │  ├─ 2026-03-01 Complaint.pdf
│  │  └─ 2026-04-15 Motion to dismiss.pdf
│  ├─ _draft/
│  │  └─ Reply brief.md
│  ├─ Complaint.md
│  └─ Motion to dismiss.md
├─ Correspondence/
│  ├─ _raw/
│  │  └─ 2026-02-10 Demand letter.pdf
│  └─ Demand letter.md
└─ wiki/                                pages that span elements stay by kind
   ├─ entities/
   └─ concepts/
```

Access first writes one element's place in **parallel trees**. A filing sits in `raw/Filings/`, its page in `wiki/sources/Filings/` (source pages mirror `raw/`, as [[Knowledge Objects]] requires), and the reply being drafted in `Drafts/` at the module root. Re-filing in `raw/` means moving the mirror too, which `/tidy` reports and Claude then moves. Element first writes the place once: the filings, their pages and the reply drafted from them open together.

Element first covers only the part that mirrors today: sources and their source pages, plus drafts written from them. Concept, entity and synthesis pages draw on many elements, so they keep their kind folders in `wiki/`. A folder tree has one axis ([[Folder tree is single axis]]): here the element takes the folder, and the stage moves to a subfolder name and a path pattern. Access first against element first, and where a module stands: [[LLM Wikis by Purpose#Module first, access first inside]].

### The same choice in software
```
Type first: by layer, tests mirrored        Feature first: by feature, tests beside
src/                                        src/
├─ main/app/                                ├─ billing/
│  ├─ controllers/                          │  ├─ BillingController.java
│  │  ├─ BillingController.java             │  ├─ BillingControllerTest.java
│  │  └─ AuthController.java                │  ├─ Invoice.java
│  └─ models/                               │  └─ InvoiceTest.java
│     ├─ Invoice.java                       ├─ auth/
│     └─ User.java                          │  ├─ AuthController.java
└─ test/app/                                │  └─ User.java
   ├─ controllers/       ← mirrors main/    └─ shared/           spans features: by kind
   │  └─ BillingControllerTest.java            └─ util/
   └─ models/            ← mirrors main/
      └─ InvoiceTest.java
```

| Software | A wiki module |
|---|---|
| Layer folders: `controllers/`, `models/` | Access folders: `raw/`, `wiki/` |
| Data, which some conventions call the model | `raw/`: the sources |
| Logic | Rules: `CLAUDE.md` and the rule files it loads, which can be a folder |
| Model, or view model | `wiki/`: the pages compiled from the sources |
| `test/` mirrors `main/` | `wiki/sources/` mirrors `raw/` |
| A feature folder, its tests beside its code | An element folder, its pages beside their sources |
| `shared/`, by kind | `wiki/concepts/`, `wiki/entities/`, by kind |

Software projects face the same choice. Type first groups code by its role, so one feature is spread across every layer folder. When tests get a tree of their own, the tree is kept twice, as in Maven's standard layout, where `src/test/java` repeats the package folders of `src/main/java`. Feature first gives each feature one folder, with its tests beside its code, as Go keeps `_test.go` files in the package's own folder. Code that several features use stays by kind in a shared folder, as concept and entity pages do here. A modular vault already splits into modules the way a project splits into feature modules; this feature carries the same choice one level down, into the module.

The layers line up with software's loosely, not with any one convention:
- **`raw/` is the data**, which some conventions call the model layer.
- **The rules are the logic.** `CLAUDE.md` holds instructions and rules, and Claude Code can split them into a folder, `.claude/rules/`, one topic per file[^claude-code-memory]. Anthropic compares writing such instructions to putting together an onboarding guide for a new hire[^anthropic-skills]: the agent stays a generalist, and the rules say how this module works.
- **The wiki is a model or a view model**, depending on where the line is drawn. Read as the model, its entity and concept pages are the structure built from the data. Read as a view model, it is the data shaped for its readers, compiled once and kept current rather than derived again for each question[^karpathy-core].

Access first is layer first, one folder per layer. Anthropic points out that the folder itself tells the agent what a file is for: a `test_utils.py` in a `tests` folder implies a different purpose[^anthropic-context]. Element first is feature first: one element's data and pages share a folder, and the stage subfolder (`_raw/`) carries that signal instead. The logic can follow either convention. Rules for the whole module stay in one place, like shared code. A rule for one element can sit in the element's folder, because Claude Code loads a subfolder's `CLAUDE.md` on demand. Or it can be scoped to the element by path: a rule file with a `paths` field loads only when Claude works with matching files[^claude-code-memory].

## Where it pays
| Use | Elements | One element's folder holds |
|---|---|---|
| Legal cases | Filings, exhibits, correspondence, discovery | The documents, their pages, the drafts written from them |
| Personal records | Health, Money, Home | The records, their pages, the area's ledger |
| Due diligence | One folder per company | Its filings and call notes, their pages, the memo in progress |
| Courses | One folder per unit or lecture | Slides and recordings, their pages, problem sets |
| A team | One folder per customer or product | Calls and tickets, their pages, specs being drafted |

It pays where each element is worked on as a unit and drafts are written from its own sources, as in a case file. A knowledge wiki of articles gains less: each source stands alone and feeds many concept pages, so access first costs only the mirror.

## Access by path pattern
| Qualifier | Access first: a place | Element first: a pattern |
|---|---|---|
| Read-only sources | `raw/` | `**/_raw/` |
| Pages not yet settled | `Drafts/`, or a property | `**/_draft/` |
| Kept from the agent | One private folder the settings deny | `**/_private/`, beside the element it belongs to |

This is the only step that makes the system follow human spatial, object-first thinking: access moves from a place to a qualifier that can sit anywhere. The element takes the folder, and what may be done with a file is read from its subfolder's name. Each qualifier is one more pattern, not another parallel tree: `**/_private/` would let any element keep material from the agent beside the rest of it, where today it must go to a separate folder. The patterns in the table are shorthand: the rule written in `settings.json` may need to be more specific, such as anchored to the vault's root or written once per tool, but the idea is the same.

| Pattern | Read-only sources | Pages |
|---|---|---|
| Stage folders inside each element | `*/_raw/` | The element folder, and `*/_draft/` for pages not yet settled |
| A folder per source inside the wiki | `wiki/sources/<source>/raw/` | `wiki/sources/<source>/<source>.md` |
| Access first, the default | `raw/` | `wiki/` |

The LLM wiki pattern is **access first**: the top folder says who may change a file. The agent reads raw sources and never changes them, it owns the wiki, and people and the agent edit the schema together[^karpathy]. Element first puts both kinds of file in every element folder, so the folder no longer says who may write, and a **path pattern** has to. The pattern is an option each module chooses.

- Today nothing in `.claude/settings.json` denies edits to `raw/`: "never edit `raw/`" holds by the rule text alone. A configured pattern could become the first deny rule for it. Untested: the existing deny rules name fixed folders.
- The leading underscore sorts stage folders first and marks them as stages, not elements. Jekyll's `_drafts/` folder is a precedent.

## How much the tree still matters
| Layer | Shows | Works without |
|---|---|---|
| The file tree | One fixed arrangement, by element | Everything: any file manager, git, another editor, a module cloned and opened on its own |
| Dashboards and Bases | Any slice, by property | Nothing: they need Obsidian and views kept working |

The real question is how much weight browsing the file tree by hand carries, when a dashboard layer can show the same notes in any arrangement. Bases already find notes by property, so the tree no longer has to carry every view. The case for element first is that the tree is the one view that holds when nothing else is there. Keep it element first wherever that can be done, as the backup: a module opened in a file manager or cloned on its own still reads by subject. It is also Obsidian's native way: the file explorer, folder notes and note-relative links all work on folders.

## What has to change
| Part | Keys off `raw/` today | With the option |
|---|---|---|
| Shared rules (`Meta/CLAUDE.md`) | "Never edit `raw/`", "compile only from `raw/`", the Inbox filing rule | Name the configured pattern |
| [[Knowledge Objects]] | Source pages mirror `raw/` | Under element first, a source page sits beside its source |
| Commands: `/ingest`, `/ask`, `/process-inbox`, `/tidy` | Name `raw/` | Read the pattern |
| `tidy_check.py` | Its `[mirror]` check pairs `raw/` with `wiki/sources/` | Skips the mirror check for an element-first module; checks pages sit beside their sources |
| `Meta/Module Templates/` | Each template ships `raw/` and `wiki/` | A template per layout, or a layout switch in each |
| Settings | None | The module's layout and its pattern |

## Open
> [!question] Still to work out
> - **Where the option lives.** A module carries its layout wherever it is cloned, so the setting belongs to the module, such as a line in its `SCHEMA.md` or a file beside it. `wiki-layout.toml` is each vault's own, so it can't carry it. Rules, commands and scripts must all read the same place.
> - **Mixed modules:** element first for the elements, with a plain `raw/` kept for sources that belong to none?
> - **Cover pages:** an element's folder note (`Filings/Filings.md`) could replace the `covers:` cover page that marks an ingested folder today.
> - **Feature folders at a module's root**, such as `Equipment/` and `Meetings/` beside `raw/` and `wiki/`, each with its own rules and generally one object type, the wiki being the feature that compiles `raw/`. Halfway to element first, so it was set aside from [[Access First Layout Comparison]] to be explored here, together with the gains of the layout not chosen there, `notes/` beside `raw/`: one writer per top folder, review by path, and a wiki that can be rebuilt from its sources. The Root Vault's `People/` and `Todo/` already work this way, and Bases find notes by `type`, so a folder per type costs the views nothing.

## Known patterns it resembles
- **Package by feature, not by layer** (vertical slices), argued in Robert C. Martin's "Screaming Architecture" (blog.cleancoder.com, 2011). Here the layers are a source's stages (read-only, draft, compiled), not code roles.
- **GitHub CODEOWNERS** (docs.github.com, "About code owners"): ownership by path pattern, set per repository. It only names reviewers; blocking edits is a separate setting. The pattern here would set both.
- Jekyll keeps unpublished posts in a `_drafts/` folder, a precedent for the name.
- Python's style guide, PEP 8 (peps.python.org/pep-0008, "Naming Conventions"), uses a single leading underscore as a weak "internal use" indicator, the same signal `_private/` would carry.

[^karpathy]: [[llm-wiki (Clipping)#Architecture]].
[^karpathy-core]: [[llm-wiki (Clipping)#The core idea]].
[^claude-code-memory]: Anthropic, [How Claude remembers your project](https://code.claude.com/docs/en/memory), Claude Code docs: "Organize rules with `.claude/rules/`" and "Path-specific rules".
[^anthropic-skills]: Anthropic, [Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills), 2025-10-16.
[^anthropic-context]: Anthropic, [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), section on just-in-time context.
