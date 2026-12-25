---
type: doc
fileClass: Doc.class
created: 2026-12-25
aliases:
  - Type First Bundle Layout
  - OKF Type First Layout
  - Access First Wiki Layout
tags:
  - vault-design
created_by: claude
description: "The adopted layout of a wiki: an Open Knowledge Format bundle whose folders are note types, with _raw/ beside them, at a repository's root or in one folder of it."
status: stable
updated: 2026-12-25
domain:
  - "[[AI.domain]]"
inputs:
  - "[[LLM Wikis by Purpose]]"
  - "[[Structure First Layout]]"
  - "[[Knowledge Objects]]"
  - "[[Meta/Docs/Object Notes/Object Notes|Object Notes]]"
  - "[[llm-wiki (Clipping)]]"
  - "[[knowledge-catalogokfSPEC.md at main (Clipping)]]"
  - "[[OKF Format Examples — Open Knowledge Format Bundles (Clipping))]]"
  - "[[Layout Research Takeaways]]"
---

# Type First Layout

> [!abstract] Summary
> A wiki is an **Open Knowledge Format (OKF) bundle**: one folder, shared whole, whose subfolders each hold one type of page, with `_raw/` beside them for originals and `.index.md` for the agent. The bundle sits at a repository's root or in one folder of it, and is laid out the same in both. `SCHEMA.md`, at the repository's root, says what each folder holds. Every page carries a `type`, and OKF's fields say where its content came from and whether it is still current. This is the adopted layout for a wiki built on Meta; [[Structure First Layout]] is a separate option.

## Quick Reference
```
A · The bundle is the repository             B · The bundle is a folder in it
<repo>/                                      <repo>/
├─ _raw/         originals, never edited     ├─ <wiki>/            the bundle
├─ sources/      what each original says     │  ├─ _raw/
├─ entities/     named things                │  ├─ sources/
├─ concepts/     ideas                       │  ├─ entities/
├─ synthesis/    pages combined              │  ├─ concepts/
├─ analyses/     questions worked through    │  ├─ …
├─ .index.md                                 │  └─ .index.md
├─ SCHEMA.md                                 ├─ <other folders>/   Inbox/, Workbench/, code
└─ CLAUDE.md                                 ├─ SCHEMA.md
                                             └─ CLAUDE.md
```

| Part | Holds | To OKF |
|---|---|---|
| The bundle's root | `.index.md`, which marks it | The bundle: a tree of Markdown documents with frontmatter, shared whole |
| Type folders | **Pages**, Markdown notes with a `type`, one type to a folder ([[#Types]]) | Subdirectories that group documents |
| `_raw/` | **Originals**: files kept as received and never edited | Its `references/` folder, under another name |
| `.index.md` | Every page with its description, for the agent | A typed page. An export copies it to `index.md` |
| `SCHEMA.md` | The repository's folders, and the bundle's types and fields, for any person or tool. At the repository's root | A typed page in A; outside the bundle in B |
| `CLAUDE.md` | The agent's guide, which loads `SCHEMA.md` | A typed page in A; outside the bundle in B |

**The tree is the LLM wiki pattern's three layers:** `_raw/` is the raw sources, the type folders are the wiki, and `SCHEMA.md` with `CLAUDE.md` is the schema[^karpathy].

## Types
### Types in the General Schema
| Folder       | `type`        | One page per                                                       | Details             |
| ------------ | ------------- | ------------------------------------------------------------------ | ------------------- |
| `sources/`   | `source`      | Original: what it says, each fact with its place in the original   | [[Source.class]]    |
| `entities/`  | Its kind      | Named thing there is only one of: who or what it is                | [[Entity.class]]    |
| `concepts/`  | `concept`     | Idea that many things are cases of: what it means and how it works | [[Concept.class]]   |
| `synthesis/` | `synthesis`   | Subject: several pages combined into one picture                   | [[Synthesis.class]] |
| `analyses/`  | `analysis`    | Question: one thing broken down, with the reasoning marked         | [[Analysis.class]]  |

Every wiki has these five. The types a purpose adds, such as meetings and decisions, are in [[Meta/Docs/Object Notes/Object Notes|Object Notes]].

#### Which type a page takes is a rule, kept with the other rules for wiki pages.
Each type's class is its guide, and an entity's subtypes are in [[Entity.class#Subtypes]]. The test that tells an entity from a concept is in [[Knowledge Objects#Entity or concept]], and the one that tells a synthesis from an analysis in [[Knowledge Objects#Synthesis or analysis]]. Claude applies them with every page it files, so they sit where it reads before writing one.

### Types Left Out of the General Schema
| Type                                               | Why it's left out                                                                                                                                                                              |
| -------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `procedures/`: how-to pages, followed step by step | A purpose adds it: a team's runbooks, an agent's memory. Diátaxis sets a how-to apart from an explanation[^diataxis]. It isn't named `skills/`, because a skill is one of Claude's skill files |
| `references/`: factual lookups                     | OKF gives the name another meaning, mirrored outside material, which is `_raw/` here. A lookup table sits on the page of the thing it describes                                                |
| `journal/`or `daily/`: entries by date             | A purpose adds it: a personal wiki, an agent's memory                                                                                                                                          |
| Meetings, decisions, projects, trips               | Types a purpose adds                                                                                                                                                                           |
| The owner's own thinking and writing               | Not wiki pages: they stay outside the wiki and link into it                                                                                                                                    |
| A subject, such as personal or civic               | Not a type: a subject is a `domain`, which is a property                                                                                                                                       |

## Frontmatter
| Field | Holds | Written by |
|---|---|---|
| `type` | The kind of page. Required. Its values are Meta's own: OKF registers none | Whoever writes the page |
| `description` | One line on what the page is | The writer |
| `tags` | The page's tags | The writer |
| `status` | `draft`, `stable` or `deprecated` | The writer |
| `stale_after` | The instant the page's content stops being current | The writer |
| `resource` | The address of the thing the page describes | A script |
| `sources` | What the page was written from, each with an `id` | A script |
| `created`, `created_by`, `updated`, `domain`, `fileClass`, `cover`, `aliases` | Meta's own keys. OKF preserves a key it doesn't know | As Meta's rules say |

```yaml
---
type: concept
description: "One line on what the page is."
tags: [concept]
status: stable
stale_after: 2027-06-01T00:00:00Z
sources:
  - id: smith-13
    resource: "/sources/Textbooks/Example Book/Example Book Ch 1.md"
    title: Smith pp. 13–16
created: 2026-12-25
created_by: claude
domain:
  - "[[Motor.domain]]"
fileClass: Abstract/Concept.class
---
```

### Where the Provenance Fields Come From
| Page | `resource` | `sources` |
|---|---|---|
| A source page | Its `source_url`, when the original has an address | One entry: the file in `_raw/` that its `source` names, with `source_author` as `author` and a full `published` date as `last_modified` |
| An entity page | Its `url` | One entry per footnote |
| Any other page | None | One entry per footnote: the label as `id`, the source page it links as `resource`, its text as `title` |

#### Provenance is derived from what the page already says.
A page keeps its footnotes, its `## Sources` and its `source` link, written once by hand. A script writes `resource` and `sources` from them, as `wiki_index.py` writes the index, and writes them again after a page moves. Nothing is kept in step by hand, and the body stays the one copy that says what each source gives the page ([[Knowledge Objects#Page layout]]).

#### A footnote's label is its `sources` id.
OKF joins a claim to its source through the footnote's label[^okf]. A wiki page's footnotes are already keyed and named for a source and its pages, such as `[^smith-13]`, so each becomes one entry.

### What `status` and `stale_after` Do
| Value | Means | Effect |
|---|---|---|
| `draft` | Not reviewed, perhaps incomplete | Never ingested, and left out of `/ask` |
| `stable` | Ready to use | None |
| `deprecated` | Kept for links and history | Left out of the index and `/ask`. A replaced decision takes it |
| Past `stale_after` | The content has gone out of date | `/tidy` lists the page, and `/ask` says so when it answers from one |

`testing`, a team module's value for a page whose matter is unsettled, stays as that module's own. Projects and issues keep their own lists of `status`.

## Folders
| Rule | Detail |
|---|---|
| A folder at the bundle's root names a type | The plural of the `type` its pages carry (`concepts/`), or of the general type they extend (`entities/`) |
| A subfolder names a narrower type, or one collection | `entities/places/`; `sources/Textbooks/<Book>/` |
| A leading underscore marks a folder that isn't a type | `_raw/`. The underscore also sorts it first |
| `sources/` mirrors `_raw/` | A source page sits at its original's path ([[Source.class#Where One Lives]]) |
| A full folder splits | Past about seven folders, or when a list is too long to scan, into narrower types |

#### `_raw/` sits beside the type folders, inside the bundle.
- **One bundle holds the pages and what they were made from.** A page's `sources` path never leaves the bundle, which is what OKF means by self-contained[^okf].
- **"Never edit an original" keeps one path.** A rule, and a deny pattern in the settings, can name `_raw/`.
- **No level is spent on a choice between two folders.** Opening the bundle shows its types, with the originals set apart by the underscore.

#### The underscore says "not a type", as the dot says "for a tool".
A leading dot marks something for a tool or about the folder itself, such as `.index.md`. The underscore marks a folder of files that aren't the wiki's pages. obsidian-wiki uses it the same way, for `_raw/`, `_staging/` and `_archives/`[^obsidian-wiki].

#### Width is a target, not a reason to invent folders.
A folder with about as many children as its siblings takes fewer clicks to cross, and a folder that fills splits, as a B-tree node does[^btree]. A split still has to mean something as a type.

## Placements
| | A · The bundle is the repository | B · The bundle is a folder in it |
|---|---|---|
| For | A repository that is a wiki, or mostly one: a knowledge module, an agent's memory | A repository that holds more than the wiki: a team's work in progress, code, a vault's own notes |
| `CLAUDE.md` and `SCHEMA.md` | At the bundle's root, so each carries a `type` | Beside the bundle, at the repository's root |
| In the bundle besides the wiki | Every other Markdown file in the repository, a README included | Nothing |
| `Inbox/` | At the root, as intake | Beside the bundle |

#### The bundle is laid out the same wherever it sits.
Both placements are type first, and neither changes a path inside the bundle. A rule, a script or a Base written against the bundle's root works in both.

#### `SCHEMA.md` sits at the repository's root in both placements.
Its paths start at the repository's folder. In B it also describes the folders beside the bundle, such as `Inbox/` and `Workbench/`, so it sits with them and with the `CLAUDE.md` that loads it. In A that root is the bundle's own.

#### A bundle is found by its `.index.md`, not by its folder's name.
`wiki_index.py` takes a folder that holds an `.index.md` as a wiki ([[Knowledge Objects#Descriptions and indexes]]). So the folder in B can be named `wiki/` or anything else, and A needs no `wiki/` in a path at all.

## Live Work and Records
| Kind of note | Examples | Where | After it's written | Written by |
|---|---|---|---|---|
| Work in progress | A run being recorded, a half-filled form | `Workbench/`, beside the bundle | Edited freely. Nothing in the wiki draws on it | The team |
| Hand-over | Finished work, a meeting's notes | `Inbox/` | Filed, and then gone from the Inbox | The team |
| Original | Run folders, transcripts, threads, specs | `_raw/` | Never edited. A run whose answer has settled moves to `_raw/Archive/`, which takes it out of the wiki | Arrives, or filed from `Inbox/` |
| Compiled page | Sources, entities, concepts, synthesis, analyses | Their type folders | Recompiled, and edited for settled content | Claude |
| Record | Meetings, decisions | `meetings/`, `decisions/` | Written once. A decision is replaced, never rewritten | Claude |
| Record kept current | Equipment sheets | `equipment/` | Edited as the thing changes | The team and Claude |
| Live work | Issues, projects | `issues/`, `projects/` | Changes until completed | The team and Claude |

#### A page's `type` says whether it is compiled or is its own source of truth.
A compiled page cites the pages and originals it was written from. A record or a page of live work cites nothing behind it, and other pages cite it as they cite a source page. A module with live work is placement B, since `Workbench/` and `Inbox/` sit beside the bundle.

## Departures From OKF
| OKF | In a bundle | Why | Still conforms |
|---|---|---|---|
| Links are Markdown links | Wikilinks. An export rewrites them as relative Markdown links | A wikilink names a page, so it survives a move and never names the module's folder | Yes: a link is optional |
| `index.md` in a folder | `.index.md` | File names are unique across a vault, and `index.md` would repeat as a visible note in every folder | Yes: `.index.md` is a typed page, and an index is optional |
| `log.md` | None | Git holds the history | Yes: optional |
| `title` | The file name | One copy of the name | Yes: a reader may take it from the file name |
| `generated`, `verified`, attested computations | Not used | Left until a wiki needs them | Yes: each is optional |
| Every `.md` carries a `type` | `_raw/` and `Inbox/` may hold Markdown without one | An original is never edited, and a capture has no type yet | **No**, for those files |

#### Every page carries a `type`, and intake is the one exception.
The conformance rule a bundle can break is the first: a Markdown original that arrived without a `type`. New clippings take one from the Web Clipper's template. `/tidy` lists the files that have none, and an export leaves them out.

#### `SCHEMA.md` and `CLAUDE.md` are typed pages.
`SCHEMA.md` carries `type: schema` in both placements, and a `CLAUDE.md` inside the bundle carries `type: agent-context`. OKF has no file reserved for an agent's guide, and its published examples write an agent's constraints as typed documents[^okf-examples].

## Options Set Aside
| Option | Why it's set aside |
|---|---|
| `raw/` beside a `wiki/` folder | Two folders at the top, and the originals sit outside the bundle whose pages cite them |
| Originals inside `sources/`, beside their pages | "Never edit an original" loses its path, and Markdown originals mix with pages |
| OKF's vocabulary only, with an export | A module already conforms once its pages carry a `type`, so the bundle is native, and only links and the index wait for an export |
| Relative Markdown links in the vault | They work in Obsidian, but a link to a page in another module would name a path |
| Element first | Kept apart, in [[Structure First Layout]] |

## Known Patterns
- **Open Knowledge Format v0.2:** a bundle is a tree of Markdown files with frontmatter, and conforms when every document has a `type`[^okf].
- **OKF's published examples:** eight bundles, each with its type folders at the bundle's root and an `index.md` in every folder. They still use the first version's `timestamp` and body `# Citations`[^okf-examples].
- **obsidian-wiki:** type folders at the vault's root with `_raw/` beside them, which is placement A. It keeps wikilinks and translates to OKF through an export[^obsidian-wiki].
- **The LLM wiki pattern:** raw sources, the wiki, the schema[^karpathy].
- **Kinds of thing:** schema.org's main types are Person, Organization, Place, Event, Product and CreativeWork[^schema], and OntoNotes' named-entity types are close to them. The kinds of entity are schema.org's first five, with `tool` and `channel` added.
- **Instance and class:** Wikidata splits "instance of", for a particular, from "subclass of", for a class[^wikidata], as the test splits an entity from a concept.
- **B-tree:** a balanced tree of wide nodes that split when full, the model for a folder's width[^btree].

## Open
> [!question] Still to decide
> - **Links:** wikilinks with an export, as written here, or relative Markdown links inside a bundle.
> - **`generated` and `verified`:** OKF's fields for who wrote a page and who checked it, left out for now.
> - **`Workbench/` and the archive:** folders, as written here, or `status: draft` and `status: deprecated` in place.
> - **Other folders that aren't types** (`figures/`, `Inbox/`): whether they take the underscore too.
> - **A `work` kind,** for a film, a game or a book that isn't a source. Those are products for now.
> - **Subject hubs:** concept pages for subjects that saves name, such as music and sports. They pass the test as concepts; whether they want a `topic` type of their own is open.

[^karpathy]: [[llm-wiki (Clipping)#Architecture]].
[^okf]: [[knowledge-catalogokfSPEC.md at main (Clipping)|OKF v0.2]]: §2 terminology, §3 bundle structure, §5 provenance and lifecycle, §6.3 `references/`, §11 conformance.
[^okf-examples]: [[OKF Format Examples — Open Knowledge Format Bundles (Clipping))|OKF Format Examples]], okf.md: the eight folder trees, and example 7, an agent's context.
[^obsidian-wiki]: Ar9av, [obsidian-wiki: Architecture](https://github.com/Ar9av/obsidian-wiki/blob/main/docs/architecture.md), "Vault structure" and "Open Knowledge Format".
[^schema]: schema.org, [Thing](https://schema.org/Thing), "More specific types".
[^wikidata]: Wikidata, [instance of (P31)](https://www.wikidata.org/wiki/Property:P31) and [subclass of (P279)](https://www.wikidata.org/wiki/Property:P279).
[^diataxis]: Daniele Procida, [Diátaxis](https://diataxis.fr/): tutorials, how-to guides, reference and explanation.
[^btree]: Wikipedia, [B-tree](https://en.wikipedia.org/wiki/B-tree).
