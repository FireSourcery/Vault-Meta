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

An analysis: a page that breaks one thing down into its parts to see how it works, such as a comparison, a decision or an answer. A page that combines separate pieces is a synthesis instead ([[Synthesis.class]]). [[Knowledge Objects#Synthesis or analysis]] tells the two apart, and gives the rules that differ between them: what backs each claim, what the page may read, and how it treats disagreement. Its template is [[Analysis.template|Analysis]]. New pages go to the `analyses/` folder of the wiki they belong to.

## Guide
### When to Make One
- **To answer one question or break one thing down:** a comparison, a decision, a system, or sources applied to my work.

### Writing One
- **Name it after the question or comparison, in plain words.**
- **It is a dated snapshot.** A newer analysis replaces it instead of a rewrite: leave its text as it is, and add `> [!warning] Replaced by [[Newer analysis]] on YYYY-MM-DD` under the title.
- **What every knowledge object shares** is in [[Knowledge Objects]]: how a page is split into parts, the visual layer, footnotes, descriptions and status.

## Fields
| Field | Holds |
|---|---|
| `question` | The question it answers, in plain words. |
| `inputs` | Every page it read, the same list as its `## Inputs` section. |
| `cover` | The page's key figure, shown on its card: an SVG in the wiki's `figures/` folder. |
| `description` | One line on what the page is, for the wiki's index and Dashboard. |
| `status`, `stale_after` | Whether the page is ready to use, and when its content stops being current ([[Knowledge Objects#Status and freshness]]). |

## Sections
Two parts, split by one `---`. What each part is for: [[Knowledge Objects#Page layout]].

| Part | Section | Holds |
|---|---|---|
| Visual | *(top)* | The `[!abstract] Answer` callout: the question in `question`, answered in two or three sentences. Then the visual layer: the comparison, decision or reasoning, with its own claims marked as the sections below mark them |
| Prose | `## Inputs` | Every page it read, as links: the same list as `inputs` |
| | `## What the inputs say` | Stated: each claim with a footnote to its source and page |
| | `## What follows` | Inferred: the reasoning, each claim marked high, medium or low confidence |
| | `## Speculation` | Guesses worth testing, marked as guesses |
| | `## Open questions` | A `[!question]` callout |
| | `## Ready to promote` | Claims that are now sourced and could move into a concept page or the domain overview, once I sign off |

Footnote definitions come last.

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
