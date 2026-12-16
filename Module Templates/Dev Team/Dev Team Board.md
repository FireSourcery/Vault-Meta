---
type: dashboard
created: 2026-12-05
tags:
  - kanban
created_by: claude
---

> [!info] Board: one card per issue or project
> **Cards:** every issue and project under `wiki/`, in the column of its `status`. Its work is the tasks under an Issue note's **Tasks**, or a Project note's **Next actions**; the Dev Team Dashboard lists the open ones. **Move a card:** drag it to another column, which sets its `status`. An Issue note starts at `open` and closes as `completed`, `not-planned` or `duplicate`.

```base
filters:
  and:
    - file.inFolder(this.file.folder + "/wiki")
    - file.ext == "md"
    - type == "project" || type == "issue"
    - not:
        - file.basename.endsWith(".template")
properties:
  note.status:
    displayName: Status
  note.description:
    displayName: Description
  note.repo:
    displayName: Repo
views:
  - type: kanban
    name: By status
    groupBy:
      property: status
      direction: ASC
    groupOrder:
      - open
      - planning
      - active
      - on-hold
      - completed
      - not-planned
      - duplicate
    order:
      - file.name
      - type
      - description
  - type: table
    name: Table
    order:
      - file.name
      - type
      - status
      - description
      - repo
      - due
      - file.mtime
    sort:
      - property: file.mtime
        direction: DESC
```
