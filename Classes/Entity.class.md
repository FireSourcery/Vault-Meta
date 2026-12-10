---
type: class
tags:
  - class
created_by: claude
icon: shapes
version: "2.0"
baseFile: Meta/Bases/Entity.base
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

The fields of a wiki entity page: one named thing in the sources, such as a person, organization, tool, product or channel. `type` says which kind it is; this one class covers every kind, so a person in the wiki is bound to Entity.class and a person I know to [[Person.class]]. Its template is [[Entity.template|Entity]]. New pages go to the `entities/` folder of the wiki they belong to ([[Domain Folders]]).

## Every entity
![[Entity.base]]

Fileclass ignores this text. How classes, templates and Bases fit together: [[Classes and Templates]].
