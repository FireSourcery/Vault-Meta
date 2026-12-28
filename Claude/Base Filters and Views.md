---
type: agent-context
fileClass: Agent Context.class
created: 2026-12-09
updated: 2026-12-23
domain:
  - "[[AI.domain]]"
description: "Writing or editing a Base: a .base file or a base code block"
tags: []
created_by: claude
---

# Base Filters and Views

Part of [[CLAUDE]]. Read it before writing or editing a Base, a `.base` file or a `base` code block, and follow it as you follow CLAUDE.md. Find notes by property first; use a folder only when the note that shows the Base can name it.

## One Base per Set of Notes
**A Base works best along one axis: one set of notes shown in different views, or one look over different portions of a set.** This is a guideline, not a requirement. A small extra view, such as a "No description" check, can sit beside the rest, and an existing Base changes only when there's another reason to edit it.

| Axis | Holds fixed | Its views differ in | Example |
| --- | --- | --- | --- |
| **Presentation** | The set: one filter for every view | How the notes are shown: view type, columns, sort, grouping, a cap | [[Wiki Concept.base]] and [[Wiki Source.base]]: Gallery, Table and Recently added over one type of page |
| **Partition**, for a large set | The look: every view the same type, so a table stays a table | Which portion each view shows, one filter per view | [[Wiki.base]]: one table per page type, beside Recently added |

- **A new set of notes usually gets a Base of its own,** rather than a view in a Base about something else.
- **A specialized view built for one dashboard may break the pattern,** such as a launcher of cards made for a home page.
- **Prefer a `.base` file to a `base` code block in a note.** The note embeds it, `![[Wiki Concept.base#Gallery]]`, and `this` still means the note, so its filters work unchanged. A Base shown on many pages is then one file to fix, not a copy in each.
- **Why:** a file with one job is easy to find and to change, the [[Single Responsibility Principle]] applied to Bases.

## One Embed per Base
**A page embeds each Base once, in one section, and the reader switches views from the Base's view menu.** The menu is built for that: every view is one click away, and none spreads down the page.

| The page wants | Write |
| --- | --- |
| A Base's views | One section holding one embed: `![[Domain.tracker.base]]`, which opens on the Base's first view |
| To open on another view | The view as the anchor, `![[Wiki.explorer.base#Concepts]]`, or that view moved first in the Base |
| A note about one view | A bullet above the embed, opening with the view's name in bold: "**Synthesis and analyses:** …" |
| A second section | Only for what the menu can't reach: another Base, or something that isn't a Base, such as a Tasks query |

- **A section per view repeats the menu.** Each heading copies a view's name, the page grows by a section per view, and a view added to the Base reaches only the pages someone edits. With one embed, a new view reaches every page at once.

## Filters
| To list | Filter |
| --- | --- |
| One object type | `type == "meeting"` |
| Several types | `type == "person" \|\| type == "organization"` |
| Notes only, no canvases or PDFs | `file.ext == "md"` |
| Templates left out | `not:` then `- file.basename.endsWith(".template")` |
| A folder the vault's guide fixes | `file.inFolder("Clippings")` (subfolders included) |
| The folder of the note that shows the Base (an explorer) | `file.inFolder(this.file.folder)` (subfolders included) |
| A subfolder of it | `file.inFolder(this.file.folder + "/sources")` |
| Notes that name this note in a list property (a tracker) | `list(domain).contains(this)` |
| Notes that link to this note anywhere | `file.hasLink(this.file)` |
| A tag | `file.hasTag("book")` |
| A property left empty | `description.isEmpty()` |
| Wiki pages in any module | `file.path.contains("wiki/")` |

| Whose Base | Finds notes by |
| --- | --- |
| An object type's, in `Meta/Bases/` | `type`, the same value as the type's `fileClass`; templates left out by name |
| A wiki-wide one in `Meta/Bases/` (`Wiki …`) | A property (`type`), or the `wiki/` directory where a type is shared with other notes |
| A module's | A property, or `this.file.folder`, never the module's own folder name |
| A tracker, embedded in many notes | `this`: the notes that link the note it is embedded in |
| An explorer, in `Meta/Explorers/`, embedded in many notes | `this.file.folder`: the folder of the note it is embedded in |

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
| Missing a property | Notes to fix, such as pages without a `description` |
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

  - type: table
    name: No description
    filters:
      and:
        - description.isEmpty()
    order:
      - file.name
      - file.folder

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

## Trackers and Explorers: One Base, Many Pages
Both filter on `this`, the note that embeds them, so one file serves every page that embeds it.

| Kind | Named | Lists, on the page that embeds it | Filter | Examples |
| --- | --- | --- | --- | --- |
| **Tracker** | `<Name>.tracker.base` | The notes that link the page, in the body or a list property | `file.hasLink(this.file)`, `list(domain).contains(this)` | [[Backlinks.tracker.base]], [[Domain.tracker.base]], [[Save.tracker.base]], [[Issue Relationships.tracker.base]] |
| **Explorer** | `<Name>.explorer.base` | The files in or below the page's folder | `file.inFolder(this.file.folder)` | [[Wiki.explorer.base]], [[Area.explorer.base]] |

```yaml
# Meta/Domains/Domain.tracker.base, embedded in every domain hub
filters:
  and:
    - file.ext == "md"
    - list(domain).contains(this)
```
A hub embeds it with `![[Domain.tracker.base]]` and sees only the notes that name that hub.

- **A page with a tracker tracks the notes that link it, and each of them is tracked by that page.** A note joins a tracker by linking its page: `domain: ["[[Motor.domain]]"]` puts it in Motor's.
- **The `this` filter goes at the top level,** once, so a view can't lose it. Opened on its own, a tracker or explorer shows nothing, since `this` is then the Base file, which makes deleting the filter look like a fix.
- **An explorer may have a twin that covers the whole vault,** under the plain name: [[Image.base]] beside [[Image.explorer.base]]. Bases can't share views, so a change to one goes in the other too.
- **Explorers live in `Meta/Explorers/`, each beside its page:** [[Image.explorer.base]] and [[Meta/Templates/Explorers/Image.explorer|Image.explorer.md]], the page to copy into a folder to show it. [[Area.explorer.base]] has none: every area note embeds it, from [[Area.template]].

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
