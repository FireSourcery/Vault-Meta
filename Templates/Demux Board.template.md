---
type: dashboard
created: "{{date:YYYY-MM-DD}}"
tags:
  - kanban
created_by: me
---

> [!info] Demux: one source → many routes
> **Cards:** every note in this folder. **Decide:** drag a card into a route column. **Then:** whoever owns that route acts on it.
> **Set up:** rename the routes in `groupOrder` and in the **Route A board** view's filter. That view is a chained board: it takes the cards routed to Route A and tracks them by `stage`.

```base
filters:
  and:
    - file.inFolder(this.file.folder)
    - file.path != this.file.path
    - file.ext == "md"
properties:
  route:
    displayName: Route
  stage:
    displayName: Stage
  file.basename:
    displayName: Card
views:
  - type: kanban
    name: Route
    groupBy:
      property: route
      direction: ASC
    groupOrder:
      - null
      - Route A
      - Route B
      - Route C
      - Discard
    order:
      - file.basename
      - file.ctime
  - type: kanban
    name: Route A board
    filters:
      and:
        - route == "Route A"
    groupBy:
      property: stage
      direction: ASC
    groupOrder:
      - null
      - Doing
      - Waiting
      - Done
    order:
      - file.basename
  - type: table
    name: Table
    groupBy:
      property: route
      direction: ASC
    order:
      - file.basename
      - route
      - stage
      - file.ctime
```
