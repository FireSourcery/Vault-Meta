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
updated: 2026-12-26
domain:
  - "[[AI.domain]]"
inputs:
  - "[[LLM Wikis by Purpose]]"
  - "[[Structure First Layout]]"
  - "[[Knowledge Objects]]"
  - "[[Meta/Docs/Object Notes/Object Notes|Object Notes]]"
  - "[[llm-wiki (Clipping)]]"
  - "[[open-knowledge-formatSPEC.md at main]]"
  - "[[OKF Format Examples — Open Knowledge Format Bundles (Clipping))]]"
  - "[[Layout Research Takeaways]]"
---

# Type First Layout

> [!abstract] Summary
> A wiki is an **Open Knowledge Format (OKF) bundle**: one folder, shared whole, whose subfolders each hold one type of page, with `_raw/` beside them for originals and `.index.md` for the agent. The bundle sits at a repository's root or in one folder of it, and is laid out the same in both. `SCHEMA.md`, at the repository's root, says what each folder holds. Every page carries a `type`, and OKF's `status` and `stale_after` say whether it is still current. A page keeps its own form: what it was written from stays in its body. This is the adopted layout for a wiki built on Meta; [[Structure First Layout]] is a separate option.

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
| `.index.md` | Every page with its description, for the agent | Outside the bundle, as every dot-path is. An export writes `index.md` from it |
| `SCHEMA.md` | The repository's folders, and the bundle's types and fields, for any person or tool. At the repository's root | A typed page in A; outside the bundle in B |
| `CLAUDE.md` | The agent's guide, which loads `SCHEMA.md` | In A, a file that isn't a concept, as `AGENTS.md` is; outside the bundle in B |

**The tree is the LLM wiki pattern's three layers:** `_raw/` is the raw sources, the type folders are the wiki, and `SCHEMA.md` with `CLAUDE.md` is the schema[^karpathy].

## Types
### Types in the General Schema
| Folder       | `type`        | One page per                                                       | Details             |
| ------------ | ------------- | ------------------------------------------------------------------ | ------------------- |
| `sources/`   | `source`      | Original: what it says, each fact with its place in the original   | [[Source.class]]    |
| `guides/`    | `guide`       | Resource: what it is, how it is laid out and how to use it         | [[Resource Guide.class]] |
| `entities/`  | Its kind      | Named thing there is only one of: who or what it is                | [[Entity.class]]    |
| `concepts/`  | `concept`     | Idea that many things are cases of: what it means and how it works | [[Concept.class]]   |
| `synthesis/` | `synthesis`   | Subject: several pages combined into one picture                   | [[Synthesis.class]] |
| `analyses/`  | `analysis`    | Question: one thing broken down, with the reasoning marked         | [[Analysis.class]]  |

Every wiki has `sources/`, `entities/`, `concepts/`, `synthesis/` and `analyses/`, and adds `guides/` when it first holds a guide. The types a purpose adds, such as meetings and decisions, are in [[Meta/Docs/Object Notes/Object Notes|Object Notes]].

#### Which type a page takes is a rule, kept with the other rules for wiki pages.
Each type's class is its guide, and an entity's subtypes are in [[Entity.class#Subtypes]]. The test that tells an entity from a concept is in [[Knowledge Objects#Entity or concept]], the one that tells a synthesis from an analysis in [[Knowledge Objects#Synthesis or analysis]], and the one that tells a source page from a resource guide in [[Knowledge Objects#Source or guide]]. Claude applies them with every page it files, so they sit where it reads before writing one.

#### A resource guide is the page OKF calls a concept.
OKF's concept documents one underlying asset, named in its `resource` field: a table, a metric, an API. It reads as a reference manual, the kind of writing Diátaxis sets apart from explanation[^diataxis]. A resource guide is that page. The other types are knowledge summaries: a source page sums up one original, and entity, concept, synthesis and analysis pages are compiled from source pages.

### Types Left Out of the General Schema
| Type                                               | Why it's left out                                                                                                                                                                              |
| -------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `procedures/`: how-to pages, followed step by step | A purpose adds it: a team's runbooks, an agent's memory. Diátaxis sets a how-to apart from an explanation[^diataxis]. It isn't named `skills/`, because a skill is one of Claude's skill files |
| `references/`, as the name for reference pages     | OKF uses the name for copies of outside material and code, which is `_raw/` here. Reference pages are `guides/`                                                                                |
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
| `resource` | On a resource guide: the thing the page describes | The writer |
| `created`, `created_by`, `updated`, `domain`, `fileClass`, `cover`, `aliases` | Meta's own keys. OKF preserves a key it doesn't know | As Meta's rules say |

```yaml
---
type: concept
description: "One line on what the page is."
tags: [concept]
status: stable
stale_after: 2027-06-01T00:00:00Z
created: 2026-12-25
created_by: claude
domain:
  - "[[Motor.domain]]"
fileClass: Abstract/Concept.class
---
```

### Where a Page Says What It Was Written From
| Page | Where |
|---|---|
| A source page | Its `source` property links the original in `_raw/`, with `source_url`, `source_author` and `published` beside it |
| A resource guide | Its `resource` property names the thing it describes |
| Any other page | A footnote on each claim, and `## Sources` in its trailer ([[Knowledge Objects#Page layout]]) |

#### A page keeps its own form, and OKF's `sources` isn't written.
OKF lists what a page was written from in a `sources` property, each entry with an `id` that a footnote's label matches[^okf]. A wiki page already says the same in its body, where a link can also say what the source gives the page. A copy in the frontmatter would be a second one to keep in step: on the page it was tried on, 10 footnotes became 13 entries. An export can write the list from the footnotes.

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
- **One bundle holds the pages and what they were made from.** A source page's `source` link never leaves the bundle, and an OKF consumer reads only the files under a bundle's root[^okf].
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
| `CLAUDE.md` and `SCHEMA.md` | At the bundle's root. The schema carries a `type`, and the guide needs none | Beside the bundle, at the repository's root |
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
| `index.md` in a folder | `.index.md` | File names are unique across a vault, and `index.md` would repeat as a visible note in every folder | Yes: a dot-path is outside the bundle, and an index is optional |
| `log.md` | None | Git holds the history | Yes: optional |
| `title` | The file name | One copy of the name | Yes: a reader may take it from the file name |
| `generated`, `verified`, attested computations | Not used | Left until a wiki needs them | Yes: each is optional |
| `sources` in the frontmatter, joined to footnotes by `id` | Not written. A source page keeps its `source` link, and other pages their footnotes and `## Sources` | One copy of the provenance, in the place that can say what each source gives the page | Yes: optional |
| Every document is a concept: a page about a resource | Only a resource guide is. The other types are summaries | A summary and a manual are written, and kept current, differently | Yes: `type` is free-form |
| The body is CommonMark, with GFM tables and footnotes | Obsidian Flavored Markdown: callouts, embeds and `%%` comments as well | The wiki's pages run on them. An export rewrites them | Yes: conformance looks only at frontmatter and the reserved files |
| A producer's own keys start with `x-` | Meta's keys are plain: `created`, `domain`, `cover`, `fileClass` | Obsidian, the Bases and Fileclass read them by name | Yes: unknown keys are allowed. A later version of OKF could define one of them |
| A concept carries a `type` | `_raw/` and `Inbox/` may hold Markdown without one | An original is never edited, and a capture has no type yet | Yes: a file without a `type` isn't a concept, and a consumer skips it |

#### Every page carries a `type`, and an original needn't.
A Markdown original that arrived without a `type` isn't a concept to OKF: a consumer skips it, and the bundle still conforms[^okf]. New clippings take one from the Web Clipper's template, and `/tidy` lists the files that have none.

#### `SCHEMA.md` is a typed page, and `CLAUDE.md` needs no type.
`SCHEMA.md` carries `type: schema` in both placements. A `CLAUDE.md` inside the bundle stays as it is: OKF lets a file without a `type`, such as `AGENTS.md` or a README, sit in a bundle as a file that isn't a concept[^okf].

## Export
An export turns a bundle into plain OKF for a reader outside the vault. None is built yet.

| In the vault | In an export |
|---|---|
| Wikilinks | Markdown links to file paths, with spaces percent-encoded |
| Embeds | A Markdown image for a figure. A Base embed is dropped |
| Callouts | Blockquotes |
| `%%` comments | Removed |
| `.index.md` | `index.md`, without frontmatter below the root. The root's holds `okf_version`, `title`, `description` and `license` |
| The file name | `title` |
| Footnotes | `sources`, written as the next table says |

### How `sources` Is Written From Footnotes
| Rule | Why |
|---|---|
| One entry per footnote: its label as `id`, its link text as `title` | OKF joins a claim to its source by the footnote's label |
| `resource` is the source page's path from the bundle's root, with a leading `/` | A path without one resolves from the page's own folder |
| A second page named in the same footnote gets an entry without an `id` | An entry has one `resource`, and an `id` joins one footnote to one entry |
| The heading a footnote links is dropped | A `resource` names a page. The footnote still names the section |

#### The `okf-open-knowledge-format` skill's procedure for an Obsidian vault is this export.
It rewrites wikilinks, embeds, callouts and comments as the first table says, and keeps the keys it doesn't know. Tried on one Motor concept page, with `sources` written by these rules, the result conformed to v0.3 by the skill's fallback validator, which warned only about the missing `title`.

## Options Set Aside
| Option | Why it's set aside |
|---|---|
| `raw/` beside a `wiki/` folder | Two folders at the top, and the originals sit outside the bundle whose pages cite them |
| Originals inside `sources/`, beside their pages | "Never edit an original" loses its path, and Markdown originals mix with pages |
| OKF's vocabulary only, with an export | A module already conforms once its pages carry a `type`, so the bundle is native, and only links and the index wait for an export |
| Relative Markdown links in the vault | They work in Obsidian, but a link to a page in another module would name a path |
| Element first | Kept apart, in [[Structure First Layout]] |

## Known Patterns
- **Open Knowledge Format v0.3:** a bundle is a tree of Markdown files with frontmatter. A file with a `type` is a concept, and a bundle conforms when its frontmatter parses and its `index.md` and `log.md` follow their rules[^okf].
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
> - **A page that is its own resource,** such as a product description that is what a website shows. It may say so with `source: this`, or a property like it.
> - **The export isn't built or checked.** The skill's fallback validator doesn't resolve paths, and the official `validate.py` and okflint aren't installed. A source page and a resource guide weren't tried.
> - **`superseded_by`:** OKF's path from a deprecated page to its replacement. A decision note names the one it `replaces` instead, the other way round.
> - **A `work` kind,** for a film, a game or a book that isn't a source. Those are products for now.
> - **Subject hubs:** concept pages for subjects that saves name, such as music and sports. They pass the test as concepts; whether they want a `topic` type of their own is open.

[^karpathy]: [[llm-wiki (Clipping)#Architecture]].
[^okf]: [[open-knowledge-formatSPEC.md at main|OKF v0.3]]: §2 terminology, §3 bundle structure, §4 frontmatter and body, §5 provenance and lifecycle, §6 links and paths, §8 index files, §11 conformance.
[^okf-examples]: [[OKF Format Examples — Open Knowledge Format Bundles (Clipping))|OKF Format Examples]], okf.md: the eight folder trees, and example 7, an agent's context.
[^obsidian-wiki]: Ar9av, [obsidian-wiki: Architecture](https://github.com/Ar9av/obsidian-wiki/blob/main/docs/architecture.md), "Vault structure" and "Open Knowledge Format".
[^schema]: schema.org, [Thing](https://schema.org/Thing), "More specific types".
[^wikidata]: Wikidata, [instance of (P31)](https://www.wikidata.org/wiki/Property:P31) and [subclass of (P279)](https://www.wikidata.org/wiki/Property:P279).
[^diataxis]: Daniele Procida, [Diátaxis](https://diataxis.fr/): tutorials, how-to guides, reference and explanation.
[^btree]: Wikipedia, [B-tree](https://en.wikipedia.org/wiki/B-tree).
