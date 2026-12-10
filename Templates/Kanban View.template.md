---
type: dashboard
created: "{{date:YYYY-MM-DD}}"
tags:
  - kanban
created_by: me
---

```base
filters:
  and:
    - file.inFolder(this.file.folder)
    - file.path != this.file.path
    - file.ext == "md"
properties:
  stage:
    displayName: Stage
  topic:
    displayName: Topic
  file.basename:
    displayName: Card
  file.folder:
    displayName: Folder
views:
  - type: kanban
    name: By stage
    filters:
      and:
        - file.hasProperty("stage")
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
      - topic
  - type: kanban
    name: By topic
    filters:
      and:
        - file.hasProperty("topic")
    groupBy:
      property: topic
      direction: ASC
    order:
      - file.basename
      - stage
  - type: kanban
    name: By folder
    groupBy:
      property: file.folder
      direction: ASC
    order:
      - file.basename
      - stage
  - type: table
    name: Table
    groupBy:
      property: file.folder
      direction: ASC
    order:
      - file.basename
      - stage
      - topic
      - file.mtime
  - type: table
    name: View

```
