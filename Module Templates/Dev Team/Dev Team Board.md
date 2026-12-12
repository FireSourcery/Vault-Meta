---
type: dashboard
created: 2026-12-05
tags:
  - kanban
created_by: claude
---

> [!info] One card per piece of work
> **Cards:** notes in this module with a `stage`, kept in `wiki/tasks/`, from `Meta/Templates/Task Card.template.md`, each with its `owner` and `from`, a link to where it came from. **Move:** drag a card to another column, which sets its `stage`.

```base
filters:
  and:
    - file.inFolder(this.file.folder)
    - file.path != this.file.path
    - file.ext == "md"
    - file.hasProperty("stage")
    - not:
        - file.basename.endsWith(".template")
properties:
  note.stage:
    displayName: Stage
  note.owner:
    displayName: Owner
  note.from:
    displayName: From
  file.basename:
    displayName: Card
views:
  - type: kanban
    name: Board
    groupBy:
      property: stage
      direction: ASC
    groupOrder:
      - Backlog
      - To Do
      - In Progress
      - Waiting
      - Done
    order:
      - file.basename
      - owner
      - from
  - type: kanban
    name: By owner
    groupBy:
      property: owner
      direction: ASC
    order:
      - file.basename
      - stage
  - type: table
    name: Table
    groupBy:
      property: stage
      direction: ASC
    order:
      - file.basename
      - stage
      - owner
      - from
      - file.mtime
```
