---
type: schema
description: "What each folder of the Generic module holds and how its wiki pages are written."
---

# Generic module · schema

The structure and conventions of this module: what each folder holds and how its pages are written. It holds for any person or tool working here. Claude's instructions are in the module's `CLAUDE.md`, which loads this file.

This file sits in the module's folder, beside `wiki/`, and paths here start at that folder. `wiki/` is the module's wiki: an Open Knowledge Format bundle, with its originals in `_raw/` and one folder per type of page.

## What it is
Sources on one domain, and a wiki compiled from them. It is one module of an Obsidian vault: a folder with its own git repository, used inside a vault or cloned on its own, at whatever path suits that vault.

## Folders
| Folder                     | Holds                                                                                                                                    |
| -------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| `Inbox/`                   | Informal quick captures, unsorted, until they're filed: writing into the wiki, files into `wiki/_raw/` (the vault's Meta rules, Inboxes) |
| `Thinking/`                | The owner's own ideas and analysis about the domain, in threads. The owner's views, not sourced facts, and never compiled                |
| `wiki/_raw/`               | Sources: books, papers, articles, standards, transcripts. Kept as they came                                                              |
| `wiki/sources/`            | One summary page per source, in folders that mirror `wiki/_raw/`                                                                         |
| `wiki/concepts/`           | One page per idea that many things are cases of: an idea, a method, a topic                                                              |
| `wiki/entities/`           | One page per named thing there is only one of: person, organization, place, event, product, tool, channel                               |
| `wiki/analyses/`           | Derived work: comparisons, answers to questions                                                                                          |
| `wiki/figures/`            | The drawings and rendered diagrams that pages embed and use as covers                                                                    |
| `wiki/Generic overview.md` | The domain's sourced overview (synthesis), written at the first ingest                                                                   |
| `wiki/.index.md`           | For Claude: every wiki page with its one-line description, as plain text, generated from the pages. When large, each folder under `wiki/` has an `.index.md` of its own. Its frontmatter holds the wiki's `name` |
| `Generic Dashboard.md`     | For the owner: Obsidian database views of the same pages, from Meta's `Wiki.explorer.base` or a Base of the module's own beside it       |

**More folders can be added under `wiki/`** beside these when it makes sense, such as for a kind of page that none of them holds. Ask the user for permission first. Once added, a folder gets its row in this table and its line in `tree.txt`.

The same folders as a tree, for tools that build them: `tree.txt`, in the module's folder. Git keeps no empty folders, so the template ships none.

## Pages
- Every wiki page carries a `type`, a one-line `description`, and a `domain` list that starts with `"[[Generic.domain]]"`, the module's hub. Nothing in `wiki/_raw/` is a page: a source is kept as it came.
- `status` says how far a page can be relied on: `draft`, `stable`, or `deprecated` for one kept only for links and history. A page whose content stops being current on a known date carries that date in `stale_after`.
- Links are Obsidian wikilinks by file name: `[[Page name]]` points to `Page name.md`. File names are unique across the vault, so a link resolves wherever the module sits; a link to a page outside the module resolves only in a vault that holds it.
- Citations are footnotes to source pages: `claim[^author-page]`, defined at the end of the page.
- Pages are laid out in parts split by `---`: a visual layer, the prose, a trailer of connections and sources, and a part that lists every page linking here. Which kinds of page have which parts is [[Knowledge Objects#Page layout]]'s call.
- Nothing in the module names its own path from the vault root.

The full rules for writing pages, and the templates and classes they use, are in Meta's folder ([[Knowledge Objects]]), not here.
