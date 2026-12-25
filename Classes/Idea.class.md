---
type: class
tags:
  - class
created_by: claude
icon: lightbulb
version: "2.0"
baseFile: Meta/Bases/Idea.base
base: "[[Meta/Bases/Idea.base]]"
template: "[[Meta/Templates/Idea.template.md]]"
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

An idea: something I might make or do, not yet a project. Its template is [[Idea.template|Idea]]. It inherits `status` and `domain` from [[Project.class]] and drops `area`, `repo` and `due`, so an idea and a project share one `status` list and show on one board.

## Guide
### When to Make One
- **For something to make or do that isn't a project yet.** A thought to work out, rather than a thing to do, belongs in a Thinking thread.

### Writing One
- **Name the note after the idea.**
- **A new idea starts at `effort: unsized`,** a real value rather than an empty one, so it has a column on the [[Ideas]] kanban and can be dragged to its size.

## Fields
| Field | Holds |
|---|---|
| `effort` | Its one field of its own: the time the work itself would take, in steps of about ×10: `hours` (under a day), `days` (~1 day), `weeks` (~10 days), `months` (~100 days), `years` (~1000 days). Status says whether an idea matters now, and `effort` sorts the rest, so the **Ideas** view in [[Project.base]] shows the smallest first, with unsized ideas last |

## Sections
The `##` headings every note of this type has, in this order, and what each holds. What they hold is specified here; the template carries the headings and, at most, hints in comments. Its own list replaces [[Project.class]]'s.

| Section | Holds |
|---|---|
| `## Pitch` | What it is, in a line or two |
| `## Why` | Why it's worth doing |
| `## Notes` | Added to as the idea grows. No checkboxes: they would show up in Todo |

## Formulas
What the type's Base and the trackers and explorers that list it compute. Each expression lives in its Base; this says what it gives.

| Formula | Base | Gives |
|---|---|---|
| `effort_rank` | [[Meta/Bases/Idea.base\|Idea]], [[Meta/Bases/Project.base\|Project]] | `effort` as a number to sort by: 1 hours, 2 days, 3 weeks, 4 months, 5 years, 9 unsized, so the smallest come first |
| `status_icon` | [[Meta/Bases/Project.base\|Project]] | An icon for `status`, shared with projects: 💡 idea, ⚪ planning, 🟢 active, ⏸️ on-hold, ✅ completed, ✖️ dropped, 📦 archived |

> [!example]- Expressions, read from the Bases
> ```dataviewjs
> await dv.view("Meta/Classes/scripts/formula-expressions")
> ```

## Every idea
![[Idea.base]]

Fileclass ignores this text. How classes and templates derive each other: [[Classes and Templates]].
