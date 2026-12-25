---
type: doc
fileClass: Doc.class
created: 2026-12-05
updated: 2026-12-24
status: draft
domain:
  - "[[AI.domain]]"
inputs:
  - "[[Classes and Templates]]"
  - "[[LLM Wiki]]"
  - "[[LLM Wikis by Purpose]]"
  - "[[Knowledge Objects]]"
tags:
  - vault-design
created_by: claude
---

# Object Notes

> [!abstract] Summary
> An object type in Meta is three files named alike: a **template** that makes a note, a **class** that holds the type's fields for the Fileclass plugin, which a note joins through its `fileClass` property, and a **Base** that lists every note of the type. Wiki pages are object types like any other. Every wiki shares five: source, concept, entity, synthesis and analysis. A purpose adds its own where its pages carry fields worth sorting and checking, such as meetings and decisions in personal and team wikis. Fileclass covers the schema work inside Obsidian; agents still need the same jobs as commands that read the same class files. A checklist of what a full object notes system needs, and where Meta falls short, closes the page.

## What Meta offers: a template, a class and a Base
| Piece | File | Holds | Read by |
|---|---|---|---|
| **Template** | `Meta/Templates/<Name>.template.md` | An empty note of the type: its properties in order, and its body | Obsidian's Templates, Templater, Fileclass's new-note menu |
| **Class** | `Meta/Classes/<Name>.class.md`, or `Meta/Classes/Abstract/` for a general class others can extend | The type's fields, each with a field type and options; the type's template, folder and Base | The Fileclass plugin |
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

## Object types by wiki purpose
| Object type | Files in Meta | Knowledge | Personal | Team |
|---|---|---|---|---|
| ***Every wiki*** | | | | |
| Source | `Source Summary` template; `Source` class; `Wiki Sources` Base | An article, paper, book or transcript | A record: a bill, a lab result, a contract | A transcript, thread, ticket or spec |
| Concept | `Concept` template and class; `Wiki Concepts` Base | An idea, method or topic | A condition, plan or policy | A process or runbook; a segment or pricing rule |
| Entity | `Entity` template and class; `Wiki Entities` Base | A person, organization, tool, product or channel in the sources | A provider, employer or possession; an account, as the provider's page with a ledger | A product, its specs as properties; a customer, distributor or competitor; a person and their role |
| Synthesis | `Synthesis` template and class; `Wiki Synthesis` Base | An overview per domain | An overview per area, with a timeline | An overview per area |
| Analysis | `Analysis` template and class; `Wiki Analyses` Base | A comparison or an answer | A review, such as subscriptions or insurance | A comparison or a recommendation |
| ***Added by a purpose*** | | | | |
| Textbook chapter | `Textbook Chapter` template | A source page per chapter ([[Textbooks and Technical Sources]]) | — | — |
| Saved media | [[Media.class]], a parent class for every kind of media; `Media` Base, and a Base per collection | A source page per saved post or video | — | — |
| Meeting | `Meeting` template, class and Base | — | A meeting, in `wiki/meetings/` | A meeting: attendees, notes and follow-ups, in `wiki/meetings/` |
| Decision | `type: decision`; no template yet | — | A decision or a conflict record | A decision: what, why, who, when, and what it `replaces` |

Wiki pages use the same three files as every other object: a template makes the page, a Base lists it, and a class holds its fields where they matter. They differ only in how they arrive, compiled from `raw/` by ingest instead of made by hand, and in where their Bases look: the wiki-wide `Wiki <Category>` Bases find a type inside any `wiki/` folder, and each module's Dashboard embeds an explorer of them ([[Base Filters and Views]]).

- **Five types are shared.** Every purpose in [[LLM Wikis by Purpose]] compiles its sources into concepts, entities, an overview and analyses, so one set of templates and the rules in [[Knowledge Objects]] serve them all. What changes from one purpose to the next is what a page is about, as the columns show, not its type.
- **A purpose adds a type when its pages are records.** A meeting's value is its date, attendees and follow-ups; a decision's is when it was made and what it replaces. Those are the fields that get sorted, filtered and checked, so personal and team wikis give meetings and decisions types of their own. A knowledge wiki's pages are mostly prose, so it leans on templates and rules, and adds types only for kinds of source: textbook chapters and saved media.
- **The five shared types and Media have general classes, in `Meta/Classes/Abstract/`.** A purpose's own type can extend one and add its fields. That is where a class pays off most: a concept page alone gains little from one.

> [!question] The central wiki
> The Knowledge column fits a subject module (`Meta/Module Templates/Subject/`) as well as the central wiki, which gathers the subjects without a module of their own. The central wiki may be reworked, and its types with it.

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
| 1 | Types | A list of the kinds of object | `Meta/Classes/`, 18 classes, 6 of them in `Abstract/` | |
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
