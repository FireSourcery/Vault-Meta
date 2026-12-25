---
type: class
tags:
  - class
created_by: claude
icon: compass
version: "2.0"
baseFile: Meta/Bases/Principle.base
base: "[[Meta/Bases/Principle.base]]"
template: "[[Meta/Templates/Principle.template.md]]"
newNotes:
  - name: Principle
    folder: Vault/Principles
    template: Meta/Templates/Principle.template.md
fieldsOrder:
  - description
  - author
  - year
  - domain
fields:
  - name: description
    id: pr1ds4
    type: Input
    options: {}
    path: ""
  - name: author
    id: pr2au7
    type: Multi
    options: {}
    path: ""
  - name: year
    id: pr3yr2
    type: Number
    options: {}
    path: ""
  - name: domain
    id: pr4dm9
    type: MultiFile
    options: {}
    path: ""
---

# Principle.class

A principle: one named design principle, such as the Single Responsibility Principle, with where it comes from and where this vault applies it. Its template is [[Principle.template|Principle]].

## Guide
### When to Make One
- **For a principle that is general and published.** A decision note logs one choice about this vault, and a rule says what to do.

### Where One Lives
- **In `Vault/Principles/`,** for now.

### Writing One
- **Rules may link a principle for why, never for what to do.**

## Fields
| Field | Holds |
|---|---|
| `description` | The principle in one line, as its Statement section gives it. The Base shows it as Statement. |
| `author` | Who named or published it, as plain text. |
| `year` | The year it was first published under this name. |

## Sections
The `##` headings every note of this type has, in this order, and what each holds. What they hold is specified here; the template carries the headings and, at most, hints in comments. The first four follow the principle template of the TOGAF Standard (Name, Statement, Rationale, Implications), with the name as the file name.

| Section | Holds |
|---|---|
| `## Statement` | The principle in its author's words, quoted and cited, then in plain words if the quote needs them |
| `## Rationale` | Why it holds: the problem it prevents, and what following it costs |
| `## Implications` | What following it asks for, then where this vault applies it, linking the rules that do |
| `## Related` | Principles it builds on, overlaps or pulls against, one bullet each saying how |
| `## Sources` | Where it is published: author, title, year, and a link where there is one |

## Formulas
What the type's Base and the trackers and explorers that list it compute. Each expression lives in its Base; this says what it gives.

No Base computes a formula for this type yet.

## Every principle
![[Principle.base]]

Fileclass ignores this text. How classes, templates and Bases fit together: [[Classes and Templates]].
