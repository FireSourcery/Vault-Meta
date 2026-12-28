---
type: dashboard
created: 2026-12-27
tags: []
created_by: claude
---

One class per object type: the type's specification, with its fields for the Fileclass plugin and the guide for whoever writes a note of that type.

| Here | Holds |
| --- | --- |
| `<Name>.class.md` | One type's class, such as [[Person.class]]: its fields in the frontmatter, and its subtypes, guide, sections and formulas in the body |
| `Abstract/` | The general classes that others can extend: the knowledge objects, such as [[Concept.class]], and [[Media.class]] |
| `Class.template.md` | The empty class a new one is copied from |
| `scripts/` | `formula-expressions.js`, the Dataview view that shows each formula's expression under a class's `## Formulas` |
| `fileclass.log` | Fileclass's log of what happened to the classes, such as a Base that moved |

- **A class is paired by name with a template and a Base:** `Meta/Templates/<Name>.template.md`, an empty note of the type, and `Meta/Bases/<Name>.base`, every note of the type ([[Bases]]).
- **A class is also its type's index page:** it embeds the type's Base under `## Every <name>`.
- **Fileclass reads every note in this folder as a class,** this page included.

How classes are written: [[Classes and Templates]].
