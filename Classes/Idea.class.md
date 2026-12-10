---
type: class
tags:
  - class
created_by: claude
icon: lightbulb
version: "2.0"
baseFile: Meta/Bases/Idea.base
extends: Project.class
excludes:
  - area
  - repo
  - due
newNotes:
  - name: Idea
    folder: Projects
    template: Meta/Templates/Idea.template.md
fieldsOrder:
  - effort
fields:
  - name: effort
    id: e6f2r9
    type: Select
    options:
      sourceType: ValuesList
      valuesList:
        "1": unsized
        "2": hours
        "3": days
        "4": weeks
        "5": months
        "6": years
    path: ""
---

# Idea.class

The fields of an idea: something I might make or do, not yet a project. Its template is [[Idea.template|Idea]]. It inherits `status` and `domain` from [[Project.class]] and drops `area`, `repo` and `due`, so an idea and a project share one `status` list and show on one board.

Its one field of its own is `effort`: the time the work itself would take, in steps of about ×10: `hours` (under a day), `days` (~1 day), `weeks` (~10 days), `months` (~100 days), `years` (~1000 days). A new idea starts at `unsized`, a real value rather than an empty one, so it has a column on the [[Ideas]] kanban and can be dragged to its size. Status says whether an idea matters now, and `effort` sorts the rest, so the **Ideas** view in [[Project.base]] shows the smallest first, with unsized ideas last.

## Every idea
![[Idea.base]]

Fileclass ignores this text. How classes and templates derive each other: [[Classes and Templates]].
