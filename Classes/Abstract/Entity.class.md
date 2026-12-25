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

The fields of a wiki entity page: one named thing there is only one of, such as a person, an organization, a place or an event. `type` says which kind it is, and this one class covers every kind. The kinds, and the test that tells an entity from a concept, are in [[Wiki Pages#Entity or concept]]. Its template is [[Entity.template|Entity]]. New pages go to the `entities/` folder of the wiki they belong to ([[Domain Folders]]).

## Fields
| Field | Holds |
|---|---|
| `url` | The entity's own web address. |
| `cover` | The page's picture, shown on its card. Empty until a picture is chosen for that kind of entity. |
| `description` | One line on what the page is, for the wiki's index and Dashboard. |
| `status`, `stale_after` | Whether the page is ready to use, and when its content stops being current ([[Wiki Pages#Status and freshness]]). |

## Sections
Wiki pages are outside the sections trial; [[Wiki Pages]] lays them out.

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
