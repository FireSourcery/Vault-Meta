---
type: agent-context
fileClass: Agent Context.class
created: 2026-11-21
updated: 2026-12-25
domain:
  - "[[AI.domain]]"
description: "Writing or editing a wiki page (source summary, entity, concept, synthesis, analysis)"
tags: []
created_by: claude
---

# Wiki Pages

Part of [[CLAUDE]]. Read it before writing or editing a wiki page (source summary, entity, concept, synthesis or analysis), and follow it as you follow CLAUDE.md. Which folder a page goes in is under Domains in CLAUDE.md, with the details in [[Domain Folders]].

## Kinds of page
- Entities (`wiki/entities/`, or a domain folder's `wiki/entities/`): one page per named thing there is only one of, from `Meta/Templates/Entity.template.md`. `type` says which kind, from the table under [[#Entity or concept]].
- Create an entity page only when the entity is central to a source or appears in two or more. Otherwise mention it in plain text.
- Concepts (`wiki/concepts/`, or a domain folder's `wiki/concepts/`): one page per idea that many things are cases of, such as an idea, a method or a topic. Concept pages link to the entities they involve. A named thing is an entity, never a concept ([[#Entity or concept]]).
- Syntheses (`wiki/synthesis/`, or a domain folder's `wiki/synthesis/`): pages that combine separate pieces or sources into a new, bigger picture, within one domain or module or across several, `type: synthesis`, from `Meta/Templates/Synthesis.template.md`. One within a domain goes in that domain's wiki; one that spans domains or modules goes in the general-knowledge module's `wiki/synthesis/` (`Knowledge/wiki/synthesis/`). A domain's overview, `<Domain> overview.md`, is one; it sits in the domain folder's `wiki/`, or in `wiki/synthesis/` for a domain without a folder.
- Analyses (`wiki/analyses/`, or a domain folder's `wiki/analyses/`): pages that break one thing down into its parts to see how it works, `type: analysis`, from `Meta/Templates/Analysis.template.md`.

> [!trial] Since 2026-12-23 #trial
> **A concept may have a focused page in each domain,** holding what the idea means and how it's used there.
> - **When to make one:** when the two pages would change for different reasons, so a new source on one domain changes only that domain's page. Content that would have to be corrected on both goes on one page, and the other links it. A one-line definition may repeat.
> - **When not to:** an idea that reads the same in every domain stays one page, with each domain in its `domain` list. Entities stay one page each.
> - **Name:** its own name if it has one (`Motor Control State Machine`), else the idea with its domain in brackets (`Filtering (Motor)`). The plain name (`Filtering`) is for a general page on the idea itself, written once a source covers it.
> - **Links:** a new focused page links the existing pages on the same idea, under `### Related`. A comparison that needs explaining is a synthesis.
> - Focused pages aren't near-duplicates for `/tidy`, unless they repeat each other's content.
> - Pages written before the trial keep their names until I ask to align them.

## Page layout
| Kind of page | Parts, split by `---`                                                        | Citations              |
| ------------ | ---------------------------------------------------------------------------- | ---------------------- |
| Concept      | Four: visual layer, prose, trailer (`## Connections`, `## Sources`), links    | Footnotes              |
| Synthesis    | Three: visual layer, prose, trailer (`## Sources`)                            | Footnotes              |
| Analysis     | Two: visual layer, prose. Its `## Inputs` section lists what it read          | Footnotes              |
| Entity       | Three: the facts, the trailer (`## Connections`, `## Sources`), links         | Footnotes              |
| Source       | Whatever structure best captures that source                                 | Its own citation style |

Each part is one feature's contribution to the page, as [[Documents#Content First, One Section per Topic]] says for `---` rules.

| Part                                 | Holds                                                                                                                                                                             |
| ------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Visual** (top)                     | The one-sentence callout (an analysis: its Answer), then the page's content, each idea in the simplest form that holds its shape: a table, list, diagram, drawing, math or chart. |
| **Prose** (below the first `---`)    | The explanation in full sentences, with the depth a visual leaves out: the reasoning, the caveats, who argues what. `[!question]` callouts for disagreements go here.             |
| **Trailer** (after the prose)        | The links that need a reason or a rule: `## Connections`, then `## Sources`.                                                                                                      |
| **Links** (the last part)            | `## Links`, embedding `![[Backlinks.tracker.base]]`: every note that links the page, sorted by type, so a relation such as authorship shows without being written down.              |

- The visual layer is an addition, never a replacement: the prose stays complete on its own. The visual layer shows what the sources say. It may redraw or rearrange a cited result, but adds no claim of its own. In an analysis, it may show the analysis's own reasoning, marked as the prose marks it.
- **Which form each idea takes, and the summary sentence that opens a paragraph that explains, follow [[Documents#Formatting Carries Meaning]].** On a wiki page, the summary sentence:
  - Sums up what the paragraph cites, so the footnotes stay in the body.
  - Holds on every kind of wiki page. Lists, tables and short facts stay as they are.
  - Comes to an existing page the next time its prose is edited. Redrawing only its visual layer leaves the prose as it is ([[Visual Layers]]).
- An analysis keeps its sections (Inputs, What the inputs say, What follows…) in its prose part.
- Use no other `---` in the body, so the Slides plugin shows one page per part.
- A possible error noticed while editing a page (a slip, a sum that doesn't add up, a claim without a source) goes in a `> [!question] Claude's note: …` callout right after the block where it occurs. The text it questions stays as it is.
- **A page that saves name lists them in `## Saves`,** which embeds `![[Save.tracker.base]]`, at the end of its prose part. One embed per page, so a change to how saves are found or shown goes in that one file.
- A concept page with too little prose to picture, such as a topic hub that lists saves, keeps only its callout above the first rule. Its card shows a save's thumbnail.
- Entity pages have no visual layer. A kind of entity that would gain from a visual, such as a timeline, is decided when it comes up.
- **Citations are footnotes** on concept, entity, synthesis and analysis pages, in every layer: `[^smith-13]` after the claim, and `[^smith-13]: [[<source page>#<section>|Smith pp. 13–16]]` at the end of the page. Name a footnote after its source and page, and reuse it for the same citation. A footnote's text names its source as well as the page ("Smith p. 185", not "p. 185"); a PDF cited directly takes the name set for it under `pdf_authors` in `Meta/Claude/Wiki Layout/wiki-layout.toml`.
- **Generic links need no rule: `## Links` shows them.** A link is kept separately only for a special reason: by hand when it needs a reason (Connections) or names a source (Sources), or as a property when it is a kind a view queries (below). Everything else is a link in the text, and the tracker lists it.
- **The trailer holds the page's connections and sources, in the body, not in properties.** A link there can say what it gives the page, which a property can't.
  - **`## Connections`** lists the pages this one connects to, under a `###` heading per kind: `### Related` and `### Contrasts With` on a concept, `### Concepts` and `### Related Entities` on an entity, and `### Built From`, with an optional `### Used By`, on a textbook concept ([[Textbooks and Technical Sources]]). A link gets its reason where the reason isn't obvious (`- [[Field Weakening]]: pushes current past the q-axis`). A connection with no page of its own is plain text. A `###` heading whose list is empty may be removed.
  - **A relation derived by reasoning isn't a connection,** such as a symmetry between two fields. It goes in a synthesis that links both pages, and their links parts show it.
  - **`## Sources`** lists the source pages the page draws on, each with what it gives the page: the sections and pages cited, or for a save, the line it quotes (`- [[Save]]: "quote"`).
  - **No `sources`, `related` or `contrasts_with` property** on these pages. This isn't the `source` property of a source page, which links the raw file the page summarizes and stays.
  - **A few link properties are kept, each specific to one kind of link:** `textbook` on a concept that comes from a textbook ([[Textbooks and Technical Sources#Concept page]]), and a module's own, such as a Subject module's `prerequisites`. A new one is added only when its kind of link needs a view of its own.
  - Footnote definitions stay at the very end of the page, after the links part.
  - An existing page moves to this layout the next time its Connections or Sources are edited: the sections go below a `---`, their labels (`- Related:`) become `###` headings, and anything only its `sources` property lists joins `## Sources` before the property goes.
- **A `cover` property** names the page's picture for Gallery cards. On a two-layer page it is the visual layer's key figure, an SVG in the wiki's `figures/` folder (`wiki/figures/`, `<Domain>/wiki/figures/`), named for what it shows and unique across the vault. It comes one of two ways, so there is always one copy:
  - **Mermaid first.** A diagram Mermaid can draw (branching flows, loops, trees, graphs, state machines) stays Mermaid: its source is easier to edit. Draw an SVG only for what Mermaid draws badly: geometry, vectors, waveforms, plots, circuits, grids.
  - **Drawn:** an SVG file with explicit colors, embedded in the visual layer (`![[Name.svg|420]]`). The file is the original. It is drawn on white, and `Meta/Claude/Wiki Layout/scripts/theme_figures.py` makes it transparent and adds the dark-mode rule.
  - **Mermaid:** the Mermaid block after a `%% cover %%` line, or else the first Mermaid block in the visual layer, is the original. `Meta/Claude/Wiki Layout/scripts/render_covers.js`, run through the Obsidian CLI, renders it to the SVG named in `cover`. Run it again after a diagram changes; it also reports Mermaid blocks that fail to render.
  - A figure file holds no theme colors. Its only dark-mode rule is generic: invert brightness and keep hues. It follows the system's light/dark setting, because an image can't see Obsidian's. The CSS snippet `Wiki Figures` flips figures once more when Obsidian's theme differs from the system's, so they follow Obsidian. Theme-matched colors, if wanted later, go in that snippet, not in the files.
- On entity pages `cover` stays empty until a picture is chosen for that kind of entity.
- Source pages take whatever structure best captures their source, and keep their own way of citing it, such as a textbook chapter's links to PDF pages ([[Textbooks and Technical Sources]]).
- How to draw a visual layer and its cover, and check them: [[Visual Layers]].
- Examples in `Meta/Claude/Wiki Layout/`: [[Example - LLM Wiki]], a concept page with all three parts, and [[Example - Where a New Note Goes]], an analysis.

## Where source pages go
- A source page sits in `wiki/sources/`, or a domain folder's `wiki/sources/`, at the same folder path as the `raw/` folder it was ingested from. `raw/Blogs/Example Blog/` gives `wiki/sources/Blogs/Example Blog/`. A file at the top of `raw/` gives a page at the top of `wiki/sources/`, and a single file ingested on its own goes in the mirror of its folder.
- Mirroring stops at the ingested folder: inside it, pages are flat however deep the `raw/` folder goes.
- **A raw file that compiles into several source pages gets a folder of its own,** such as a textbook with a page per chapter. The folder sits where the file's page would, and is named after the page for the whole source (a textbook's book page), which is its folder note. `raw/Textbooks/Example Book.pdf` gives `wiki/sources/Textbooks/Example Book/`, holding `Example Book.md` and the chapter pages. This holds inside an ingested folder too, where the other pages stay flat.
- Each ingested folder gets one cover page, with `covers:` set to the folder's path relative to `raw/` (`covers: "Courses/Example Course"`). It sits in the folder's mirror with the other pages, and lists them.
  - Covers don't nest: ingesting a subfolder of a covered folder updates that folder's cover page.
  - When I ingest a folder as one source, its cover page is its only page.
  - Before giving each file its own page in a folder of more than about 20 files that no cover page covers, ask me.
- Page names stay titles, unique across the vault. They never copy the raw file's name.
- The raw file decides the place. A source's first domain decides where it's filed in `raw/`. If I re-file it later, its page follows, even into another wiki.
- **Saves are source pages kept outside the wiki,** in `Media/X/`, `Media/Instagram/`, `Media/Pinterest/` and `Media/YouTube/`, with nothing behind them in `raw/`. An entity or concept page links and cites them like any source page, and a name that 2 or more of them link can get a page of its own.
- When I reorganize `raw/`, `/tidy` reports the pages to move and any `covers` to update. Move them through Obsidian so links follow.

## Entity or concept
**Decide by what the page is about: an entity is one particular thing, and a concept is an idea that many things are cases of.** The test places the page first, and the kind of entity is chosen after it.

|          | Entity                                                      | Concept                                            |
| -------- | ----------------------------------------------------------- | -------------------------------------------------- |
| It is    | A particular: there is one of it                            | A universal: many things are cases of it           |
| The test | It has a where or a when, so it goes on a map or a timeline | It has a definition, and cases                     |
| Its name | A proper name                                               | A common noun, or a coined term                    |
| Examples | Los Angeles, the Olympics, the Second Amendment, Bitcoin    | Street racing, esports, gun policy, cryptocurrency |

| An entity's `type` | A page about                                                                    |
| ------------------ | ------------------------------------------------------------------------------- |
| `person`           | A person, real or fictional                                                     |
| `organization`     | People who act under one name: a company, a school, a team, a movement          |
| `place`            | Somewhere on a map: a city, a country, a venue, a fictional world               |
| `event`            | Something that happens at a time: a war, a championship, a festival, a holiday  |
| `product`          | Hardware, or another product                                                    |
| `tool`             | Software, a language or a library                                               |
| `channel`          | Somewhere that publishes: a YouTube channel, a blog, a podcast, a newsletter    |
| `entity`           | A named thing none of the kinds fits: a law, an award, a program                |

| Hard case                                         | Goes to                    | Because                                                                           |
| ------------------------------------------------- | -------------------------- | --------------------------------------------------------------------------------- |
| A method with a name: Lean Startup, Zettelkasten  | `concepts/`                | Anyone can apply it, so it has cases. A book of the same name is a source         |
| A subject area: music, sports                     | `concepts/`                | A category, and its members are its cases                                         |
| A category of people: millennials                 | `concepts/`                | People are cases of it. A movement that acts under one name is an `organization`  |
| A fictional place: Hogwarts                       | `entities/`, as a `place`  | There is one of it, on its story's map                                            |
| A recurring event: Christmas, the Olympics        | `entities/`, as an `event` | One event, with many editions                                                     |
| A constant or a theorem: pi                       | `concepts/`                | It is defined, and has no where or when                                           |

- **The test decides the folder, and the list of kinds never does.** A list of kinds always has gaps. A named thing that fits no kind is still an entity and takes `type: entity`; it never falls to `concepts/` for want of a kind.
- **A kind earns a `type` of its own when its pages share a field or a view,** as a place can say where it is and an event when it happens. Propose a new kind instead of adding one.
- **A page filed before this rule keeps its folder and its `type` until I ask to move it.** Update it where it is, and never make a second page for the same thing.

## Synthesis or analysis
**Decide by what the page does: an analysis breaks one thing down into its parts to see how it works, and a synthesis combines separate pieces or sources into a new, bigger picture.** How many sources it draws on doesn't decide it.

|                       | Synthesis                                                                                                 | Analysis                                                                           |
| --------------------- | --------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| What it does          | Combines separate pieces or sources into a new, bigger picture                                            | Breaks one thing down into its parts to see how it works                           |
| Scope                 | Any set of pieces, within one domain or module or across several. A domain's overview is one             | One thing: a question, a comparison, a decision, a system                          |
| What backs each claim | Each piece cites its source, concept or entity page; the claims that join the pieces are marked inferred  | Your reasoning, with sources as inputs                                             |
| What it may read      | Pages compiled from `raw/` (source, concept and entity pages) and other syntheses                         | Anything: sources, my `Thinking/` and `Daily/`, projects, code, other analyses     |
| Disagreements         | Shown in `[!question]` callouts, never settled                                                            | Weighed and settled, with reasons                                                  |
| Lifespan              | Kept current: update it at each ingest that touches a piece it combines                                   | A dated snapshot of its inputs. A newer analysis replaces it instead of a rewrite. |
| As evidence           | Never. Concept pages may link it, but cite the source pages.                                              | Never                                                                              |
| My own work           | Only as source pages of notes I name for ingest                                                           | Allowed: anything measured against my work is analysis                             |

- A page that does both is split: the breakdown becomes an analysis, the picture a synthesis, and each links the other.
- Concept pages never cite a synthesis or an analysis as evidence. Nothing you generate counts as an independent source, whatever its `type`.
- **Claims of your own are marked in both.** An analysis marks each claim as stated (with its source), inferred, or speculation, and records the question it answers in `question` and what it read in `inputs`. A synthesis marks the claims that join its pieces as inferred, or speculation.
- Promote a claim from an analysis or a synthesis to a concept page only when it is sourced or I sign off.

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

 