---
type: dashboard
created: 2026-12-27
tags: []
created_by: claude
---

One Base per set of notes: a `.base` file of filters and views that pages embed.
Each finds its notes by a property, so it works wherever a note sits.

| A Base over | Finds notes by | Such as |
| --- | --- | --- |
| An object type | `type`, with templates left out | [[Person.base]], [[Project.base]], [[Task.base]] |
| A type of wiki page | `type`, in any `wiki/` folder | [[Wiki Concept.base]]; [[Wiki.base]] lists every type |
| A platform's saves | `source_platform` | [[X Save.base]], [[YouTube Save.base]]; [[Media.base]] lists every platform |
| A kind of file | The file's extension | [[Image.base]], [[Script.base]], [[Base.base]] |
| Notes that share a tag or a property | The tag or the property | [[Webmark.base]], [[Kanban Board.base]], [[Written by Claude.base]] |
| One folder | The folder, where the vault's guide fixes it | [[Clippings.base]], [[Inbox.base]] |

- **A Base is named in the singular, after one of the notes it lists.** A Base over one folder takes the folder's name.
- **An object type's Base is paired by name with its class and template:** `Meta/Classes/<Name>.class.md` and `Meta/Templates/<Name>.template.md` ([[Classes]]).
- **Bases that list around the page that embeds them are kept apart:** the explorers and trackers, in `Meta/Explorers/` ([[Explorers]]).

How Bases are written: [[Base Filters and Views]].

Every Base in the vault, by folder:

![[Base.base]]
