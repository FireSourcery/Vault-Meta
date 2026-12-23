---
type: class
tags:
  - class
created_by: claude
icon: list-checks
version: "2.0"
baseFile: Meta/Bases/Todo List.base
base: "[[Meta/Bases/Todo List.base]]"
template: "[[Meta/Templates/Todo List.template.md]]"
newNotes:
  - name: Todo List
    folder: Todo
    template: Meta/Templates/Todo List.template.md
fieldsOrder:
  - focused
  - priority
fields:
  - name: focused
    id: 3tbtvq
    type: Boolean
    options: {}
    path: ""
  - name: priority
    id: 7sxoik
    type: Number
    options: {}
    path: ""
---

# Todo List.class

The fields of a to-do list in `Todo/`: one line per item. `focused` puts a list's open items on [[Todo/Todo]], and `priority` orders the lists there. Kanban boards are `type: todo` too, but they aren't in this class or its Base. Its template is [[Todo List.template|Todo List]].

## Sections
No `##` headings: the body is the list itself, one line per item.

## Formulas
What the type's Base and the trackers and explorers that list it compute. Each expression lives in its Base; this says what it gives.

| Formula | Base | Gives |
|---|---|---|
| `updated` | [[Meta/Bases/Kanban Boards.base\|Kanban Boards]] | When a board last changed, as relative time ("3 days ago"). That Base lists every Kanban board, a todo list or not |

> [!example]- Expressions, read from the Bases
> ```dataviewjs
> await dv.view("Meta/Classes/scripts/formula-expressions")
> ```

## Every todo list
![[Todo List.base]]

Fileclass ignores this text. How classes, templates and Bases fit together: [[Classes and Templates]].
