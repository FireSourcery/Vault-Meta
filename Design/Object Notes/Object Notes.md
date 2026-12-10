---
type: note
created: 2026-12-05
updated: 2026-12-09
status: draft
domain:
  - "[[AI.domain]]"
inputs:
  - "[[Classes and Templates]]"
  - "[[LLM Wiki]]"
tags:
  - vault-design
created_by: claude
---

# Object Notes

> [!abstract] Summary
> An object type in Meta is three files named alike: a **template** that makes a note, a **class** that holds the type's fields for the Fileclass plugin, which a note joins through its `fileClass` property, and a **Base** that lists every note of the type. Meta keeps two sets of objects with them: wiki pages, which Claude compiles from sources and which need a class only for entities, and records, such as meetings and accounts, where the class matters most. Fileclass covers the schema work inside Obsidian; agents still need the same jobs as commands that read the same class files. A checklist of what a full object notes system needs, and where Meta falls short, closes the page.

## What Meta offers: a template, a class and a Base
| Piece | File | Holds | Read by |
|---|---|---|---|
| **Template** | `Meta/Templates/<Name>.template.md` | An empty note of the type: its properties in order, and its body | Obsidian's Templates, Templater, Fileclass's new-note menu |
| **Class** | `Meta/Classes/<Name>.class.md` | The type's fields, each with a field type and options; the type's template, folder and Base | The Fileclass plugin |
| **Base** | `Meta/Bases/<Name>.base` | Every note of the type, in tables or cards | Obsidian's Bases |

```mermaid
flowchart LR
  T["Meeting.template.md"] -->|"makes"| N["A meeting note<br/>fileClass: Meeting.class"]
  N -->|"bound by fileClass"| C["Meeting.class.md"]
  C -.->|"newNotes"| T
  C -.->|"baseFile, embeds"| B["Meeting.base"]
  B -->|"lists by type"| N
```

- **The template makes the note.** It is an empty note of the type, its properties in order and a body to fill in. It works with any plugin that inserts templates, and with Fileclass turned off. It carries `fileClass` right after `type`, so every note made from it starts out bound to its class.
- **The class holds the schema.** Its frontmatter lists the type's fields, each with a name, one of Fileclass's 28 field types (text, select, date, number, links and more) and options such as a Select's values or `required`[^fc]. A note joins the class through one plain-text property, `fileClass: Meeting.class`. Bound notes get Fileclass's forms, typed field editing, validation columns, and migration when the class changes[^fc]. The class also names its template and new-note folder (`newNotes`) and its Base (`baseFile`).
- **The Base shows the notes.** It finds the type's notes by `type`, leaves templates out by their `.template` suffix, and shows the class's fields as columns, with views that group or filter by any field.

The three are named alike, so any one leads to the other two wherever Meta sits. The template's properties and the class's fields derive from each other ([[Classes and Templates]]), but the class frontmatter is the only copy of the field types and options. It holds no comments: Fileclass writes class frontmatter through Obsidian, which drops them, and it has no description option[^fc]. So the class note's body, which Fileclass ignores, carries what a person needs: a line on what the class covers, a Fields section that says only what a field means, and the Base embedded under `## Every <name>`, which makes the class note the type's index page. The Base owns the list itself, its views, filters and columns. `Class.template.md`, the template for class notes, sits in `Meta/Classes/`, so Fileclass reads it as a class named "Class.template"; its frontmatter stays empty, so that class can't make or bind notes.

## Two sets of objects
| | Wiki pages | Records |
|---|---|---|
| Types | Source, concept, entity, synthesis, analysis | Account, idea, meeting, person, project, todo list, zettel |
| A note is | A page about an idea or a named thing, compiled from sources | A record of one thing |
| Its shape | Prose with footnotes, in two layers | Properties first, a short body |
| Written by | Claude, from `raw/` | The owner, a form, an import |
| Template | Each type | Each type |
| Class | Entity only | Each type |
| Base | `Wiki <Category>.base`, by `type` inside `wiki/`, and the lenses a module embeds | `<Name>.base`, by `type` |
| Its rules | [[Wiki Pages]] | Its class |
| Grows by | Ingest | Creating, importing |
| Checked by | Lint (`/tidy`) | Validation against the class |
| Examples | Field-Oriented Control, Halting Problem | A meeting, an account, a person |

```mermaid
flowchart LR
  R["raw/ sources"] -->|"ingest"| W["Wiki pages"]
  F["Forms, imports"] -->|"create"| O["Records"]
  T["Templates"] -.->|"shape"| W
  T -.->|"shape"| O
  C["Classes"] -.->|"schema"| O
  C -.->|"schema"| E
  W --- E["Entity pages:<br/>wiki pages with a class"]
  B["Bases"] -.->|"views"| W
  B -.->|"views"| O
```

Every note system holds two kinds of note: pieces of writing, read from top to bottom, and records, where the properties are the point. Meta has object types for both, built from the same three files; they differ in who writes the notes and what a note is for. Karpathy's LLM Wiki compiles sources into prose pages that an agent keeps up ([[LLM Wiki]]). That suits knowledge, not records: a meeting isn't compiled from a source, and its value is in fields that can be sorted, filtered and checked. So the wiki set leans on its templates, its rules and its Bases, and needs a class only where its pages are records too: **entity pages**, wiki pages about named things, bound to [[Entity.class]] so that a person in the wiki stays apart from a person the owner knows ([[Person.class]]). Records lean on the class, since their fields are the point.

## The same class file, for people and for agents
| Job | In Obsidian (Fileclass) | For agents (Meta's plugin, to build) |
| -------- | ------------------------ | --------------------------------------------------------------------------------------------------- |
| Create | Forms, the new-note menu | `/new <type>`: the template, the class's folder, the name pattern |
| Validate | Validation columns | `/tidy` checks objects against their class: required fields, types, Select values |
| Migrate | "Save and migrate…" | `/migrate <type>`: a dry run, then the change |
| Export | | `/export-schema`: a class as JSON Schema, a Decap collection, an Astro schema or an ACF field group |
| Document | The class note | The class template, with its Fields section |

Fileclass is the most developed tool for this in Obsidian, and nothing here should replace it. What it doesn't cover is work without the app: an agent creating a meeting note, checking that every account has a sign-in method, or renaming a field across a hundred notes. Meta's plugin can add those as commands that read the same class files, so the class file stays the only schema. The likely first step is `/tidy` reading classes, since validation is where drift shows first. How a class maps onto a CMS's content type, and the ways to publish object notes: [[Object Notes and CMS Content Types]].

## Reference: what an object notes system needs
| # | Capability | What it means | Here now | Gap |
|---|---|---|---|---|
| 1 | Types | A list of the kinds of object | `Meta/Classes/`, 9 classes | |
| 2 | Schema | Fields, each with a type and options | Class frontmatter; Fileclass offers 28 field types[^fc] | |
| 3 | Constraints | Required fields, allowed values, formats | Fileclass checks `required`, Select lists and formats[^fc] | Not used yet |
| 4 | Binding | How a note says what it is | `fileClass`, plain text, beside `type` | Two properties for one fact |
| 5 | Creation | A new note's template, folder and name | Templates; `newNotes` | File-name patterns aren't written down |
| 6 | Identity | A handle that outlives a rename | Unique file names; renames update links | No id apart from the name |
| 7 | Relations | Typed links between objects | `File` and `MultiFile`; a File field can be limited to a Base's notes[^fc] | Not limited: `attendees` accepts any note |
| 8 | Inheritance | Shared fields | `extends`, `excludes` | |
| 9 | Views | Lists, boards, galleries | One Base per type | |
| 10 | Validation | Find notes that break the schema | Fileclass's validation columns | `/tidy` doesn't read classes |
| 11 | Migration | Apply a schema change to existing notes | Fileclass's "Save and migrate" and its schema log[^fc] | |
| 12 | Documentation | What each field means | The class note's Fields section | No field description in Fileclass |
| 13 | Interop | The schema outside Obsidian | Class frontmatter is plain YAML | No export ([[Object Notes and CMS Content Types]]) |
| 14 | Agents | Claude makes and checks objects | Claude can read class files | No commands |

An object notes system treats records as data. Of the capabilities in the table, two matter most once agents work in the vault: an identity that survives renames, and operations an agent can run without the app. Fileclass, a plugin by mdelobelle, and Meta's three files cover most of the rest; Fileclass also inherits fields with `extends` and `excludes`, and keeps a schema log when it migrates notes[^fc]. The gaps are in the corners:
- `type` and `fileClass` say the same thing twice.
- Constraints and limited relations exist but aren't used.
- `/tidy` doesn't read classes, nothing exports a schema, and agents have no commands of their own.

[^fc]: Fileclass 0.2.16, read in its plugin code on 2026-12-05: its field types, `options.required`, the "Matching files (base)" option for file fields, `extends` and `excludes`, migration and the schema log, frontmatter written through `processFrontMatter`, and every note in the class folder indexed as a class.
