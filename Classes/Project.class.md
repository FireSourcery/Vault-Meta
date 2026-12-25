---
type: class
tags:
  - class
created_by: claude
icon: folder-kanban
version: "2.0"
baseFile: Meta/Bases/Project.base
base: "[[Meta/Bases/Project.base]]"
template: "[[Meta/Templates/Project.template.md]]"
newNotes:
  - name: Project
    folder: Projects
    template: Meta/Templates/Project.template.md
fieldsOrder:
  - status
  - area
  - domain
  - repo
  - due
fields:
  - name: status
    id: s4t8w1
    type: Select
    options:
      sourceType: ValuesList
      valuesList:
        "1": idea
        "2": planning
        "3": active
        "4": on-hold
        "5": completed
        "6": dropped
        "7": archived
    path: ""
  - name: area
    id: a2r6e9
    type: File
    options:
      baseFile: Meta/Bases/Area.base
      viewName: Table
    path: ""
  - name: domain
    id: m7d3n5
    type: MultiFile
    options: {}
    path: ""
  - name: repo
    id: r9p1o4
    type: Input
    options: {}
    path: ""
  - name: due
    id: q5u2e8
    type: Date
    options: {}
    path: ""
---

# Project.class

A project note: the coversheet of an effort with a goal and an end. Its template is [[Project.template|Project]]. [[Idea.class]] inherits `status` and `domain` from it, so ideas and projects move through one lifecycle: `idea → planning → active → on-hold → completed`, or `dropped`, then `archived`.

## Guide
### When to Make One
- **A project note can serve as the project's coversheet:** one `type: project` note from the template, with its goal, status, links, next actions and `## Log`. It's the front page, it changes as the project does, and it puts the project on the Pipeline view below.

### Where One Lives
- **A big effort lives domain first, in one folder:** an Acme launch goes under `Acme/`, not split across `Projects/Acme`, `Coding/Acme` and `Graphics/Acme`. The folder holds the work, and a project note inside it is still useful as its coversheet: one place for the goal, the status and the log, which the folder alone doesn't give.
- **A coversheet sits with its work:**
  - A project with no folder of its own: `Projects/<Name>.md`.
  - A project with a folder of its own: inside that folder, named after the project, such as `Acme/Acme Website/Acme Website.md`.
- The Pipeline view of the Base below shows every coversheet by status, in any folder.

### Writing One
- **`area` links the [[Area.class|area]] the project belongs to,** chosen from [[Area.base]]. The project then shows on that area's page even when it sits in another folder.

## Sections
The `##` headings every note of this type has, in this order, and what each holds. What they hold is specified here; the template carries the headings and, at most, hints in comments.

| Section | Holds |
|---|---|
| `## Goal` | What "done" looks like |
| `## Why it matters` | Why the project is worth its time |
| `## Next actions` | The next steps, as a checklist. Open items show on [[Todo/Todo]] |
| `## Notes` | Working notes |
| `## Links` | The project's work: repositories, folders, notes |
| `## Log` | Dated entries. Claude may append here, and never rewrites the sections above |

## Formulas
What the type's Base and the trackers and explorers that list it compute. Each expression lives in its Base; this says what it gives.

| Formula | Base | Gives |
|---|---|---|
| `status_icon` | [[Meta/Bases/Project.base\|Project]] | An icon for `status`: 💡 idea, ⚪ planning, 🟢 active, ⏸️ on-hold, ✅ completed, ✖️ dropped, 📦 archived; also 🔴 blocked, 🟡 stalled, 💤 idle; ❔ anything else |
| `days_since_update` | [[Meta/Bases/Project.base\|Project]] | Days since the `updated` date; empty without one |
| `priority_rank` | [[Meta/Bases/Project.base\|Project]] | `priority` as a number to sort by: 1 high, 2 medium, 3 none, 4 low |
| `effort_rank` | [[Meta/Bases/Project.base\|Project]] | An idea's `effort` as a number to sort by ([[Idea.class]]) |
| `days_since_update` | [[Domain.tracker.base\|Domain.tracker]] | Days since the file last changed, in a domain hub's Projects view. Same name as the one above, different source |

> [!example]- Expressions, read from the Bases
> ```dataviewjs
> await dv.view("Meta/Classes/scripts/formula-expressions")
> ```

## Every project
![[Project.base]]

Fileclass ignores this text. How classes and templates derive each other: [[Classes and Templates]].
