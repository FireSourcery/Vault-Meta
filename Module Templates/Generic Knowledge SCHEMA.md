# Knowledge module · schema

The structure and conventions of this module: what each folder holds and how its pages are written. It holds for any person or tool working here. Claude's instructions are in `CLAUDE.md`, which loads this file.

## What it is
a knowledge wiki: sources on every subject that has no module of its own, and a wiki compiled from them. It is one module of an Obsidian vault: a folder with its own git repository, used inside a vault or cloned on its own, at whatever path suits that vault.

Until `raw/` and `wiki/` move here from the vault root, this folder holds only this file and `CLAUDE.md`.

## Folders
| Folder                                      | Holds                                                                                  |
| ------------------------------------------- | -------------------------------------------------------------------------------------- |
| `Inbox/`                                    | Informal quick captures, unsorted, until they're filed: writing into the wiki, files into `raw/` (the vault's Meta rules, Inboxes) |
| `raw/`                                      | Sources: articles, books, courses, transcripts. Kept as they came                      |
| `wiki/sources/`                             | One summary page per source, in folders that mirror `raw/`                             |
| `wiki/concepts/`                            | One page per idea, method or topic                                                     |
| `wiki/entities/`                            | One page per named thing: person, organization, tool, product, channel                 |
| `wiki/synthesis/`                           | One sourced overview per subject                                                       |
| `wiki/analyses/`                            | Derived work: comparisons, answers to questions                                        |
| `wiki/figures/`                             | The drawings and rendered diagrams that pages embed and use as covers                  |
| `wiki/<Module> index.md`                    | For Claude: every wiki page with its one-line description, as plain text, generated and split into parts when large |
| `wiki/*.base`, `wiki/<Module> Dashboard.md` | For the owner: Obsidian database views of the same pages                               |

## Pages
- Every wiki page has a one-line `description` property, and a `domain` list naming its hubs.
- Links are Obsidian wikilinks by file name: `[[Page name]]` points to `Page name.md`. File names are unique across the vault, so a link resolves wherever the module sits; a link to a page outside the module resolves only in a vault that holds it.
- Citations are footnotes to source pages: `claim[^author-page]`, defined at the end of the page.
- Concept, synthesis and analysis pages have two layers: a visual layer, one `---`, then the prose. Entity and source pages have one.
- Nothing in the module names its own path from the vault root.

The full rules for writing pages, and the templates and classes they use, are in the vault's Meta module ([[Wiki Pages]]), not here.
