---
type: note
created: 2026-12-02
updated: 2026-12-03
question: Where does a new note go in this vault?
inputs:
  - "[[CLAUDE]]"
  - "[[Domain Folders]]"
  - "[[Thinking Threads]]"
cover:
description: "Example of a two-layer analysis page: three questions file a new note, then the reasoning behind them from the vault's rules and decisions"
tags:
  - example
  - vault-design
status: stable
created_by: claude
---

# Where does a new note go?

%% An example of an analysis page in the two-layer layout ([[Knowledge Objects#Page layout]]), referred to by [[Visual Layers]]. It follows Meta/Templates/Analysis.template.md, except `type: note`, which keeps it out of the wiki's Bases. %%

> [!abstract] Answer
> Ask **three questions**: where it came from, what shape it is, and whether a domain folder claims it.

### Pick the folder

```mermaid
flowchart TD
    NEW(["New note"]) --> Q1{"Where did<br/>it come from?"}
    Q1 -->|"Outside source"| Q2{"Worth keeping<br/>a year or more?"}
    Q2 -->|"Yes"| RAW["raw/<br/>then wiki/sources/"]
    Q2 -->|"Light capture"| CLIP["Clippings/"]
    Q2 -->|"Only one project needs it"| PREF["Stays in that project"]
    Q1 -->|"My own head"| Q3{"What shape?"}
    Q3 -->|"Quick, unsorted"| JOT["Inbox/Jots.md"]
    Q3 -->|"Today"| DAY["Daily/ · ## Thinking"]
    Q3 -->|"Idea, no goal yet"| TH["Thinking/"]
    Q3 -->|"One atomic idea"| ZET["Zetteln/"]
    Q3 -->|"Idea written up"| ORIG["Content/Originals/"]
    Q1 -->|"Something to do"| Q4{"Does it end?"}
    Q4 -->|"Goal and end"| PROJ["Projects/ coversheet<br/>(big: domain folder)"]
    Q4 -->|"Never ends"| AREA["Areas/"]
    Q4 -->|"One-line items"| TODO["Todo/"]
```

### Then check for a domain folder

```mermaid
flowchart LR
    N["Note with<br/>domain: Motor.domain, ..."] --> F{"First domain<br/>has a folder?"}
    F -->|"Yes"| DF["Motor/raw/ · Motor/wiki/ · Motor/Thinking/"]
    F -->|"No"| ROOT["Root raw/ · wiki/ · Thinking/"]
```

- Applies to: wiki pages · sources in `raw/` · projects
- One note, one folder: the **first** domain wins

### Who may write where

| Folder                             | Me  | Claude                       |
| ---------------------------------- | :-: | ---------------------------- |
| `Daily/`                           | ✍️  | 👁 read only                 |
| `Thinking/`                        | ✍️  | 🧵 in threads only           |
| `Zetteln/`                         | ✍️  | 💬 dated `[!claude]` callout |
| `Projects/` · `Areas/` · `People/` | ✍️  | ➕ append to `## Log`        |
| `raw/`                             | ✍️  | 🚫 never edit                |
| `wiki/`                            | —   | ✍️ writes all of it          |
| `Private/` · `Encrypted/`          | ✍️  | ⛔ never opens               |

### Before saving

- ☐ Searched for an existing note, **aliases included**
- ☐ Frontmatter: `type` · `created` · `tags` · `created_by`
- ☐ `domain`, if it's a project, wiki page, clipping, resource, snippet or dev log
  - but **not** in `raw/`, `Thinking/` or `Daily/`
- ☐ Plain-title file name, unique across the vault

> [!warning] Stop and ask first
> | Action                            | Threshold           |
> | --------------------------------- | ------------------- |
> | Delete anything / rename a folder | always              |
> | Move files                        | > 10                |
> | Touch notes                       | > ~20 → show a plan |

---

## Inputs
- [[CLAUDE]]: the folder map, The wiki and Domains
- [[Domain Folders]] and [[Thinking Threads]]
- Decision records, kept in the author's vault: “PARA folders plus a compiled wiki”; “The Thinking system”; “Atomic notes are zettels in Zetteln”; “Projects folder is a trial home for small projects”; “Domain folders, not nested vaults”; “Source pages mirror raw”; “Private notes stay unread”.

## What the inputs say
- **Who wrote what always shows.** My own work lives in PARA-style folders, and Claude compiles a wiki from the sources in `raw/`.[^para] The wiki is compiled only from `raw/` and from notes I name for ingest, and my `Daily/` and `Thinking/` notes are never folded into its sourced sections.[^claude-md]
- **A year.** Only material worth keeping for a year or more goes in `raw/`; temporary references stay in the project that needs them.[^claude-md]
- **One pipeline, not five homes.** Jots, the `## Thinking` section of a daily note, `Thinking/` and `Content/Originals/` are stages of one flow: quick captures become one thread per idea in `Thinking/`, move along one board by stage, and are written up in `Content/Originals/` at Develop.[^thinking] Zettels sit beside that flow: one idea per note, titled with the idea, to be connected and composed later. The name doesn't mean the vault runs the Zettelkasten method.[^zettel]
- **Projects.** Big efforts live in their domain folder, and `Projects/` holds one overview note per small or medium project.[^projects] Either way, every project has exactly one coversheet.[^claude-md]
- **Domain folders.** A large domain gets a folder at the vault root with its own `raw/`, `Thinking/` and `wiki/`, rather than a nested vault.[^domains] A note never lives in two folders, so its first domain decides where it goes.[^claude-md] Source pages follow their raw file: `wiki/sources/` mirrors the folders of `raw/`.[^mirror]
- **Who may write where.** My words are never rewritten: in my folders Claude only appends to logs, adds dated callouts or writes in threads. The private folders are kept from Claude, and so from Anthropic, by every route.[^private]

## What follows
- The first question is where a note came from, because the vault's main split is between what I write and what Claude compiles. High confidence.
- The year bar keeps the wiki built on sources that last, not on whatever one project needed for a week. High confidence.
- The permission table follows the same split as the folders. High confidence.

## Speculation
- None.

## Open questions
> [!question]
> - `Projects/` as the home for small projects is on trial, so the "Goal and end" branch may change.[^projects]

## Ready to promote
- Nothing: the inputs are the vault's rules and decisions, not sources.

[^para]: Decision record “PARA folders plus a compiled wiki”, in the author's vault
[^claude-md]: [[CLAUDE]]: the folder map, The wiki, Domains
[^thinking]: Decision record “The Thinking system”, in the author's vault
[^zettel]: Decision record “Atomic notes are zettels in Zetteln”, in the author's vault
[^projects]: Decision record “Projects folder is a trial home for small projects”, in the author's vault
[^domains]: Decision record “Domain folders, not nested vaults”, in the author's vault
[^mirror]: Decision record “Source pages mirror raw”, in the author's vault
[^private]: Decision record “Private notes stay unread”, in the author's vault
