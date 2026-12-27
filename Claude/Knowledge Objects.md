---
type: agent-context
fileClass: Agent Context.class
created: 2026-11-21
updated: 2026-12-26
aliases:
  - Wiki Pages
domain:
  - "[[AI.domain]]"
description: "Writing or editing a knowledge object (source, resource guide, entity, concept, synthesis, analysis): which type a page takes, and the rules all six share"
tags: []
created_by: claude
---

# Knowledge Objects

Part of [[CLAUDE]]. Read it before writing or editing a knowledge object: a source, resource guide, entity, concept, synthesis or analysis page. Read the class of the page's type with it, and follow both as you follow CLAUDE.md. This file says which type a page takes and what all six share; each type's own rules are in its class. Which folder a page goes in is under Domains in CLAUDE.md, with the details in [[Domain Folders]].

## Kinds of page
| `type`                                                        | One page per                                                       | Class               |
| ------------------------------------------------------------- | ------------------------------------------------------------------ | ------------------- |
| `source`                                                      | Source: what it says, each fact with its place in the original     | [[Source.class]]    |
| `guide`                                                       | Resource: what it is, how it is laid out and how to use it         | [[Resource Guide.class]] |
| `entity` and an entity's subtype, such as `person` or `place` | Named thing there is only one of: who or what it is                | [[Entity.class]]    |
| `concept`                                                     | Idea that many things are cases of: what it means and how it works | [[Concept.class]]   |
| `synthesis`                                                   | Subject: separate pieces or sources combined into a bigger picture | [[Synthesis.class]] |
| `analysis`                                                    | Question or thing broken down into its parts to see how it works   | [[Analysis.class]]  |

- **A type's class is its guide.** It says when to make a page of the type, where the page lives, how to write it, and what its fields and sections hold. The six classes are in `Meta/Classes/Abstract/`.
- **The six serve any knowledge base:** a wiki compiled from sources, a project's documentation, an agent's memory.
- **The rules that hold only while a wiki is compiled from sources** are in the `/ingest` command, `Meta/vault-plugin/commands/ingest.md`: when an entity earns a page, and what counts as evidence.

### Source or guide
**Decide by what the page is about: a source page says what one document says, and a resource guide describes a thing that is used.** A source page is a summary, and a guide is a manual.

|                        | Source page                                          | Resource guide                                              | Entity page                                 |
| ---------------------- | ---------------------------------------------------- | ----------------------------------------------------------- | ------------------------------------------- |
| It is about            | What one document says                               | The resource itself: its parts, its values, how it is used  | Who or what a named thing is                |
| It reads as            | A summary                                            | A reference manual                                          | A profile                                   |
| It is complete when    | The main points are there, each with its place       | Every part a user needs is there, under its own name        | The known facts are there                   |
| When the thing changes | Nothing: an original never changes                   | The page changes with it                                    | A fact is added                             |
| Examples               | A paper on a control method; a product announcement  | A product list's columns; a controller's parameters         | The company that makes the controller       |

- **One thing can have more than one page.** A datasheet gets a source page for what it says, the part it describes an entity page, and its register map a guide.
- **A page filed before this rule keeps its `type` until I ask to change it.**

### Entity or concept
**Decide by what the page is about: an entity is one particular thing, and a concept is an idea that many things are cases of.** The test places the page first, and the entity's subtype is chosen after it, from [[Entity.class#Subtypes]].

|          | Entity                                                      | Concept                                            |
| -------- | ----------------------------------------------------------- | -------------------------------------------------- |
| It is    | A particular: there is one of it                            | A universal: many things are cases of it           |
| The test | It has a where or a when, so it goes on a map or a timeline | It has a definition, and cases                     |
| Its name | A proper name                                               | A common noun, or a coined term                    |
| Examples | Los Angeles, the Olympics, the Second Amendment, Bitcoin    | Street racing, esports, gun policy, cryptocurrency |

| Hard case                                         | Goes to                    | Because                                                                           |
| ------------------------------------------------- | -------------------------- | --------------------------------------------------------------------------------- |
| A method with a name: Lean Startup, Zettelkasten  | `concepts/`                | Anyone can apply it, so it has cases. A book of the same name is a source         |
| A subject area: music, sports                     | `concepts/`                | A category, and its members are its cases                                         |
| A category of people: millennials                 | `concepts/`                | People are cases of it. A movement that acts under one name is an `organization`  |
| A fictional place: Hogwarts                       | `entities/`, as a `place`  | There is one of it, on its story's map                                            |
| A recurring event: Christmas, the Olympics        | `entities/`, as an `event` | One event, with many editions                                                     |
| A constant or a theorem: pi                       | `concepts/`                | It is defined, and has no where or when                                           |

- **The test decides the folder, and the list of subtypes never does.** A list of subtypes always has gaps. A named thing that fits none is still an entity and takes `type: entity`; it never falls to `concepts/` for want of one.
- **A page filed before this rule keeps its folder and its `type` until I ask to move it.** Update it where it is, and never make a second page for the same thing.

### Synthesis or analysis
**Decide by what the page does: an analysis breaks one thing down into its parts to see how it works, and a synthesis combines separate pieces or sources into a new, bigger picture.** How many sources it draws on doesn't decide it.

|                       | Synthesis                                                                                                | Analysis                                                                           |
| --------------------- | -------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| What it does          | Combines separate pieces or sources into a new, bigger picture                                           | Breaks one thing down into its parts to see how it works                           |
| Scope                 | Any set of pieces, within one domain or module or across several. A domain's overview is one             | One thing: a question, a comparison, a decision, a system                          |
| What backs each claim | Each piece cites its source, concept or entity page; the claims that join the pieces are marked inferred | Your reasoning, with sources as inputs                                             |
| What it may read      | Pages compiled from `raw/` (source, concept and entity pages) and other syntheses                        | Anything: sources, my `Thinking/` and `Daily/`, projects, code, other analyses     |
| Disagreements         | Shown in `[!question]` callouts, never settled                                                           | Weighed and settled, with reasons                                                  |
| Lifespan              | Kept current: update it at each ingest that touches a piece it combines                                  | A dated snapshot of its inputs. A newer analysis replaces it instead of a rewrite. |
| As evidence           | Never. Concept pages may link it, but cite the source pages.                                             | Never                                                                              |
| My own work           | Only as source pages of notes I name for ingest                                                          | Allowed: anything measured against my work is analysis                             |

- A page that does both is split: the breakdown becomes an analysis, the picture a synthesis, and each links the other.
- Concept pages never cite a synthesis or an analysis as evidence. Nothing you generate counts as an independent source, whatever its `type`.
- **Claims of your own are marked in both.** An analysis marks each claim as stated (with its source), inferred, or speculation, and records the question it answers in `question` and what it read in `inputs`. A synthesis marks the claims that join its pieces as inferred, or speculation.
- Promote a claim from an analysis or a synthesis to a concept page only when it is sourced or I sign off.

## Page layout
A page is split into parts by `---`, and each part is one feature's contribution to the page. Which parts a type has, and the headings in each, are in its class under Sections.

| Part                                 | Holds                                                                                                                                                                             |
| ------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Visual** (top)                     | The one-sentence callout (an analysis: its Answer), then the page's content, each idea in the simplest form that holds its shape: a table, list, diagram, drawing, math or chart. |
| **Prose** (below the first `---`)    | The explanation in full sentences, with the depth a visual leaves out: the reasoning, the caveats, who argues what. `[!question]` callouts for disagreements go here.             |
| **Trailer** (after the prose)        | The links that need a reason or a rule: `## Connections`, then `## Sources`.                                                                                                      |
| **Links** (the last part)            | `## Links`, embedding `![[Backlinks.tracker.base]]`: every note that links the page, sorted by type, so a relation such as authorship shows without being written down.              |

- The visual layer is an addition, never a replacement: the prose stays complete on its own. The visual layer shows what the sources say. It may redraw or rearrange a cited result, but adds no claim of its own. In an analysis, it may show the analysis's own reasoning, marked as the prose marks it.
- **Which form each idea takes, and the summary sentence that opens a paragraph that explains, follow the document rules in force.** On a knowledge object, the summary sentence:
  - Sums up what the paragraph cites, so the footnotes stay in the body.
  - Holds on every type of page. Lists, tables and short facts stay as they are.
  - Comes to an existing page the next time its prose is edited. Redrawing only its visual layer leaves the prose as it is ([[Visual Layers]]).
- Use no other `---` in the body, so the Slides plugin shows one page per part.
- A possible error noticed while editing a page (a slip, a sum that doesn't add up, a claim without a source) goes in a `> [!question] Claude's note: …` callout right after the block where it occurs. The text it questions stays as it is.
- **A page that saves name lists them in `## Saves`,** which embeds `![[Save.tracker.base]]`, at the end of its prose part. One embed per page, so a change to how saves are found or shown goes in that one file.
- **Citations are footnotes** on concept, entity, synthesis and analysis pages, in every layer: `[^smith-13]` after the claim, and `[^smith-13]: [[<source page>#<section>|Smith pp. 13–16]]` at the end of the page. Name a footnote after its source and page, and reuse it for the same citation. A footnote's text names its source as well as the page ("Smith p. 185", not "p. 185"); a PDF cited directly takes the name set for it under `pdf_authors` in `Meta/Claude/Wiki Layout/wiki-layout.toml`.
- **Generic links need no rule: `## Links` shows them.** A link is kept separately only for a special reason: by hand when it needs a reason (Connections) or names a source (Sources), or as a property when it is a kind a view queries (below). Everything else is a link in the text, and the tracker lists it.
- **The trailer holds the page's connections and sources, in the body, not in properties.** A link there can say what it gives the page, which a property can't.
  - **`## Connections`** lists the pages this one connects to, under a `###` heading per kind of link, which the type's class lists. A link gets its reason where the reason isn't obvious (`- [[Field Weakening]]: pushes current past the q-axis`). A connection with no page of its own is plain text. A `###` heading whose list is empty may be removed.
  - **A relation derived by reasoning isn't a connection,** such as a symmetry between two fields. It goes in a synthesis that links both pages, and their links parts show it.
  - **`## Sources`** lists the source pages the page draws on, each with what it gives the page: the sections and pages cited, or for a save, the line it quotes (`- [[Save]]: "quote"`).
  - **No `sources`, `related` or `contrasts_with` property** on these pages. This isn't the `source` property of a source page, which links the raw file the page summarizes and stays.
  - **A few link properties are kept, each specific to one kind of link:** `textbook` on a concept that comes from a textbook ([[Textbooks and Technical Sources#Concept page]]), and a module's own, such as a Subject module's `prerequisites`. A new one is added only when its kind of link needs a view of its own.
  - Footnote definitions stay at the very end of the page, after the links part.
  - An existing page moves to this layout the next time its Connections or Sources are edited: the sections go below a `---`, their labels (`- Related:`) become `###` headings, and anything only its `sources` property lists joins `## Sources` before the property goes.
- **A `cover` property** names the page's picture for Gallery cards. On a page with a visual layer it is that layer's key figure, an SVG in the wiki's `figures/` folder (`wiki/figures/`, `<Domain>/wiki/figures/`), named for what it shows and unique across the vault. It comes one of two ways, so there is always one copy:
  - **Mermaid first.** A diagram Mermaid can draw (branching flows, loops, trees, graphs, state machines) stays Mermaid: its source is easier to edit. Draw an SVG only for what Mermaid draws badly: geometry, vectors, waveforms, plots, circuits, grids.
  - **Drawn:** an SVG file with explicit colors, embedded in the visual layer (`![[Name.svg|420]]`). The file is the original. It is drawn on white, and `Meta/Claude/Wiki Layout/scripts/theme_figures.py` makes it transparent and adds the dark-mode rule.
  - **Mermaid:** the Mermaid block after a `%% cover %%` line, or else the first Mermaid block in the visual layer, is the original. `Meta/Claude/Wiki Layout/scripts/render_covers.js`, run through the Obsidian CLI, renders it to the SVG named in `cover`. Run it again after a diagram changes; it also reports Mermaid blocks that fail to render.
  - A figure file holds no theme colors. Its only dark-mode rule is generic: invert brightness and keep hues. It follows the system's light/dark setting, because an image can't see Obsidian's. The CSS snippet `Wiki Figures` flips figures once more when Obsidian's theme differs from the system's, so they follow Obsidian. Theme-matched colors, if wanted later, go in that snippet, not in the files.
- How to draw a visual layer and its cover, and check them: [[Visual Layers]].
- Examples in `Meta/Claude/Wiki Layout/`: [[Example - LLM Wiki]], a concept page with all three parts, and [[Example - Where a New Note Goes]], an analysis.

## Descriptions and indexes
- Every wiki page gets a `description` property: one line, under about 25 words, saying what the page is. The index and the Dashboard show it, and Claude reads it first, so write it when you create the page and update it when the page changes. No contact details.
- Each wiki has two pages about its pages, one for each reader:
  - **The index, for Claude:** `<Module> index.md` in the wiki's folder (`Motor/wiki/Motor index.md`). Every page with its `description`, grouped by kind, and the large collections by count, as plain text. A Base shows nothing to a session that reads files, so Claude reads the index first. An index over 40 KB splits: it then lists its parts, `<Module> index - <Kind>.md`, and a kind still too large is cut by first letter (`<Module> index - Entities (I–R)`). `Meta/Claude/Wiki Layout/scripts/wiki_index.py --apply` writes them from the descriptions, for the wikis named in `Meta/Claude/Wiki Layout/wiki-layout.toml`, and `--prune` removes parts it no longer writes. Run it after adding or renaming pages or changing a description. Never edit an index by hand.
  - **The Dashboard, for me:** `<Module> Dashboard.md` (`type: dashboard`) at the wiki's root, which embeds `Meta/Explorers/Wiki.explorer.base`: every page of the wiki the Dashboard sits in, by category. It is for browsing in Obsidian and shows nothing as text. A wiki whose views differ, or whose collections would crowd the explorer, keeps a Base of its own beside its Dashboard, filtering relative to it (`Knowledge Wiki.base`). `Meta/Bases/Wikis.base` lists every wiki together, with a Wiki column.
- Each wiki also has one page per category at its root, `<Module> <Category>` (`Coding Concepts`), from the category's page in `Meta/Explorers/` (`Wiki Sources.explorer.md`, `Wiki Entities.explorer.md`, `Wiki Concepts.explorer.md`, `Wiki Synthesis.explorer.md`, `Wiki Analyses.explorer.md`). It embeds the explorer beside that page, which lists that kind of page in the page's own folder. `Meta/Bases/Wiki <Category>.base` (`Wiki Sources`, `Wiki Entities`, `Wiki Concepts`, `Wiki Synthesis`, `Wiki Analyses`) lists one category across every wiki, grouped by wiki. Their views are Gallery and Recently added as cards, Table, and No description. A card's picture is the page's `cover`, or else the picture of a save that links to the page, so a page with neither gets a text-only card. How Bases are written: [[Base Filters and Views]]. Never list pages by hand. 
- There's no wiki log. Recently added shows what's new, and [[Vault Design Decisions]] records decisions about how the vault works.

> [!trial] Since 2026-12-24 #trial
> **A wiki may keep its index in `.index.md` files, one per folder as needed,** instead of `<Module> index.md`. A wiki is on the trial when its folder holds an `.index.md`; any other wiki keeps its named index.
> - **Reading one:** start at `wiki/.index.md`. When the list is too large for one file, each subfolder has its own `.index.md`, and a folder without subfolders is cut by kind, then domain, then first letter (`.index - Tool.md`, `.index - Person, AI.md`). Open them by path, since some search tools skip names that start with a dot.
> - **Properties:** the frontmatter holds the folder's properties for Claude and the tools. `name` in the wiki's `.index.md` is the wiki's name. The script keeps every property it doesn't write itself, and rewrites the rest of the file. A property that is on the folder note isn't repeated here.
> - **Mentioning one:** by path in backticks, not as a link. Obsidian opens a name that starts with a dot only while the Unhide plugin is on.
> - **Adding a wiki:** put an `.index.md` holding its `name` in the wiki's folder and run the script. Then name the new file in the module's `CLAUDE.md`, `SCHEMA.md` and Dashboard. The script lists the old named index as stale, and `--prune` deletes it.

## Status and freshness
- **Every wiki page carries `status`,** which its template sets to `stable`: ready to use. `draft` marks a page that isn't ready yet, and `deprecated` one kept only for links and history, such as a decision that another has replaced. Leave a draft or a deprecated page out of answers unless I ask about it. A module may also use `testing`, for a page whose matter is unsettled. A page without `status` reads as `stable`.
- **`stale_after`** holds the instant a page's content stops being current, when that is known ahead: the day a price ends or a plan changes. Write it as a date and time in UTC, `stale_after: 2027-06-01T00:00:00Z`, and leave it empty on a page with no such date. When an answer rests on a page past its `stale_after`, say so.
- Both are fields of the Open Knowledge Format, which the wikis are adopting. Its other fields aren't written by hand.
