---
type: class
tags:
  - class
created_by: claude
icon: file-text
version: "2.0"
baseFile: Meta/Bases/Wiki Sources.base
base: "[[Meta/Bases/Wiki Sources.base]]"
template: "[[Meta/Templates/Source Summary.template.md]]"
newNotes:
  - name: Source
    folder: wiki/sources
    template: Meta/Templates/Source Summary.template.md
fieldsOrder:
  - source
  - covers
  - source_url
  - source_author
  - published
  - domain
  - description
  - status
  - stale_after
fields:
  - name: source
    id: ptojxj
    type: File
    options: {}
    path: ""
  - name: covers
    id: xd8pbg
    type: Input
    options: {}
    path: ""
  - name: source_url
    id: kwetll
    type: Input
    options: {}
    path: ""
  - name: source_author
    id: 9oi5pa
    type: Input
    options: {}
    path: ""
  - name: published
    id: 4o1zt8
    type: Input
    options: {}
    path: ""
  - name: domain
    id: adm4cn
    type: MultiFile
    options: {}
    path: ""
  - name: description
    id: pxl2ry
    type: Input
    options: {}
    path: ""
  - name: status
    id: sr7st2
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
    id: sr9sa4
    type: Input
    options: {}
    path: ""
---

# Source.class

The fields of a wiki source page: the summary of one source, such as an article, a paper, a book, a transcript or a record. Its template is [[Source Summary.template|Source Summary]]. New pages go to the `sources/` folder of the wiki they belong to, at the same folder path as the raw file ([[Wiki Pages#Where source pages go]]).

[[Textbook Chapter.template|Textbook Chapter]] pages are sources too, with `book`, `chapter` and `pages` besides. They have no class of their own.

## Fields
| Field | Holds |
|---|---|
| `source` | A link to the raw file the page summarizes. |
| `covers` | Only on the cover page of an ingested folder: the folder's path, relative to `raw/`. |
| `source_url` | The original's web address. |
| `source_author` | Who made the source: a link to their entity page, or plain text for someone without one. |
| `published` | When it was published, as exactly as is known: `2021`, `2018-09` or a full date. It is text because a date field takes only full dates. |
| `description` | One line on what the page is, for the wiki's index and Dashboard. |
| `status`, `stale_after` | Whether the page is ready to use, and when its content stops being current ([[Wiki Pages#Status and freshness]]). |

## Sections
Wiki pages are outside the sections trial; [[Wiki Pages]] lays them out.

## Formulas
What the type's Base and the trackers and explorers that list it compute. Each expression lives in its Base; this says what it gives.

| Formula | Base | Gives |
|---|---|---|
| `days_since_update` | [[Domain.tracker.base\|Domain.tracker]] | Days since the file last changed |
| `wiki` | [[Meta/Bases/Wiki Sources.base\|Wiki Sources]], [[Meta/Bases/Wikis.base\|Wikis]] | The module the page belongs to: its path before `/wiki` |
| `picture` | [[Meta/Bases/Wiki Sources.base\|Wiki Sources]], [[Wiki Sources.explorer.base\|Wiki Sources.explorer]] | The card's picture: `cover`, else the picture of the first save that links to it: its `cover`, or `thumbnail` on a page not migrated yet |

> [!example]- Expressions, read from the Bases
> ```dataviewjs
> await dv.view("Meta/Classes/scripts/formula-expressions")
> ```

## Every source
![[Wiki Sources.base]]

Fileclass ignores this text. How classes, templates and Bases fit together: [[Classes and Templates]].
