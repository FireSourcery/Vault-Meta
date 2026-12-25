---
type: note
created: 2026-12-16
updated: 2026-12-16
aliases: []
cover:
description: "Example of a concept page in three parts: visual layer, prose with summary sentences, and a trailer of connections and sources, on Karpathy's LLM wiki pattern"
tags:
  - example
  - vault-design
status: stable
created_by: claude
---

# LLM Wiki

%% An example of a concept page in the layout of [[Knowledge Objects#Page layout]]: visual layer, prose and trailer, each part after its own `---`. It follows Meta/Templates/Concept.template.md, except `type: note`, which keeps it out of the wiki's Bases, and an empty `cover`: render_covers.js only reaches pages in the wikis, so the `%% cover %%` diagram below isn't rendered. Its sources are notes in Meta/Docs, so its links resolve wherever Meta sits. %%

> [!note] In one sentence
> An LLM reads each source once and compiles it into a persistent, interlinked wiki that it keeps current, instead of rediscovering the sources at every question.

### RAG or an LLM Wiki[^karpathy-core]

|                                | RAG over uploaded files             | LLM wiki                                                   |
| ------------------------------ | ----------------------------------- | ---------------------------------------------------------- |
| Knowledge is put together      | At each question                    | Once, at ingest, then kept current                         |
| What lasts between questions   | Nothing                             | The wiki: its pages, cross-references and flagged contradictions |
| A question over five documents | Finds and pieces the fragments again | Reads pages that already combine them                      |
| Who writes the pages           | No one                              | The LLM; you read                                          |

### Three Layers[^karpathy-arch]

| Layer       | Holds                                                           | Who writes                       |
| ----------- | --------------------------------------------------------------- | -------------------------------- |
| Raw sources | Articles, papers, images, data files: the source of truth       | You add them; the LLM only reads |
| The wiki    | Summaries, entity and concept pages, comparisons, an overview   | The LLM                          |
| The schema  | Structure, conventions and workflows, in `CLAUDE.md` or `AGENTS.md` | You and the LLM, together     |

### Three Operations, One Loop[^karpathy-ops]

%% cover %%
```mermaid
flowchart LR
    RAW["Raw sources"] -->|"Ingest"| WIKI["The wiki"]
    Q(["Your question"]) -->|"Query"| ANS["Answer with citations"]
    WIKI --> ANS
    ANS -->|"Filed back as a page"| WIKI
    WIKI -->|"Lint"| FIX["Contradictions, stale claims,<br/>orphans, gaps"]
    FIX --> WIKI
```

### By Purpose[^purpose-examples]

|                | Personal                           | Knowledge                        | Team or business                     |
| -------------- | ---------------------------------- | -------------------------------- | ------------------------------------ |
| `raw/` holds   | Records: results, bills, contracts | Sources: articles, papers, books | Traffic: meetings, threads, tickets  |
| Who reviews    | You, now and then                  | You, by reading what changed     | A named owner, before changes merge  |

---

## Explanation
**An LLM wiki compiles knowledge once, at ingest, instead of at every question.** Most use of LLMs with documents is retrieval: the model pulls relevant chunks from uploaded files when asked, so it rediscovers the same knowledge for every question and builds nothing up. Karpathy's alternative has the LLM incrementally build and maintain a persistent wiki between you and the raw sources. Each new source is read, its key information integrated into existing pages, and its contradictions with older claims noted, so the knowledge is "compiled once and then *kept current*, not re-derived on every query"[^karpathy-core].

**The human curates and asks; the LLM does the bookkeeping.** You rarely write the wiki yourself. You choose the sources, explore, and ask questions, while the LLM summarizes, cross-references and files. Karpathy works with the agent on one side and Obsidian on the other: "Obsidian is the IDE; the LLM is the programmer; the wiki is the codebase"[^karpathy-core].

**Three layers keep the sources apart from what the LLM writes.** Raw sources are immutable: the LLM reads them and never changes them. The wiki belongs to the LLM entirely. The schema, a file such as `CLAUDE.md`, sets the structure, conventions and workflows, and is "what makes the LLM a disciplined wiki maintainer rather than a generic chatbot". You and the LLM revise it together as you learn what works[^karpathy-arch].

**Good answers become pages, so questions compound like sources do.** Ingesting one source may touch 10–15 pages. A query's answer, such as a comparison or an analysis, can be filed back into the wiki instead of disappearing into chat history. A periodic lint looks for contradictions, stale claims, orphan pages, concepts without pages and missing cross-references[^karpathy-ops].

**An index read first stands in for search at moderate scale.** `index.md` lists every page with a one-line summary, by category, and the LLM reads it before drilling into pages. Karpathy finds this "works surprisingly well at moderate scale (~100 sources, ~hundreds of pages)". A chronological `log.md` records what happened and when[^karpathy-index].

**It works because maintenance costs an LLM almost nothing.** People abandon wikis because "the maintenance burden grows faster than the value", while an LLM doesn't get bored and can touch 15 files in one pass. Karpathy relates the idea to Vannevar Bush's Memex of 1945, a private, curated store with associative trails between documents, whose open problem was who would maintain it[^karpathy-why].

**The mechanism stays the same across purposes; what counts as a source and who reviews change.** A personal wiki compiles records about one life, reviewed by its owner now and then. A knowledge wiki compiles sources on a subject. A team wiki compiles the team's own traffic, with a named owner reviewing changes before they merge. In a modular vault, each purpose is a module with its own schema and repository[^purpose-examples].

---

## Connections

### Related
- [[Modular Vault]]: Meta's form of the pattern, where each module is both a wiki and a repository
- [[Type First Layout]]: how a wiki's folders are laid out by note type, with `_raw/` beside them
- Vannevar Bush's Memex (1945), which Karpathy calls related in spirit

### Contrasts With
- Retrieval over uploaded files, as in NotebookLM or ChatGPT file uploads: it finds fragments at each question and builds nothing up

## Sources
- [[llm-wiki (Clipping)]]: Karpathy's idea file. The core idea, the three layers and operations, the index and log, and why it works
- [[LLM Wikis by Purpose]]: what changes across personal, knowledge and team wikis

[^karpathy-core]: [[llm-wiki (Clipping)#The core idea|Karpathy, "The core idea"]]
[^karpathy-arch]: [[llm-wiki (Clipping)#Architecture|Karpathy, "Architecture"]]
[^karpathy-ops]: [[llm-wiki (Clipping)#Operations|Karpathy, "Operations"]]
[^karpathy-index]: [[llm-wiki (Clipping)#Indexing and logging|Karpathy, "Indexing and logging"]]
[^karpathy-why]: [[llm-wiki (Clipping)#Why this works|Karpathy, "Why this works"]]
[^purpose-examples]: [[LLM Wikis by Purpose#Examples by purpose|LLM Wikis by Purpose, "Examples by purpose"]]
