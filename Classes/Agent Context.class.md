---
type: class
tags:
  - class
created_by: claude
icon: bot
version: "2.0"
baseFile: Meta/Bases/Agent Context.base
base: "[[Meta/Bases/Agent Context.base]]"
template: "[[Meta/Templates/Agent Context.template.md]]"
newNotes:
  - name: Agent Context
    folder: Meta/Claude
    template: Meta/Templates/Agent Context.template.md
fieldsOrder:
  - description
  - updated
  - domain
fields:
  - name: description
    id: ac1ds3
    type: Input
    options: {}
    path: ""
  - name: updated
    id: ac2up6
    type: Date
    options: {}
    path: ""
  - name: domain
    id: ac3dm9
    type: MultiFile
    options: {}
    path: ""
---

# Agent Context.class

Agent context: a file the agent loads and follows as part of `CLAUDE.md`, such as the rule files in `Meta/Claude/`. The type is for reference and for the Base. Read for reference instead, a note is a [[Doc.class|doc]]. Its template is [[Agent Context.template|Agent Context]].

## Guide
### When to Make One
- **Only when I ask.** What makes a file binding is still its row in the "Read when the task comes up" table of `CLAUDE.md`, which routes to it by path, and not its `type`.

### Writing One
- **`description` says when to read the file:** the task in its row of `CLAUDE.md`'s table.

## Fields
| Field | Holds |
|---|---|
| `description` | When to read it: the task in its row of `CLAUDE.md`'s table. |
| `updated` | The date of the last revision. |

## Sections
An article, outside the sections trial: its headings follow its task.

## Formulas
What the type's Base and the trackers and explorers that list it compute. Each expression lives in its Base; this says what it gives.

No Base computes a formula for this type yet.

## Every agent context
![[Agent Context.base]]

Fileclass ignores this text. How classes, templates and Bases fit together: [[Classes and Templates]].
