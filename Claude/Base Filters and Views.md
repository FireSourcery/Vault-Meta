---
type: agent-context
fileClass: Agent Context.class
created: 2026-12-09
updated: 2026-12-16
domain:
  - "[[AI.domain]]"
description: "Writing or editing a Base: a .base file or a base code block"
tags: []
created_by: claude
---

# Base Filters and Views

Part of [[CLAUDE]]. Read it before writing or editing a Base, a `.base` file or a `base` code block, and follow it as you follow CLAUDE.md. Find notes by property first; use a folder only when the note that shows the Base can name it.

## One Base per Set of Notes

**Every Base is a `.base` file that works along one axis:** one filter shown in different views, or roughly one view over different filters. A different set of notes gets a file of its own.

| Kind of Base                   | Holds fixed                                                                                            | Its views differ in                                                                       | Example                                                                             |
| ------------------------------ | ------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| **Presentation**, the default  | The filter: every view shows the same notes, and no view has `filters:`                                | How the notes are shown: view type, columns, sort, grouping, a cap                        | Gallery, Table and Recently added over every concept                                |
| **Partition**, for a large set | The view: every view has the same type, so a table stays a table. Columns and sort may differ a little | Which portion each view shows: one `filters:` per view. It may keep a Recently added view | A wiki dashboard with one table per page type; one view per missing property, below |
|                                |                                                                                                        |                                                                                           |                                                                                     |

- **Never mix the two.** A view that filters doesn't sit among views that only re-present the same notes. A "No description" view beside Gallery and Table goes to a partition Base of its own.
- **A specialized view built for one dashboard may be an exception,** such as a launcher of cards made for a home page.
- **No `base` code blocks in notes.** A note shows a Base by embedding its file: `![[Wiki Concepts.base#Gallery]]`. A code block met in a note you're editing moves to a file. `this` still means the embedding note, so its filters work unchanged.
- **Why:** one job per file, the [[Single Responsibility Principle]] applied to Bases. With it, the list of Bases is the list of embeds a note can choose from, and a Base shown on many pages is one file instead of a copy in each.

```yaml
# A partition Base: wiki pages, one view per missing property
filters:
  and:
    - file.path.contains("wiki/")
    - file.ext == "md"
views:
  - type: table
    name: No description
    filters:
      and:
        - description.isEmpty()
    order:
      - file.name
      - file.folder

  - type: table
    name: No domain
    filters:
      and:
        - domain.isEmpty()
    order:
      - file.name
      - file.folder
```

## Filters
| To list | Filter |
| --- | --- |
| One object type | `type == "meeting"` |
| Several types | `type == "person" \|\| type == "organization"` |
| Notes only, no canvases or PDFs | `file.ext == "md"` |
| Templates left out | `not:` then `- file.basename.endsWith(".template")` |
| A folder the vault's guide fixes | `file.inFolder("Clippings")` (subfolders included) |
| The folder of the note that shows the Base | `file.inFolder(this.file.folder)` |
| A subfolder of it | `file.inFolder(this.file.folder + "/sources")` |
| Notes that name this note in a list property (a lens) | `list(domain).contains(this)` |
| Notes that link to this note anywhere | `file.hasLink(this.file)` |
| A tag | `file.hasTag("book")` |
| A property left empty | `description.isEmpty()` |
| Wiki pages in any module | `file.path.contains("wiki/")` |

| Whose Base | Finds notes by |
| --- | --- |
| An object type's, in `Meta/Bases/` | `type`, the same value as the type's `fileClass`; templates left out by name |
| A wiki-wide one in `Meta/Bases/` (`Wiki …`) | A property (`type`), or the `wiki/` directory where a type is shared with other notes |
| A module's | A property, or `this.file.folder`, never the module's own folder name |
| A lens, embedded in many notes | `this`: the note it is embedded in |

## A whole Base
```yaml
filters:
  and:
    - type == "meeting"
    - file.ext == "md"
    - not:
        - file.basename.endsWith(".template")
views:
  - type: table
    name: All
    order:
      - file.name
      - date
      - attendees
    sort:
      - property: date
        direction: DESC
```

## Common views
Each goes under `views:`.

| View | Use |
| --- | --- |
| Gallery | Cards with a picture: a wiki category, accounts |
| Table | Every note, sorted |
| Recently added | The newest first, capped |
| Kanban | Cards in columns by `status`; dragging a card sets it |
| Grouped | One section per value, such as per folder or per module |

```yaml
  - type: cards
    name: Gallery
    order:
      - file.name
      - description
    image: note.cover
    imageFit: cover
    imageAspectRatio: 0.6
    cardSize: 220
    sort:
      - property: file.name
        direction: ASC

  - type: table
    name: Table
    order:
      - file.name
      - description
      - created
    sort:
      - property: file.name
        direction: ASC

  - type: cards
    name: Recently added
    order:
      - file.name
      - description
    sort:
      - property: created
        direction: DESC
    limit: 60

  - type: kanban
    name: Pipeline
    groupBy:
      property: status
      direction: ASC
    groupOrder:
      - planning
      - active
      - done
    order:
      - file.name

  - type: table
    name: By folder
    groupBy:
      property: file.folder
      direction: ASC
    order:
      - file.name
```

## A lens: one Base, many pages
```yaml
# Meta/Domains/Domain Lens.base, embedded in every domain hub
filters:
  and:
    - file.ext == "md"
    - list(domain).contains(this)
```
A page embeds it with `![[Domain Lens.base#Concepts]]` and sees only the notes that name that page.

---

## Why property first
A property travels with the note. A folder doesn't: a module is a clone that can sit at any path, under any name, so `Coding/` on one machine can be `Coding1/` on another. A filter that names the folder then shows nothing. Object types already carry their kind twice, in `type` and in `fileClass`, so their Bases filter on `type` and never need a folder.

## When a folder is the right filter
A folder is fine in two cases:

- **The vault's guide fixes the folder.** `Clippings/` and `Inbox/` sit at the vault root by rule, so `file.inFolder("Clippings")` always means the same place.
- **The folder comes from `this`.** `this` is the Base file when the Base is opened on its own, and the note it is embedded in otherwise[^bases-syntax]. `file.inFolder(this.file.folder)` therefore means "beside the note that shows me", which stays true wherever the module sits and whatever its folder is called.

The second case has one condition. A module's Base that filters on `this.file.folder` must be shown from a note in the folder it lists, such as a page in the module's `wiki/`. Embedded from anywhere else, it lists that other note's folder.

## Templates
Templates carry the same `type` as the notes made from them, so a Base filtering on `type` would list them. Leave them out by name, `file.basename.endsWith(".template")`, never by folder: a template's folder can change, but its suffix can't ([[Classes and Templates]]).

## YAML
- A filter is a string. Quote a line that starts with `!`, `[` or `{`, or holds `: `, with single quotes outside and double quotes inside: `'!file.basename.endsWith(".template")'`. The `not:` block avoids the quoting.
- Sort directions are uppercase, `ASC` or `DESC`. Any other value is ignored without an error.
- Under the top-level `properties:` key, write a note property with its prefix, `note.status`, or its `displayName` is ignored.
- Check the file parses, and open it in Obsidian, before reporting it done.

[^bases-syntax]: [Obsidian Help: Bases syntax](https://help.obsidian.md/bases/syntax), on `this`, filters and views.
