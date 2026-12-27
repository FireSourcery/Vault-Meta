---
type: class
tags:
  - class
created_by: claude
icon: book-open
version: "2.0"
baseFile: Meta/Bases/Wiki Guides.base
base: "[[Meta/Bases/Wiki Guides.base]]"
template: "[[Meta/Templates/Resource Guide.template.md]]"
newNotes:
  - name: Resource Guide
    folder: wiki/guides
    template: Meta/Templates/Resource Guide.template.md
fieldsOrder:
  - resource
  - domain
  - description
  - status
  - stale_after
  - updated
fields:
  - name: resource
    id: rg7res
    type: Input
    options: {}
    path: ""
  - name: domain
    id: rg2dom
    type: MultiFile
    options: {}
    path: ""
  - name: description
    id: rg4des
    type: Input
    options: {}
    path: ""
  - name: status
    id: rg5sta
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
    id: rg9sa1
    type: Input
    options: {}
    path: ""
  - name: updated
    id: rg3upd
    type: Date
    options: {}
    path: ""
---

# Resource Guide.class

A resource guide: the reference page for one **resource**, something that is used more than it is read, such as a table, an API, a file format, a tool's commands, a product's specification or a piece of equipment. It says what the resource is, how it is laid out and how to use it, fully enough to work from without opening the resource. Its `type` is `guide`, and its template is [[Resource Guide.template|Resource Guide]].

## Guide
### When to Make One
- **Make one for a resource that is worked from again and again,** where each use would otherwise mean opening the resource and finding the same part.
- **One page per resource.** A large resource gets a page for the whole and one for each part that is used on its own, such as each table of a database.
- **A guide is a manual, and a source page is a summary.** The test between the two, and between a guide and an entity page, is [[Knowledge Objects#Source or guide]].

### Where One Lives
- **In `wiki/guides/`.** A wiki gets the folder when it first holds a guide: propose it, as for any new folder.
- **Its file name is the resource's name,** unique across the vault, such as `Product List Columns`.

### Writing One
- **Lay the page out as the resource is laid out:** its parts in its own order, under its own names. A reader with the resource open finds each part in the same place.
- **Exact names and values, in code form:** `order_id`, `0x40`, `--dry-run`. Anything with fields goes in a table.
- **Complete for what it covers, and it says what it leaves out.** A guide to half of a resource names the other half.
- **Facts come from the resource itself,** each with its place there when the resource has places: a page, a section, a sheet. What another document says about the resource is cited as on a concept page, with a footnote to that document's source page.
- **No judgement.** Whether the resource is good, and how it compares with another, is an analysis.
- **Kept current.** When the resource changes, the page changes with it, and `updated` takes the day it was last checked against the resource.
- **What every knowledge object shares** is in [[Knowledge Objects]]: descriptions and status.

## Fields
| Field | Holds |
|---|---|
| `resource` | The resource the page describes: a link to its file in `raw/`, or its web address. |
| `description` | One line on what the resource is, for the wiki's index and Dashboard. |
| `status`, `stale_after` | Whether the page is ready to use, and when its content stops being current ([[Knowledge Objects#Status and freshness]]). |
| `updated` | The day the page was last checked against the resource. |

## Sections
Three parts, split by `---`, with no other `---` in the body. What each part is for: [[Knowledge Objects#Page layout]].

| Part | Section | Holds |
|---|---|---|
| Manual | *(top)* | The `[!note] In one sentence` callout: what the resource is and what it is for |
| | `## Overview` | What it is for, who uses it, and what the page covers and leaves out |
| | `## Structure` | Its parts, each under its own name: columns, fields, parameters, commands, registers |
| | `## Usage` | How to use it: the steps for each common task, with an example of each |
| Trailer | `## Connections` | The pages this one connects to, under `### Concepts` and `### Related Entities`. A heading whose list is empty may be removed |
| | `## Sources` | What the page draws on besides the resource, each with what it gives the page |
| Links | `## Links` | `![[Backlinks.tracker.base]]`: every note that links the page, sorted by type |

Footnote definitions come last, after the links part.

## Formulas
What the type's Base and the trackers that list it compute. Each expression lives in its Base; this says what it gives.

| Formula | Base | Gives |
|---|---|---|
| `days_since_update` | [[Domain.tracker.base\|Domain.tracker]] | Days since the file last changed |
| `wiki` | [[Meta/Bases/Wiki Guides.base\|Wiki Guides]] | The module the page belongs to: its path before `/wiki` |
| `picture` | [[Meta/Bases/Wiki Guides.base\|Wiki Guides]] | The card's picture: `cover`, else the picture of the first save that links to it |

> [!example]- Expressions, read from the Bases
> ```dataviewjs
> await dv.view("Meta/Classes/scripts/formula-expressions")
> ```

## Every resource guide
![[Wiki Guides.base]]

Fileclass ignores this text. How classes, templates and Bases fit together: [[Classes and Templates]].
