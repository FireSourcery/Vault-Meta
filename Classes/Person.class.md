---
type: class
tags:
  - class
icon: user
version: "2.0"
baseFile: Meta/Bases/Person.base
base: "[[Meta/Bases/Person.base]]"
template: "[[Meta/Templates/Person.template.md]]"
newNotes:
  - name: Person
    folder: People
    template: Meta/Templates/Person.template.md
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
fieldsOrder:
  - role
  - company
  - domain
  - updated
created_by: claude
---

# Person.class

A person note: one person I know. A person that a knowledge base is about is an entity instead ([[Entity.class]]). Its template is [[Person.template|Person]].

## Guide
### When to Make One
- **One note per person I know.**

### Writing One
- **Contact details stay in this note,** and are never compiled into the wiki.

## Sections
The `##` headings every note of this type has, in this order, and what each holds. What they hold is specified here; the template carries the headings and, at most, hints in comments.

| Section | Holds |
|---|---|
| `## Context` | How we know each other, and what we have in common |
| `## Contact` | Contact details. They stay in this note and are never compiled into the wiki |
| `## Notes` | Anything else |
| `## Log` | Dated entries. Claude may append here, and never rewrites the sections above |

## Formulas
What the type's Base and the trackers and explorers that list it compute. Each expression lives in its Base; this says what it gives.

| Formula | Base | Gives |
|---|---|---|
| `days_since_update` | [[Meta/Bases/Person.base\|Person]] | Days since the `updated` date; empty without one |

> [!example]- Expressions, read from the Bases
> ```dataviewjs
> await dv.view("Meta/Classes/scripts/formula-expressions")
> ```

## Every person
![[Person.base]]

Fileclass ignores this text. How classes and templates derive each other: [[Classes and Templates]].
