---
type: class
tags:
  - class
created_by: claude
icon: microscope
version: "2.0"
baseFile: Meta/Bases/Wiki Analyses.base
base: "[[Meta/Bases/Wiki Analyses.base]]"
template: "[[Meta/Templates/Analysis.template.md]]"
newNotes:
  - name: Analysis
    folder: wiki/analyses
    template: Meta/Templates/Analysis.template.md
fieldsOrder:
  - domain
  - question
  - inputs
  - cover
  - description
  - status
  - stale_after
fields:
  - name: domain
    id: a7d2mn
    type: MultiFile
    options: {}
    path: ""
  - name: question
    id: q1s5tn
    type: Input
    options: {}
    path: ""
  - name: inputs
    id: n3p8ts
    type: MultiFile
    options: {}
    path: ""
  - name: cover
    id: v6c2rf
    type: File
    options: {}
    path: ""
  - name: description
    id: e9d4sp
    type: Input
    options: {}
    path: ""
  - name: status
    id: an1st5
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
    id: an7sa2
    type: Input
    options: {}
    path: ""
---

# Analysis.class

The fields of a wiki analysis: a page that breaks one thing down into its parts to see how it works, such as a comparison, a decision or an answer. It is a dated snapshot, replaced by a newer analysis rather than rewritten. A page that combines separate pieces is a synthesis instead ([[Synthesis.class]]); how to tell them apart: [[Wiki Pages#Synthesis or analysis]]. Its template is [[Analysis.template|Analysis]]. New pages go to the `analyses/` folder of the wiki they belong to.

## Fields
| Field | Holds |
|---|---|
| `question` | The question it answers, in plain words. |
| `inputs` | Every page it read, the same list as its `## Inputs` section. |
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
| `wiki` | [[Meta/Bases/Wiki Analyses.base\|Wiki Analyses]], [[Meta/Bases/Wikis.base\|Wikis]] | The module the page belongs to: its path before `/wiki` |
| `picture` | [[Meta/Bases/Wiki Analyses.base\|Wiki Analyses]], [[Wiki Analyses.explorer.base\|Wiki Analyses.explorer]] | The card's picture: `cover`, else the picture of the first save that links to it: its `cover`, or `thumbnail` on a page not migrated yet |

> [!example]- Expressions, read from the Bases
> ```dataviewjs
> await dv.view("Meta/Classes/scripts/formula-expressions")
> ```

## Every analysis
![[Wiki Analyses.base]]

Fileclass ignores this text. How classes, templates and Bases fit together: [[Classes and Templates]].
