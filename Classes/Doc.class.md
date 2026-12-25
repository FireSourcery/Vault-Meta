---
type: class
tags:
  - class
created_by: claude
icon: book-open
version: "2.0"
baseFile: Meta/Bases/Doc.base
base: "[[Meta/Bases/Doc.base]]"
template: "[[Meta/Templates/Doc.template.md]]"
newNotes:
  - name: Doc
    folder: Meta/Docs
    template: Meta/Templates/Doc.template.md
fieldsOrder:
  - description
  - status
  - updated
  - domain
  - inputs
fields:
  - name: description
    id: dc1ds5
    type: Input
    options: {}
    path: ""
  - name: status
    id: dc2st7
    type: Select
    options:
      sourceType: ValuesList
      valuesList:
        "1": draft
        "2": testing
        "3": stable
        "4": active
        "5": done
        "6": deprecated
    path: ""
  - name: updated
    id: dc3up4
    type: Date
    options: {}
    path: ""
  - name: domain
    id: dc4dm8
    type: MultiFile
    options: {}
    path: ""
  - name: inputs
    id: dc5in2
    type: MultiFile
    options: {}
    path: ""
---

# Doc.class

A doc: a note that explains how part of the vault works and why, read for reference and never followed as a rule. Its template is [[Doc.template|Doc]].

## Guide
### When to Make One
- **To explain how part of the vault works and why.** A doc differs from [[Agent Context.class|agent context]], which the agent follows, and from decision notes, which log one decision each.

### Where One Lives
- **In a `Docs/` folder,** such as `Meta/Docs/`, published with Meta, or a vault's own.

### Writing One
- **It opens with a one-line summary and a quick reference,** what a reader looks up most, then one section per topic, each opening with its densest form.
- **It states the design as it stands.** Dated facts go in the project that produced them.

## Fields
| Field | Holds |
|---|---|
| `description` | One line saying what the doc explains, shown in the Base. |
| `updated` | The date of the last revision, since a doc states the design as it stands. |
| `inputs` | The notes it draws on: rules, other docs, sources. |

## Sections
An article, outside the sections trial: its headings follow its topics, as Writing One says.

## Formulas
What the type's Base and the trackers and explorers that list it compute. Each expression lives in its Base; this says what it gives.

No Base computes a formula for this type yet.

## Every doc
![[Doc.base]]

Fileclass ignores this text. How classes, templates and Bases fit together: [[Classes and Templates]].
