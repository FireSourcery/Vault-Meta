---
type: class
tags:
  - class
icon: sticky-note
version: "2.0"
baseFile: Meta/Bases/Zettel.base
newNotes:
  - name: Zettel
    folder: Zetteln
    template: Meta/Templates/Zettel.template.md
fieldsOrder:
  - topics
  - builds_on
  - sources
  - author
fields:
  - name: topics
    id: z3t7p1
    type: MultiFile
    options: {}
    path: ""
  - name: builds_on
    id: z6b1n2
    type: MultiFile
    options: {}
    path: ""
  - name: sources
    id: z8s2c5
    type: MultiFile
    options: {}
    path: ""
  - name: author
    id: z4o9g6
    type: Multi
    options: {}
    path: ""
created_by: claude
---

# Zettel.class

The fields of a zettel, the vault's word for an atomic note: one idea per note in `Zetteln/`, titled with the idea, so it can be connected to others and composed into larger pieces later. The name doesn't mean the vault implements the [[Zettelkasten]] method. Its template is [[Zettel.template|Zettel]]: no heading, since the file name is the title, and no empty scaffolding. [[Zettel.base]] lists every zettel, and [[Zetteln/Zetteln|Zetteln]], the folder note, embeds it.

Claude may append a dated `> [!claude] Clarified` callout to a zettel: a sharper title, tighter wording, links. I decide what overwrites my words.

## Writing a zettel
- One idea per note. Split the note when a second idea shows up.
- The title is the idea itself, a phrase you could use in a sentence, such as [[Folder tree is single axis]].
- Write it so it makes sense on its own, in your own words, as short as it can be.
- Link other notes inside the sentences, where the link says why it's there.

## Fields
| Field | Holds |
|---|---|
| `topics` | Themes it sits under: the **tag view**, grouped in the Base's *By topic* view. |
| `builds_on` | The zettels it continues: the **lattice view**, seen in the graph. What it leads to is its backlinks, so that direction isn't stored. |
| `sources` | Where the idea came from, if anywhere. |
| `author` | Whose idea or words it is: `me`, or a link to a person or AI, such as `[[Grok]]`. A list, like the `author` the Web Clipper writes. |

## Every zettel
![[Zettel.base]]

Fileclass ignores this text. How classes and templates derive each other: [[Classes and Templates]].
