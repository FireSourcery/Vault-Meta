---
type: class
tags:
  - class
created_by: claude
icon: user
version: "2.0"
baseFile: Meta/Bases/Person.base
newNotes:
  - name: Person
    folder: People
    template: Meta/Templates/Person.template.md
fieldsOrder:
  - role
  - company
  - domain
  - updated
fields:
  - name: role
    id: k3f9q2
    type: Input
    options: {}
    path: ""
  - name: company
    id: p7m1x4
    type: Input
    options: {}
    path: ""
  - name: domain
    id: d8r2v6
    type: MultiFile
    options: {}
    path: ""
  - name: updated
    id: u5n0c3
    type: Date
    options: {}
    path: ""
---

# Person.class

The fields of a person I know, in `People/`. Its template is [[Person.template|Person]]. Wiki entity pages about people aren't in this class.

## Every person
![[Person.base]]

Fileclass ignores this text. How classes and templates derive each other: [[Classes and Templates]].
