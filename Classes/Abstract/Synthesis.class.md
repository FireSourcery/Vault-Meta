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

The fields of a wiki synthesis: a page that combines separate pieces or sources into a new, bigger picture, such as a domain's overview. A page that breaks one thing down is an analysis instead ([[Analysis.class]]); how to tell them apart: [[Wiki Pages#Synthesis or analysis]]. Its template is [[Synthesis.template|Synthesis]]. New pages go to the `synthesis/` folder of the wiki they belong to.

## Fields
| Field | Holds |
|---|---|
| `updated` | The day the page was last revised. A synthesis is kept current, so it changes at each ingest that touches a piece it combines. |
| `cover` | The page's key figure, shown on its card: an SVG in the wiki's `figures/` folder. |
| `description` | One line on what the page is, for the wiki's index and Dashboard. |
| `status`, `stale_after` | Whether the page is ready to use, and when its content stops being current ([[Wiki Pages#Status and freshness]]). |

## Sections
Wiki pages are outside the sections trial; [[Wiki Pages]] lays them out.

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
