---
type: class
tags:
  - class
created_by: claude
icon: shapes
version: "2.0"
baseFile: Meta/Bases/Entity.base
base: "[[Meta/Bases/Entity.base]]"
template: "[[Meta/Templates/Entity.template.md]]"
newNotes:
  - name: Entity
    folder: wiki/entities
    template: Meta/Templates/Entity.template.md
fieldsOrder:
  - domain
  - url
  - sources
  - related
  - cover
  - description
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
  - name: sources
    id: ec8q42
    type: MultiFile
    options: {}
    path: ""
  - name: related
    id: rq8tto
    type: MultiFile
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
---

# Entity.class

The fields of a wiki entity page: one named thing in the sources, such as a person, organization, tool, product or channel. `type` says which kind it is; this one class covers every kind. Its template is [[Entity.template|Entity]]. New pages go to the `entities/` folder of the wiki they belong to ([[Domain Folders]]).

## Sections
Wiki pages are outside the sections trial; [[Wiki Pages]] lays them out.

## Formulas
What the type's Base and the lenses that list it compute. Each expression lives in its Base; this says what it gives.

| Formula             | Base                                                                                                         | Gives                                                                                   |
| ------------------- | ------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------- |
| `days_since_update` | [[Meta/Bases/Entity.base\|Entity]], [[Meta/Domains/Domain Lens.base\|Domain Lens]]                           | Days since the file last changed                                                        |
| `wiki`              | [[Meta/Bases/Wiki Entities.base\|Wiki Entities]], [[Meta/Bases/Wikis.base\|Wikis]]                           | The module the page belongs to: its path before `/wiki`                                 |
| `picture`           | [[Meta/Bases/Wiki Entities.base\|Wiki Entities]], [[Meta/Bases/Wiki Entities Lens.base\|Wiki Entities Lens]] | The card's picture: `cover`, else the first `thumbnail` among the notes that link to it |

> [!example]- Expressions, read from the Bases
> ```dataviewjs
> await dv.view("Meta/Classes/scripts/formula-expressions")
> ```

## Every entity
![[Entity.base]]

Fileclass ignores this text. How classes, templates and Bases fit together: [[Classes and Templates]].
