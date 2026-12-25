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

The fields of a wiki concept page: one idea that many things are cases of, such as an idea, a method or a topic, compiled from the sources that cover it. A named thing there is only one of is an entity instead ([[Entity.class]]); the test is in [[Wiki Pages#Entity or concept]]. Its template is [[Concept.template|Concept]]. New pages go to the `concepts/` folder of the wiki they belong to ([[Domain Folders]]).

A concept that comes from a textbook also carries `textbook` ([[Textbooks and Technical Sources#Concept page]]).

## Fields
| Field | Holds |
|---|---|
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
| `wiki` | [[Meta/Bases/Wiki Concepts.base\|Wiki Concepts]], [[Meta/Bases/Wikis.base\|Wikis]] | The module the page belongs to: its path before `/wiki` |
| `picture` | [[Meta/Bases/Wiki Concepts.base\|Wiki Concepts]], [[Wiki Concepts.explorer.base\|Wiki Concepts.explorer]] | The card's picture: `cover`, else the picture of the first save that links to it: its `cover`, or `thumbnail` on a page not migrated yet |

> [!example]- Expressions, read from the Bases
> ```dataviewjs
> await dv.view("Meta/Classes/scripts/formula-expressions")
> ```

## Every concept
![[Wiki Concepts.base]]

Fileclass ignores this text. How classes, templates and Bases fit together: [[Classes and Templates]].
