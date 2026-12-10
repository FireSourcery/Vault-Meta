---
type: index
created: "{{date:YYYY-MM-DD}}"
category:
tags:
  - wiki
description:
created_by: claude
---

%% Put this page anywhere and set `category` to the folder it lists in every wiki: sources, entities, concepts, synthesis or analyses. Name it `All <Category>` and fill in `description`. It's grouped by wiki (Shared, or the domain folder's name). Domain overviews sit at their wiki's root, not in a `synthesis/` folder, so "synthesis" finds only the shared ones. %%

```base
filters:
  and:
    - file.ext == "md"
    - file.inFolder("wiki/" + this.category) || file.path.contains("/wiki/" + this.category + "/")
    - '!file.inFolder("wiki/sources/Instagram") && !file.inFolder("wiki/sources/X") && !file.inFolder("wiki/sources/YouTube")'
formulas:
  wiki: if(file.path.startsWith("wiki/"), "Shared", file.path.split("/").slice(0, 1).join(""))
  picture: file.backlinks.map(value.asFile().properties.thumbnail).filter(value)[0]
properties:
  description:
    displayName: Description
  created:
    displayName: Added
  domain:
    displayName: Domains
  formula.wiki:
    displayName: Wiki
  formula.picture:
    displayName: Picture
views:
  - type: cards
    name: Gallery
    groupBy:
      property: formula.wiki
      direction: ASC
    order:
      - file.name
      - type
      - description
    sort:
      - property: file.name
        direction: ASC
    image: formula.picture
    imageFit: cover
    imageAspectRatio: 0.6
    cardSize: 220
  - type: table
    name: Table
    groupBy:
      property: formula.wiki
      direction: ASC
    order:
      - file.name
      - type
      - formula.wiki
      - description
      - domain
      - created
    sort:
      - property: file.name
        direction: ASC
  - type: cards
    name: Recently added
    limit: 60
    order:
      - file.name
      - formula.wiki
      - description
      - created
    sort:
      - property: created
        direction: DESC
      - property: file.name
        direction: ASC
    image: formula.picture
    imageFit: cover
    imageAspectRatio: 0.6
    cardSize: 220
  - type: table
    name: No description
    filters:
      and:
        - description.isEmpty()
    order:
      - file.name
      - formula.wiki
      - file.folder
```
