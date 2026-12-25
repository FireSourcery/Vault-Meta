---
type: class
tags:
  - class
created_by: claude
icon: shapes
version: "2.0"
baseFile: Meta/Bases/Wiki Entities.base
base: "[[Meta/Bases/Wiki Entities.base]]"
template: "[[Meta/Templates/Entity.template.md]]"
newNotes:
  - name: Entity
    folder: wiki/entities
    template: Meta/Templates/Entity.template.md
fieldsOrder:
  - domain
  - url
  - cover
  - description
  - status
  - stale_after
fields:
  - name: domain
    id: utxqso
    type: MultiFile
    options: {}
    path: ""
  - name: url
    id: y5kfse
    type: Input
    options: {}
    path: ""
  - name: cover
    id: vk3qv7
    type: File
    options: {}
    path: ""
  - name: description
    id: zc7y55
    type: Input
    options: {}
    path: ""
  - name: status
    id: en3st8
    type: Select
    options:
      sourceType: ValuesList
      valuesList:
        "1": draft
        "2": testing
        "3": stable
        "4": deprecated
    path: ""
  - name: stale_after
    id: en5sa1
    type: Input
    options: {}
    path: ""
---

# Entity.class

An entity page: one named thing there is only one of, such as a person, an organization, a place or an event. It says who or what the thing is. An idea that many things are cases of is a concept instead ([[Concept.class]]), and [[Knowledge Objects#Entity or concept]] tells the two apart. Its template is [[Entity.template|Entity]], and this one class covers every subtype. New pages go to the `entities/` folder of the wiki they belong to ([[Domain Folders]]).

## Subtypes
`type` says which kind of entity the page is about.

| `type` | A page about |
|---|---|
| `person` | A person, real or fictional |
| `organization` | People who act under one name: a company, a school, a team, a movement |
| `place` | Somewhere on a map: a city, a country, a venue, a fictional world |
| `event` | Something that happens at a time: a war, a championship, a festival, a holiday |
| `product` | Hardware, or another product |
| `tool` | Software, a language or a library |
| `channel` | Somewhere that publishes: a YouTube channel, a blog, a podcast, a newsletter |
| `entity` | A named thing none of the others fits: a law, an award, a program |

- **A named thing that fits no subtype takes `type: entity`.** It is still an entity, and never falls to `concepts/` for want of a subtype.
- **A subtype earns a `type` of its own when its pages share a field or a view,** as a place can say where it is and an event when it happens. Propose a new one instead of adding it.
- **A knowledge base's own subtypes,** such as a team's equipment sheets, are listed in its `SCHEMA.md`.

## Guide
### When to Make One
- **Make one when a page is mostly about the thing, or two or more pages refer to it.** Otherwise mention it in plain text.
- **One page per entity.** An entity never gets a focused page in each domain, as a concept may. Its other domains go in `domain`.

### Writing One
- **Each fact says what backs it:** a source the knowledge base holds, the thing itself, which `url` names, or who said it and when.
- **No visual layer.** A subtype that would gain from one, such as a timeline, is decided when it comes up.
- **A connection with no page of its own is plain text.**
- **A relation worked out by reasoning isn't a connection.** It goes in a synthesis that links both pages, and their links parts show it.
- **What every knowledge object shares** is in [[Knowledge Objects]]: how a page is split into parts, footnotes, descriptions and status.

## Fields
| Field | Holds |
|---|---|
| `url` | The thing's own address: a web address, or the file or page that is the thing. |
| `cover` | The page's picture, shown on its card. Empty until a picture is chosen for that subtype. |
| `description` | One line, under about 25 words, on who or what it is, for the index and the Dashboard. No contact details. |
| `status`, `stale_after` | Whether the page is ready to use, and when its content stops being current ([[Knowledge Objects#Status and freshness]]). |

## Sections
Three parts, split by `---`, with no other `---` in the body. What each part is for: [[Knowledge Objects#Page layout]].

| Part | Section | Holds |
|---|---|---|
| Facts | *(top)* | The `[!note] In one sentence` callout: who or what this is |
| | `## Overview` | The facts about it, each saying what backs it |
| | `## Saves` | Only on a page that saves name: `![[Save.tracker.base]]`, embedded once |
| Trailer | `## Connections` | The pages this one connects to, under `### Concepts` and `### Related Entities`. A heading whose list is empty may be removed |
| | `## Sources` | What the page draws on, each with what it gives the page |
| Links | `## Links` | `![[Backlinks.tracker.base]]`: every note that links the page, sorted by type |

Footnote definitions come last, after the links part.

## Formulas
What the type's Base and the trackers and explorers that list it compute. Each expression lives in its Base; this says what it gives.

| Formula             | Base                                                                                                         | Gives                                                                                   |
| ------------------- | ------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------- |
| `days_since_update` | [[Meta/Bases/Wiki Entities.base\|Wiki Entities]], [[Domain.tracker.base\|Domain.tracker]]             | Days since the file last changed                                                        |
| `wiki`              | [[Meta/Bases/Wiki Entities.base\|Wiki Entities]], [[Meta/Bases/Wikis.base\|Wikis]]                           | The module the page belongs to: its path before `/wiki`                                 |
| `picture`           | [[Meta/Bases/Wiki Entities.base\|Wiki Entities]], [[Wiki Entities.explorer.base\|Wiki Entities.explorer]] | The card's picture: `cover`, else the picture of the first save that links to it: its `cover`, or `thumbnail` on a page not migrated yet |

> [!example]- Expressions, read from the Bases
> ```dataviewjs
> await dv.view("Meta/Classes/scripts/formula-expressions")
> ```

## Every entity
![[Wiki Entities.base]]

Fileclass ignores this text. How classes, templates and Bases fit together: [[Classes and Templates]].
