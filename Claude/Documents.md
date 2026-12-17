---
type: agent-context
fileClass: Agent Context.class
created: 2026-12-15
updated: 2026-12-16
domain:
  - "[[AI.domain]]"
description: "Writing or restructuring a note read as a piece of writing: design note, rule file, guide, reference note, wiki page"
tags: []
created_by: claude
---

# Documents

Part of [[CLAUDE]]. Read it before writing or restructuring a note read as a piece of writing, and follow it as you follow CLAUDE.md.

## Defaults and What Overrides Them
Everything in this file is a default: the principles and the heading format alike. A more specific rule replaces only the point it settles; the rest of this file still applies.

| What can override       | Settles                                                                | Where                                         |
| ----------------------- | ---------------------------------------------------------------------- | --------------------------------------------- |
| The note's template     | Whether it has a level 1 heading                                       | [[Classes and Templates#Title headings]]      |
| The note's class        | Its `##` headings, their wording and order (on trial)                  | [[Classes and Templates#Sections]]            |
| A rule file for its kind | Its layout, such as a wiki page's layers, citations and cover          | [[Wiki Pages#Page layout]], [[Visual Layers]] |
| A module's or the vault's own guide | Whatever it names                                          | Its `CLAUDE.md` and `SCHEMA.md`               |
| **This file**           | Whatever none of the above settles                                     |                                               |

For example, a project coversheet takes its `##` headings from [[Project.class]], word for word; the headings, tables and paragraphs inside those sections follow this file.

### Which Notes
- **Applies to** notes read as a piece of writing: design notes, rule files, guides, reference notes, wiki pages, analyses, READMEs.
- **One layer is enough** for objects, records mostly made of properties (a person, an account, a decision, a to-do list), and for short factual notes such as a changelog or a config reference.
- **Never restructured:** notes in my own words, such as `Daily/`, `Thinking/` and zettels. You write in them only as their own rules allow.
- **A piece prepared for publishing** keeps the format of the place it is published.

## Content First, One Section per Topic
A note read as a piece of writing puts the densest information first, at every level: the note opens with it, and so does each section.

| Part                      | Holds                                                                                                                                                                          |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Quick reference** (top) | A one-line summary, then what a reader looks up most (key values, decisions, commands), in one table or list                                                                  |
| **Sections**              | One per topic. Each opens with its content in its densest form (a table, list, diagram or chart), then explains it: the reasons, caveats and evidence the dense form leaves out |

- **One section per topic.** A topic never gets a second section further down, such as a table near the top and its explanation near the end. The explanation follows the content it explains.
- **Densest first, inside each section too.** What a reader looks up (key values, commands, decisions) comes before what shows structure (diagrams, maps), and both come before prose.
- **The quick reference only summarizes.** It shows what the sections say and opens no topic of its own. It may redraw or rearrange a result, but adds no claim.
- **Order sections by how often they're looked up:** what the thing is and how it's laid out first, background and rationale last.
- **A short note on a single topic** may split in two layers instead: its dense form above a `---`, its explanation below, so a paginating view such as the Slides plugin shows two pages. A note with several topics doesn't split, because the split turns each topic into two parallel sections. Which wiki pages split is [[Wiki Pages#Page layout]]'s call.
- **A `---` rule roughly marks where one feature's part of a note ends and the next begins.** A feature is one thing that contributes to the note, such as a wiki page's visual layer, its prose, or its trailer of connections and sources. Each gets a part of its own, so a paginating view shows one page per feature, and a rule never falls inside a feature's part. The two-layer split above is the simplest case.

## Formatting Carries Meaning
Explanations are formatted too. Let formatting show what a passage is doing, so a reader sees its shape before reading it; prose carries what formatting can't, such as the reasoning, the caveats, and how the parts connect.

| When the content is                              | Format it as                                         |
| ------------------------------------------------ | ---------------------------------------------------- |
| steps in order                                   | a numbered list                                      |
| a timeline, or steps that each hold details     | a table                                              |
| structure that branches, loops or cross-links    | a diagram: Mermaid, or a drawn figure               |
| parallel items, options or reasons               | bullets, nested where they nest                      |
| the term, rule or decision a passage turns on    | **bold**, where it first appears                     |
| a comparison across the same attributes          | a table                                              |
| math                                             | LaTeX: `$…$` inline, `$$…$$` as a block              |
| a caveat the reader must not miss                | a callout, such as `> [!warning]`                    |
| a value you'd query, filter or sort by           | a property, not body text                            |
| separate entries, such as decisions or accounts  | one note each, listed by a Base, as [[CLAUDE]] says  |
| a new topic                                      | a subsection heading                                 |
| a label repeated across notes of the same type   | a heading, at the tier its job calls for             |

- **Bold what a skimming reader should catch.** Bolding everything marks nothing.
- **A paragraph that explains opens with a sentence that reads alone as its summary.** It is set as a heading or in bold, so a skimming reader catches it: "A note without a home waits in the Inbox.", not "Unfiled notes". The body continues from it without repeating it.
- A paragraph stays for an argument that runs in one line of thought; break it up when it lists, sequences or compares.
- **Wording repeated across notes of the same type is generally a heading,** not a list or bold label: `### Concepts` and `### Related Entities` under a wiki entity's `## Connections`, not `- Concepts:` and `- Related entities:`. A heading can be linked and embedded (`[[AMD#Concepts]]`) and shows in the outline. It is the same idea as an object type's shared `##` headings ([[Classes and Templates#Sections]]), applied to the labels inside a section.
- **A diagram earns its place only with structure a table or list can't hold:** branches, loops, cross-links, or layout in space. Content that runs in one line, such as a timeline, a sequence of steps or a list, is a table or a numbered list. A flowchart that runs in one straight line is worse than either: it spends space on boxes and arrows, and has no columns for what each step holds.

## Heading Format

### Heading Case
- **Headings are in title case, APA style.** Capitalize every word except articles (a, an, the) and conjunctions and prepositions of three letters or fewer (and, as, at, but, by, for, if, in, nor, of, off, on, or, per, so, to, up, via, yet). Capitalize those too when first or last, or after a colon.
  - Words of four letters or more are capitalized whatever they are: With, From, Into, That.
  - So are short verbs and pronouns: Is, Be, It, Its.
  - Both parts of a hyphenated word: Self-Hosted.
- **Title case holds at every tier,** statements included: `#### A Filed Item Leaves the Inbox.`
- **Code, file names, property names and proper names keep their own spelling:** ``## The `domain` Property``, `## iPhone Backups`.
- **A heading whose wording a template or class fixes keeps it,** such as a project's `## Next actions`. So does a level 1 heading that repeats the file name.
- **A bold summary sentence in the body is not a heading** and keeps sentence case.
- Notes written before this rule keep their headings until I ask to align them.

### Heading Tiers by Job
Each heading tier has one job, and a heading's tier is chosen by its job. Tier 1 is the note's title, which its template decides.

| Tier        | Markdown        | Worded as                          | Tells the reader         | Example                                           |
| ----------- | --------------- | ---------------------------------- | ------------------------ | ------------------------------------------------- |
| 2           | `##`            | A topic or category                | Where to find something  | `## Filing`                                       |
| 3           | `###`           | A descriptive or contextual phrase | What they are looking at | `### When a Note Has No Home`                     |
| 4 and below | `####`, `#####` | A statement                        | The explanation itself   | `#### A Note Without a Home Waits in the Inbox.`  |

```markdown
## Filing

### When a Note Has No Home

#### A Note Without a Home Waits in the Inbox.
Neither the vault's guide nor a module's schema settles where it goes, so it waits in
`Inbox/` until I decide. `/process-inbox` asks again each time it runs.

### Where Each Kind of Capture Goes

| Capture       | Goes to                  |
| ------------- | ------------------------ |
| Writing       | The module's wiki pages  |
| Uploaded file | `raw/`, unchanged        |
| Meeting note  | `wiki/meetings/`         |
```

- **Tier 2 names; it never states.** It is the word or phrase a reader looks the section up by.
- **Tier 3 identifies; it never states.** It says which part or object follows, or under what condition: "When a Note Has No Home", "Where Each Kind of Capture Goes". A bare category belongs at tier 2, a statement at tier 4.
- **Tier 4 and below carry the explanation.** Each is a statement, written in full with its period.
- **The tier follows the job, not the depth.** A statement directly under a tier 2 is still a tier 4, with no tier 3 between.

### Titles by Object
A paragraph, list, table or diagram is an object, and an object's title says what it is.

| Object                 | Its title                                            | Required         |
| ---------------------- | ---------------------------------------------------- | ---------------- |
| Paragraph              | Its first sentence, set as a tier 4 or lower heading | When it explains |
| List, table or diagram | A tier 3 phrase, or a tier 4 or lower statement      | No               |

- **A paragraph is treated like any other object, except that its title is its first sentence,** written in full as the heading.
- **A title is worded as its tier requires.** At tier 3 it names the object; at tier 4 and below it states what the object shows.
- **Tier 4 by default.** A lower tier is for a paragraph that elaborates the one above it.
