---
type: class
tags:
  - class
created_by: claude
icon: brain
version: "2.0"
baseFile: Meta/Bases/Wiki Concepts.base
base: "[[Meta/Bases/Wiki Concepts.base]]"
template: "[[Meta/Templates/Concept.template.md]]"
newNotes:
  - name: Concept
    folder: wiki/concepts
    template: Meta/Templates/Concept.template.md
fieldsOrder:
  - domain
  - cover
  - description
  - status
  - stale_after
fields:
  - name: domain
    id: h3c8dm
    type: MultiFile
    options: {}
    path: ""
  - name: cover
    id: r5v1cv
    type: File
    options: {}
    path: ""
  - name: description
    id: t9d4sc
    type: Input
    options: {}
    path: ""
  - name: status
    id: cn2st6
    type: Select
    options:
      sourceType: ValuesList
      valuesList:
        "1": draft
        "2": testing
        "3": stable
        "4": deprecated
    path: ""
  - name: stale_after
    id: cn8sa3
    type: Input
    options: {}
    path: ""
---

# Concept.class

A concept page: one idea that many things are cases of, such as an idea, a method or a topic. It says what the idea means and how it works. A named thing there is only one of is an entity instead ([[Entity.class]]), and [[Knowledge Objects#Entity or concept]] tells the two apart. Its template is [[Concept.template|Concept]]. New pages go to the `concepts/` folder of the wiki they belong to ([[Domain Folders]]).

## Guide
### When to Make One
- **Only for an idea that deserves a page of its own.** Revise an existing page rather than making a second.

> [!trial] Since 2026-12-23 #trial
> **A concept may have a focused page in each domain,** holding what the idea means and how it's used there.
> - **When to make one:** when the two pages would change for different reasons, so a new source on one domain changes only that domain's page. Content that would have to be corrected on both goes on one page, and the other links it. A one-line definition may repeat.
> - **When not to:** an idea that reads the same in every domain stays one page, with each domain in its `domain` list. Entities stay one page each.
> - **Name:** its own name if it has one (`Motor Control State Machine`), else the idea with its domain in brackets (`Filtering (Motor)`). The plain name (`Filtering`) is for a general page on the idea itself, written once a source covers it.
> - **Links:** a new focused page links the existing pages on the same idea, under `### Related`. A comparison that needs explaining is a synthesis.
> - Focused pages aren't near-duplicates for `/tidy`, unless they repeat each other's content.
> - Pages written before the trial keep their names until I ask to align them.

### Writing One
- **A concept page links the entities it involves.**
- **A page with too little prose to picture,** such as a topic hub that lists saves, keeps only its callout above the first rule. Its card shows a save's thumbnail.
- **A concept that comes from a textbook** also carries `textbook`, and takes `### Built From`, with an optional `### Used By`, under Connections ([[Textbooks and Technical Sources#Concept page]]).
- **What every knowledge object shares** is in [[Knowledge Objects]]: how a page is split into parts, the visual layer, footnotes, descriptions and status.

## Fields
| Field | Holds |
|---|---|
| `cover` | The page's key figure, shown on its card: an SVG in the wiki's `figures/` folder. |
| `description` | One line on what the page is, for the wiki's index and Dashboard. |
| `status`, `stale_after` | Whether the page is ready to use, and when its content stops being current ([[Knowledge Objects#Status and freshness]]). |

## Sections
Four parts, split by `---`, with no other `---` in the body. What each part is for: [[Knowledge Objects#Page layout]].

| Part | Section | Holds |
|---|---|---|
| Visual | *(top)* | The `[!note] In one sentence` callout, then the visual layer: the page's content, each idea in the simplest form that holds its shape |
| Prose | `## Explanation` | The full explanation, complete on its own, with a footnote on every claim |
| | `## Saves` | Only on a page that saves name: `![[Save.tracker.base]]`, embedded once |
| Trailer | `## Connections` | The pages this one connects to, under `### Related`, `### Contrasts With` and `### People`. A heading whose list is empty may be removed |
| | `## Sources` | What the page draws on, each with what it gives the page |
| Links | `## Links` | `![[Backlinks.tracker.base]]`: every note that links the page, sorted by type |

Footnote definitions come last, after the links part.

## Formulas
What the type's Base and the trackers and explorers that list it compute. Each expression lives in its Base; this says what it gives.

| Formula | Base | Gives |
|---|---|---|
| `days_since_update` | [[Domain.tracker.base\|Domain.tracker]] | Days since the file last changed |
| `wiki` | [[Meta/Bases/Wiki Concepts.base\|Wiki Concepts]], [[Meta/Bases/Wikis.base\|Wikis]] | The module the page belongs to: its path before `/wiki` |
| `picture` | [[Meta/Bases/Wiki Concepts.base\|Wiki Concepts]], [[Wiki Concepts.explorer.base\|Wiki Concepts.explorer]] | The card's picture: `cover`, else the picture of the first save that links to it: its `cover`, or `thumbnail` on a page not migrated yet |

> [!example]- Expressions, read from the Bases
> ```dataviewjs
> await dv.view("Meta/Classes/scripts/formula-expressions")
> ```

## Every concept
![[Wiki Concepts.base]]

Fileclass ignores this text. How classes, templates and Bases fit together: [[Classes and Templates]].
