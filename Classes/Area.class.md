---
type: class
tags:
  - class
created_by: claude
icon: layout-dashboard
version: "2.0"
baseFile: Meta/Bases/Area.base
newNotes:
  - name: Area
    folder: Areas
    template: Meta/Templates/Area.template.md
fieldsOrder:
  - status
  - tier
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
  - name: tier
    id: a9t3r5
    type: Number
    options:
      min: 1
      step: 1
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

The fields of an area: the front page of a folder, for something ongoing that has no end. An area always has a folder, and its note is that folder's folder note, `<Folder>/<Folder>.md`, wherever the folder sits: `Module/Module.md`, or `Areas/House/House.md` for an area with no other home. A [[Project.class|project]] has an end and may have a folder; a project names its area in `area`. Its template is [[Area.template|Area]].

Each area note shows, through [[Area Lens.base]]:
- **Sub-areas**: the areas whose `parent` names it, wherever their folders sit. Each names only its parent, so the areas form a tree.
- **Inside**: the area and dashboard notes anywhere below its folder, as cards grouped by the subfolder they're in, so one click reaches a front page however deep it is. A sub-area already shown above is left out.
- **Projects**: the projects below its folder, and those elsewhere whose `area` names it.

A folder shows on the cards only once it has a front page: an area note, a project coversheet or a module's Dashboard. Two folders with the same name can't both have an area note, because file names are unique.

## Fields
| Field | Holds |
|---|---|
| `status` | `active`; `dormant` for an area I'm not tending now; `archived` hides it from the Cards view |
| `tier` | How high the area sits: `1` for a top-level area, shown on [[Home]]; `2` for an area inside a tier-1 area's folder, and so on. [[Areas]] groups by it |
| `parent` | The area this one sits under; empty for a top-level area. Its `tier` is one more than its parent's |
| `description` | One line, shown on the area's card |
| `cover` | A picture for the area's card |

## Every area
![[Area.base]]

Fileclass ignores this text. How classes, templates and Bases fit together: [[Classes and Templates]].
