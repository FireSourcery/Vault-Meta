---
type: agent-context
fileClass: Agent Context.class
created: 2026-11-28
domain:
  - "[[AI.domain]]"
description: "Writing or editing a class or a template, or a note's fileClass"
tags: []
created_by: claude
---

# Classes and Templates

An **object type** is one kind of note made of properties: a person, a project, a meeting, an account. Each object type is three files, paired by name. The class and the template both hold its schema and can be derived from each other; the Base shows every note of the type. Templates still work with Fileclass off.

| File | Holds |
|---|---|
| `Meta/Templates/<Name>.template.md` | An empty note of the type: its properties in order, and its body |
| `Meta/Classes/<Name>.class.md` | The type's fields, for the Fileclass plugin, and a page that shows the type's Base |
| `Meta/Bases/<Name>.base` | A table of every note of the type |

| Object types now | Class in |
|---|---|
| Account, Agent Context, Area, Doc, Idea, Issue, Meeting, Person, Principle, Project, Todo List, Zettel | `Meta/Classes/` |
| Source, Resource Guide, Entity, Concept, Synthesis, Analysis: the knowledge objects ([[Knowledge Objects]]) | `Meta/Classes/Abstract/` |
| [[Media.class\|Media]]: a parent with no notes of its own; each kind of media gets a child class with its own template and Base, and `Media.base` lists every kind together | `Meta/Classes/Abstract/` |

The wiki's page types pair by other names in two places: Source's template is `Source Summary.template.md`, and each one's Base is its wiki-wide one, such as `Wiki Sources.base`, so no second Base repeats it.

## Templates
- Every template is named `<Name>.template.md`, object type or not (`Daily Note.template.md`, `Weekly Review.template.md`). The suffix marks a template wherever it sits, so a Base or `/tidy` can leave templates out by name rather than by folder. The one exception is an explorer's page, `Meta/Explorers/<Name>.explorer.md`, which sits beside its Base ([[Base Filters and Views]]).
- Templater templates take a name that says what they do (`Meeting Wizard.template.md`), so they don't share a name with the plain template.
- Rename a template through Obsidian, so links and Notebook Navigator's folder templates follow. Text paths, and the core Daily notes setting, don't follow.

## Classes
- Each class is one Markdown note in `Meta/Classes/`, named `<Name>.class.md`. Classes for domain-folder notes live there too, because Fileclass reads a single folder and its subfolders.
- **`Meta/Classes/Abstract/` holds the general classes,** the ones more specific classes can extend. They are like base classes in programming, so notes can also bind to them directly. The folder is named Abstract because Base already means an Obsidian Base.
- **A class's name is its path under `Meta/Classes/`, without `.md`:** `Meta/Classes/Person.class.md` is the class `Person.class`, and `Meta/Classes/Abstract/Entity.class.md` is `Abstract/Entity.class`. `fileClass` and `extends` take that whole name. Moving a class to another folder renames it, so change every `fileClass` and `extends` that names it in the same pass.
- Frontmatter: first the vault's properties (`type: class`, `tags: [class]`, `created_by`), then the Fileclass keys:
  - `icon`: a Lucide icon name.
  - `version: "2.0"`
  - `baseFile`: the type's Base as a plain path, `Meta/Bases/<Name>.base`. Fileclass reads it with `getFileByPath`, so a link here breaks its Base features.
  - `base` and `template`: links to the type's Base and template, `"[[Meta/Bases/<Name>.base]]"` and `"[[Meta/Templates/<Name>.template.md]]"`, so the class's Properties panel opens them. Fileclass reads neither.
  - `extends` and `excludes`, for a class that inherits another's fields ([[Idea.class]] extends [[Project.class]]).
  - `newNotes`: the folder new notes go to, and their template.
  - `fieldsOrder`: the field names, in order.
  - `fields`: each field has a `name`, an `id` (6 letters or digits, unique within the class), a `type`, `options` and `path: ""`.
- **A class is its type's guide.** Whoever makes or edits a note of the type reads the class first and follows it (CLAUDE.md, Prompts in notes).
- Body, as `Meta/Classes/Class.template.md` lays it out: a line or two saying what a note of the type is and linking its template; `## Subtypes`, only when its notes take several `type` values, one row each; `## Guide`, the rules for whoever writes one, under `### When to Make One`, `### Where One Lives` and `### Writing One`, leaving out a heading with nothing under it; `## Fields`, only for what a field holds when its name doesn't say, never its type or options, and the place for a kind held in a property of its own; `## Sections`, the `##` headings its notes have and what each holds; `## Formulas`, what each formula gives in the type's Base and in the trackers, explorers and other Bases that list its notes, never the expression, which the Base holds; then the Base under `## Every <name>`, so the class note is also the type's index page. Fileclass ignores the body.
- The frontmatter is the schema's only copy. Keep comments out of it: Fileclass rewrites it when a field is edited, and comments are lost. Why: [[Meta/Docs/Object Notes/Object Notes]].

## Bases
- An object type's Base is `Meta/Bases/<Name>.base`, named like its class in the singular.
- It finds the type's notes by `type` (or `fileClass`), and leaves templates out by name: `not: file.basename.endsWith(".template")`. Never by folder.
- Its columns follow the class's `fieldsOrder`, and further views can group or filter by any field.
- When a Base's formulas change, update the `## Formulas` section of every class whose notes it lists, in the same pass.

## Binding
- A note binds to its class with `fileClass: <Name>.class`, or `fileClass: Abstract/<Name>.class` for a class in `Abstract/`, as plain text. Fileclass doesn't read a link there, so `fileClass: "[[Person.class]]"` wouldn't bind. `type` still says what the note is, but it doesn't bind the note.
- A template carries `fileClass:` right after `type:`, like any note of its class, so every note made from it starts out bound.

## Deriving
Fields derive both ways. The body belongs to the template alone.
- **Template → class:** every property in the template becomes a field, except the standard ones (`type`, `created`, `tags`, `created_by`, `aliases`, `fileClass`). Each field's type comes from the property's type in Obsidian, or otherwise from how the vault uses the property:

  | Property holds | Field type |
  |---|---|
  | Text | `Input` |
  | One of a few values | `Select` |
  | A list | `Multi` |
  | Links | `File` or `MultiFile` |
  | A date | `Date`; with a time, `DateTime` |
  | A number | `Number` |
  | A checkbox | `Boolean` |

- **Class → template:** the standard properties, with `fileClass: <Name>.class` after `type`, then each field left empty, in `fieldsOrder` order.
- **Class → Base:** a table with the class's fields as columns.
- Change a template only when I ask. When a class's fields change, update its template and Base in the same pass, and the other way round. Then tell me which notes Fileclass's "insert missing fields across a class" or "Save and migrate…" would change.

## Title headings
A template's level 1 heading decides whether its notes have one, and each template is decided on its own.

| Notes that are… | Heading | For example |
|---|---|---|
| **Objects**: records mostly made of properties | None. The file name is the title, and Obsidian's inline title shows it. | Entity, Person, Meeting, Zettel, Todo List |
| **Articles**: read as a piece of writing | `# {{title}}`, or a heading of their own such as a date | Concept, Synthesis, Analysis, Textbook Chapter, Weekly Review |
| Carrying a `title` property | None. The property is the title. | |
| Pieces in `Content/Publish/` | Kept, as the published piece has it | |

## Sections
> [!trial] Since 2026-12-15 #trial
> - **Every note of an object type has the same `##` headings**: those its class's `## Sections` table lists, in that order, and no others. A section with nothing in it yet stays, empty. `###` and deeper headings are free.
> - **The class's Sections table is the one place that specifies what each section holds.** The template carries the headings and what a note needs to work, such as an embed, an empty `- [ ]` or a callout, and no specification, so none is copied into every note.
> - **Hints for the writer may stay in the template**, as a `%%` block comment, which can hold a list and shows only while editing. Obsidian indexes links inside comments, so a template's comment names notes without `[[ ]]`, or every new note would link to them.
> - **A class that `extends` another has its parent's sections**, unless its own Sections table lists some; then its list replaces the parent's whole, as [[Idea.class]]'s replaces [[Project.class]]'s.
> - **Outside the trial:** template files themselves (`*.template.md`, Templater wizards included); articles, whose template starts with `# {{title}}`, such as docs and agent context; and knowledge objects, whose classes list their parts and headings under Sections, with the rules they share in [[Knowledge Objects#Page layout]].
> - Notes written before the trial keep their headings until I ask to align them.

> [!question] Open
> - **One property for the type.** `type`, the template and `fileClass` all name a note's kind. Unify them into a single property once Fileclass can bind through it.
> - **Subtypes for sections.** A kind of page that needs sections of its own, such as X bookmark source pages, could take a subtype, `type: source/x`, with a class of its own. Bases that filter `type == "source"` would then need `type.startsWith("source")`.
> - Type suffixes on ordinary notes, such as `Jane Doe.person.md`. They would help keep file names unique.
> - `base` and `template` repeat `baseFile` and `newNotes`' `template` path as links, until Fileclass reads links there.
> - Fileclass now reads `Meta/Classes/` and writes generated Bases to `Meta/Bases/`. Check that it keeps the vault's properties in a class note, and give `domain` a source of links, such as a Base view of the domain hubs.
