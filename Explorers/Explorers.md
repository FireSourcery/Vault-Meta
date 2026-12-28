---
type: dashboard
created: 2026-12-27
tags: []
created_by: claude
---

Bases that list around the page that embeds them, so one file serves every page that embeds it.

| Kind | Named | Lists, on the page that embeds it | Such as |
| --- | --- | --- | --- |
| **Explorer** | `<Name>.explorer.base` | The files in or below the page's folder | [[Wiki.explorer.base]], [[Image.explorer.base]], [[Area.explorer.base]] |
| **Tracker** | `<Name>.tracker.base` | The notes that link the page | [[Backlinks.tracker.base]], [[Save.tracker.base]], [[Issue Relationships.tracker.base]] |

- **To show a folder, copy an explorer's page into it:** `Meta/Templates/Explorers/<Name>.explorer.md`, a page that embeds the explorer. `Area.explorer` has no page: every area note embeds it from its template.
- **An explorer shares its name with the Base that covers the whole vault,** where there is one: [[Image.explorer.base]] beside [[Image.base]] ([[Bases]]).
- **One tracker lives elsewhere:** [[Domain.tracker.base]], with the domain hubs in `Meta/Domains/`.

How they are written: [[Base Filters and Views#Trackers and Explorers: One Base, Many Pages]].
