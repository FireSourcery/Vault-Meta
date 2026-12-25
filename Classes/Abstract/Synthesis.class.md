---
type: class
tags:
  - class
created_by: claude
icon: combine
version: "2.0"
baseFile: Meta/Bases/Wiki Synthesis.base
base: "[[Meta/Bases/Wiki Synthesis.base]]"
template: "[[Meta/Templates/Synthesis.template.md]]"
newNotes:
  - name: Synthesis
    folder: wiki/synthesis
    template: Meta/Templates/Synthesis.template.md
fieldsOrder:
  - updated
  - domain
  - cover
  - description
  - status
  - stale_after
fields:
  - name: updated
    id: u2p7dt
    type: Date
    options: {}
    path: ""
  - name: domain
    id: s6d1mn
    type: MultiFile
    options: {}
    path: ""
  - name: cover
    id: c4v9rs
    type: File
    options: {}
    path: ""
  - name: description
    id: d8s3cr
    type: Input
    options: {}
    path: ""
  - name: status
    id: sy4st1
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
    id: sy6sa9
    type: Input
    options: {}
    path: ""
---

# Synthesis.class

A synthesis: a page that combines separate pieces or sources into a new, bigger picture, such as a domain's overview. A page that breaks one thing down is an analysis instead ([[Analysis.class]]). [[Knowledge Objects#Synthesis or analysis]] tells the two apart, and gives the rules that differ between them: what backs each claim, what the page may read, and how it treats disagreement. Its template is [[Synthesis.template|Synthesis]].

## Guide
### When to Make One
- **To combine separate pieces or sources into one picture,** within one domain or module or across several. A domain's overview is one.

### Where One Lives
- **One within a domain goes in that domain's wiki,** in its `synthesis/` folder.
- **One that spans domains or modules goes in the general-knowledge module's `wiki/synthesis/`.**
- **A domain's overview,** `<Domain> overview.md`, sits in the domain folder's `wiki/`, or in `wiki/synthesis/` for a domain without a folder, and is linked from the domain's hub.

### Writing One
- **Name it after the picture it draws, in plain words.**
- **It is kept current.** Update the page, and `updated`, at each ingest that touches a piece it combines.
- **What every knowledge object shares** is in [[Knowledge Objects]]: how a page is split into parts, the visual layer, footnotes, descriptions and status.

## Fields
| Field | Holds |
|---|---|
| `updated` | The day the page was last revised. A synthesis is kept current, so it changes at each ingest that touches a piece it combines. |
| `cover` | The page's key figure, shown on its card: an SVG in the wiki's `figures/` folder. |
| `description` | One line on what the page is, for the wiki's index and Dashboard. |
| `status`, `stale_after` | Whether the page is ready to use, and when its content stops being current ([[Knowledge Objects#Status and freshness]]). |

## Sections
Three parts, split by `---`, with no other `---` in the body. What each part is for: [[Knowledge Objects#Page layout]].

| Part | Section | Holds |
|---|---|---|
| Visual | *(top)* | The `[!abstract] The picture in one paragraph` callout, then the visual layer: a map of the picture, such as its pieces and how they join |
| Prose | `## Overview` | The pieces and how they fit together: a footnote after every claim from a source, and the joining claims marked inferred or speculation |
| | `## Key concepts`, `## Key entities` | The pages the picture rests on |
| | `## Where sources agree` | Claims that two or more independent sources support, each with its citations |
| | `## Where sources disagree` | Both sides, each cited, in a `[!question]` callout. Never settled here |
| | `## Gaps` | Questions the picture raises that no source answers, and dated claims that may no longer hold |
| | `## Related analyses` | Analyses that build on it or break one of its pieces down. Context only, never evidence |
| Trailer | `## Sources` | Each page it draws on, with what it gives the picture |

Footnote definitions come last.

## Formulas
What the type's Base and the trackers and explorers that list it compute. Each expression lives in its Base; this says what it gives.

| Formula | Base | Gives |
|---|---|---|
| `days_since_update` | [[Domain.tracker.base\|Domain.tracker]] | Days since the file last changed |
| `wiki` | [[Meta/Bases/Wiki Synthesis.base\|Wiki Synthesis]], [[Meta/Bases/Wikis.base\|Wikis]] | The module the page belongs to: its path before `/wiki` |
| `picture` | [[Meta/Bases/Wiki Synthesis.base\|Wiki Synthesis]], [[Wiki Synthesis.explorer.base\|Wiki Synthesis.explorer]] | The card's picture: `cover`, else the picture of the first save that links to it: its `cover`, or `thumbnail` on a page not migrated yet |

> [!example]- Expressions, read from the Bases
> ```dataviewjs
> await dv.view("Meta/Classes/scripts/formula-expressions")
> ```

## Every synthesis
![[Wiki Synthesis.base]]

Fileclass ignores this text. How classes, templates and Bases fit together: [[Classes and Templates]].
