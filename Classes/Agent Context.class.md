---
type: class
tags:
  - class
created_by: claude
icon: bot
version: "2.0"
baseFile: Meta/Bases/Agent Context.base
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

The fields of agent context: a file the agent loads and follows as part of `CLAUDE.md`, such as the rule files in `Meta/Claude/`. The type is for reference and for the Base. What makes a file binding is still its row in the "Read when the task comes up" table of `CLAUDE.md`, which routes to it by path. Read for reference instead, a note is a [[Doc.class|doc]]. Its template is [[Agent Context.template|Agent Context]].

## Fields
| Field | Holds |
|---|---|
| `description` | When to read it: the task in its row of `CLAUDE.md`'s table. |
| `updated` | The date of the last revision. |

## Every agent context
![[Agent Context.base]]

Fileclass ignores this text. How classes, templates and Bases fit together: [[Classes and Templates]].
