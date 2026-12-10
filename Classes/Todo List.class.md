---
type: class
tags:
  - class
created_by: claude
icon: list-checks
version: "2.0"
baseFile: Meta/Bases/Todo List.base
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

## Every todo list
![[Todo List.base]]

Fileclass ignores this text. How classes, templates and Bases fit together: [[Classes and Templates]].
