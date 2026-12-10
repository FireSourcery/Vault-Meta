---
type: dashboard
created: "{{date:YYYY-MM-DD}}"
tags:
  - kanban
created_by: me
---

> [!info] Mux: many sources → one queue
> **Cards:** notes in the source folders that have a `queue` property. An empty `queue:` is enough to join. **Decide:** drag a card into Now, Next or Later. **By source** shows where each card came from.
> **Set up:** list your source folders under `or:` and rename the queue columns in `groupOrder`.

```base
filters:
  and:
    - file.hasProperty("queue")
    - file.path != this.file.path
    - file.ext == "md"
    - or:
        - file.inFolder("Projects")
        - file.inFolder("Areas")
        - file.inFolder("Inbox")
    - not:
        - file.basename.endsWith(".template")
        - file.inFolder(".trash")
properties:
  queue:
    displayName: Queue
  file.basename:
    displayName: Card
  file.folder:
    displayName: Source
views:
  - type: kanban
    name: Queue
    groupBy:
      property: queue
      direction: ASC
    groupOrder:
      - null
      - Now
      - Next
      - Later
      - Done
    order:
      - file.basename
      - file.folder
  - type: table
    name: By source
    groupBy:
      property: file.folder
      direction: ASC
    order:
      - file.basename
      - queue
      - file.mtime
```
