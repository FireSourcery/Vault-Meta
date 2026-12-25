---
type: class
tags:
  - class
icon: layout-dashboard
version: "2.0"
baseFile: Meta/Bases/Area.base
base: "[[Meta/Bases/Area.base]]"
template: "[[Meta/Templates/Area.template.md]]"
newNotes:
  - name: Area
    folder: Areas
    template: Meta/Templates/Area.template.md
fieldsOrder:
  - status
  - parent
  - description
  - cover
  - domain
fields:
  - name: status
    id: a5s8t2
    type: Select
    options:
      sourceType: ValuesList
      valuesList:
        "1": active
        "2": dormant
        "3": archived
    path: ""
  - name: parent
    id: a4p7r2
    type: File
    options:
      baseFile: Meta/Bases/Area.base
      viewName: Table
    path: ""
  - name: description
    id: a3d9e6
    type: Input
    options: {}
    path: ""
  - name: cover
    id: a7c4v1
    type: File
    options: {}
    path: ""
  - name: domain
    id: a1m6n4
    type: MultiFile
    options: {}
    path: ""
---

# Area.class

An area note: the front page of a folder, for something ongoing that has no end. A [[Project.class|project]] has an end and may have a folder; a project names its area in `area`. Its template is [[Area.template|Area]].

## Guide
### When to Make One
- **For something ongoing that has a folder.** An area always has one.
- **A folder shows on the cards only once it has a front page:** an area note, a project coversheet or a module's Dashboard.

### Where One Lives
- **An area's note is its folder's folder note,** `<Folder>/<Folder>.md`, wherever the folder sits: `Module/Module.md`, or `Areas/House/House.md` for an area with no other home.
- **Two folders with the same name can't both have an area note,** because file names are unique.

## Fields
| Field | Holds |
|---|---|
| `status` | `active`; `dormant` for an area I'm not tending now; `archived` hides it from the Cards view |
| `parent` | The area this one sits under, wherever its folder is; empty for a top-level area |
| `description` | One line, shown on the area's card |
| `cover` | A picture for the area's card |

## Sections
The `##` headings every note of this type has, in this order, and what each holds. What they hold is specified here; the template carries the headings and, at most, hints in comments.

| Section | Holds |
|---|---|
| `## Links` | Shortcuts to what I open most. A dashboard can show this section alone with `![[<Area>#Links]]` |
| `## Sub-areas` | [[Area.explorer.base]]'s Sub-areas view: the areas whose `parent` names this one, wherever their folders sit. Each names only its parent, so the areas form a tree |
| `## Inside` | Its Inside view: the area and dashboard notes anywhere below the folder, as cards grouped by the subfolder they're in, so one click reaches a front page however deep it is. A sub-area already shown above is left out |
| `## Projects` | Its Projects view: the projects below the folder, and those elsewhere whose `area` names this one |
| `## Notes` | Anything else about the area |
| `## Log` | Dated entries. Claude may append here, and never rewrites the sections above |

## Formulas
What the type's Base and the trackers and explorers that list it compute. Each expression lives in its Base; this says what it gives.

| Formula | Base                                     | Gives                                                                                                                                                                                                                                                                                                                                                                                                          |
| ------- | ---------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `tier`  | [[Meta/Bases/Area.base\|Area]]           | How deep the area sits: one more than the number of area notes in the folders above it. `Acme/Acme.md` is tier 1, and an area note in `Acme/Website/` would be tier 2; `Areas/` is a plain folder, so its areas are tier 1. Groups **Cards**, filters **Top** to tier 1 (shown on [[Home]]), sorts **Table** and **Tree**. It follows the folders only: `parent` doesn't change it |
| `group` | [[Area.explorer.base\|Area.explorer]] | The first subfolder below the area note's folder, or `Here` for notes beside it. Groups **Inside**                                                                                                                                                                                                                                                                                                             |

> [!example]- Expressions, read from the Bases
> ```dataviewjs
> await dv.view("Meta/Classes/scripts/formula-expressions")
> ```

## Every area
![[Area.base]]

Fileclass ignores this text. How classes, templates and Bases fit together: [[Classes and Templates]].
