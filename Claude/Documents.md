---
type: agent-context
fileClass: Agent Context.class
created: 2026-12-15
status: draft
domain:
  - "[[AI.domain]]"
description: "Writing a document: explainer, design document, reference page, overview or analysis"
tags: []
created_by: claude
---

# Documents

> [!note] Draft
> A copy of the global documentation rules (`rules/documents.md`), not yet part of [[CLAUDE]]: it has no row in the "Read when the task comes up" table, so no session loads it.

## Content first, one section per topic
Explainers, design documents, reference pages, overviews, and analysis put the densest information first, at every level: the document opens with it, and so does each section.

| Part                      | Holds                                                                                                                                                                          |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Quick reference** (top) | A one-line summary, then what a reader looks up most (key values, decisions, commands), in one table or list                                                                  |
| **Sections**              | One per topic. Each opens with its content in its densest form (a table, list, diagram or chart), then explains it: the reasons, caveats and evidence the dense form leaves out |

- **One section per topic.** A topic never gets a second section further down, such as a table near the top and its explanation near the end. The explanation follows the content it explains.
- **Densest first, inside each section too.** What a reader looks up (key values, commands, decisions) comes before what shows structure (diagrams, maps), and both come before prose.
- **The quick reference only summarizes.** It shows what the sections say and opens no topic of its own. It may redraw or rearrange a result, but adds no claim.
- **Order sections by how often they're looked up:** what the thing is and how it's laid out first, background and rationale last.
- **A short page on a single topic** may split in two layers instead: its dense form above the document's only divider (`---` in Markdown, `<hr>` in HTML), its explanation below, so a paginating viewer shows two pages. This suits granular pages such as wiki pages. A document with several topics doesn't split, because the split turns each topic into two parallel sections.
- **One layer is enough** for short, mostly factual documents: an entry about one person or thing, a contact, a changelog, a config reference.
- A project with its own layout rules, such as an Obsidian vault's wiki pages, decides what its documents hold.

## Formatting carries meaning
Explanations are formatted too. Let formatting show what a passage is doing, so a reader sees its shape before reading it; prose carries what formatting can't, such as the reasoning, the caveats, and how the parts connect.

| When the content is                           | Format it as                     |
| --------------------------------------------- | -------------------------------- |
| steps in order                                | a numbered list                  |
| a timeline, or steps that each hold details  | a table                          |
| structure that branches, loops or cross-links | a diagram                        |
| parallel items, options or reasons            | bullets, nested where they nest  |
| the term, rule or decision a passage turns on | **bold**, where it first appears |
| a comparison across the same attributes       | a table                          |
| a caveat the reader must not miss             | a callout                        |
| a new topic                                   | a subsection heading             |

- **Bold what a skimming reader should catch.** Bolding everything marks nothing.
- A paragraph stays for an argument that runs in one line of thought; break it up when it lists, sequences or compares.
- **A paragraph that explains opens with a sentence that reads alone as its summary.** It is set as a heading or in bold, so a skimming reader catches it: "A role change clears only that user's entries.", not "Cache invalidation". The body continues from it without repeating it.

## Default heading format
**Headings follow this format unless a project's own rules set them.**

### Heading tiers by job
Each heading tier has one job, and a heading's tier is chosen by its job.

| Tier        | Markdown        | Tells the reader         | Worded as                          | Example                                               |
| ----------- | --------------- | ------------------------ | ---------------------------------- | ----------------------------------------------------- |
| 2           | `##`            | Where to find something  | A topic or category                | `## Invalidation`                                     |
| 3           | `###`           | What they are looking at | A descriptive or contextual phrase | `### When a user's role changes`                      |
| 4 and below | `####`, `#####` | The explanation itself   | A statement                        | `#### A role change clears only that user's entries.` |

```markdown
## Invalidation

### When a user's role changes

#### A role change clears only that user's entries.
The cache is keyed by user, so no other entry can be stale. Clearing everything would cost a
cold start for every session. The entries are rebuilt on that user's next request.

### Entry lifetime by role

| Role   | Lifetime |
| ------ | -------- |
| Admin  | 5 min    |
| Member | 1 hour   |
```

- **Tier 2 names; it never states.** It is the word or phrase a reader looks the section up by.
- **Tier 3 identifies; it never states.** It says which part or object follows, or under what condition: "When a user's role changes", "Entry lifetime by role". A bare category belongs at tier 2, a statement at tier 4.
- **Tier 4 and below carry the explanation.** Each is a statement, written in full with its period.
- **The tier follows the job, not the depth.** A statement directly under a tier 2 is still a tier 4, with no tier 3 between.

### Titles by object
A paragraph, list, table or diagram is an object, and an object's title says what it is.

| Object                 | Its title                                            | Required         |
| ---------------------- | ---------------------------------------------------- | ---------------- |
| Paragraph              | Its first sentence, set as a tier 4 or lower heading | When it explains |
| List, table or diagram | A tier 3 phrase, or a tier 4 or lower statement      | No               |

- **A paragraph is treated like any other object, except that its title is its first sentence,** written in full as the heading.
- **A title is worded as its tier requires.** At tier 3 it names the object; at tier 4 and below it states what the object shows.
- **Tier 4 by default.** A lower tier is for a paragraph that elaborates the one above it.
