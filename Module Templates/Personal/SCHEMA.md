---
type: schema
description: "What each folder of the personal wiki holds and how its pages are written."
---

# Personal wiki · schema

The structure and conventions of this module: what each folder holds and how its pages are written. It holds for any person or tool working here. Claude's instructions are in the module's `CLAUDE.md`, which loads this file.

This file sits in the module's folder, beside `wiki/`, and paths here start at that folder. `wiki/` is the module's wiki: an Open Knowledge Format bundle, with its originals in `_raw/` and one folder per type of page.

## Folders
| Folder              | Holds                                                                                                                                | Who writes                           |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------ |
| `wiki/_raw/Health/` | Lab results, visit notes, prescriptions, imaging reports                                                                             | Me. Never edited, renamed or deleted |
| `wiki/_raw/Money/`  | Bills, statements, receipts, tax documents                                                                                           | Me                                   |
| `wiki/_raw/Home/`   | Warranties, manuals, repair invoices                                                                                                 | Me                                   |
| `wiki/_raw/Work/`   | Contracts, payslips, reviews                                                                                                         | Me                                   |
| `wiki/_raw/Mail/`   | Emails worth keeping, saved as files                                                                                                 | Me                                   |
| `wiki/sources/`     | One page per record, in folders that mirror `wiki/_raw/`: its date, provider, amounts or results, each with its page                 | Claude                               |
| `wiki/entities/`    | Providers and employers (`person`, `organization`); accounts, as the provider's page with a ledger; possessions (`product`); addresses and venues (`place`) | Claude        |
| `wiki/concepts/`    | Conditions, plans and policies (`concept`)                                                                                           | Claude                               |
| `wiki/synthesis/`   | One overview per area, with a timeline                                                                                               | Claude                               |
| `wiki/analyses/`    | Reviews and comparisons, such as subscriptions or insurance options                                                                  | Claude                               |
| `wiki/projects/`    | Not yet defined                                                                                                                      | Claude                               |
| `wiki/meetings/`    | Not yet defined                                                                                                                      | Claude                               |
| `wiki/decisions/`   | Decisions and conflict records                                                                                                       | Claude                               |
| `wiki/tasks/`       | Tasks and recurring obligations                                                                                                      | Claude                               |
| `wiki/daily/`       | Not yet defined                                                                                                                      | Claude                               |
| `wiki/logs/`        | Dev and work logs, apart from operation logs                                                                                         | Claude                               |
| `wiki/reviews/`     | Not yet defined                                                                                                                      | Claude                               |
| `wiki/agenda/`      | Not yet defined                                                                                                                      | Claude                               |
| `wiki/.index.md`    | For Claude: every wiki page with its one-line description, as plain text, generated from the pages. Its frontmatter holds the wiki's `name` | A script                      |

**More folders can be added under `wiki/`** beside these when it makes sense, such as for a kind of page that none of them holds. Ask the user for permission first. Once added, a folder gets its row in this table and its line in `tree.txt`.

The same folders as a tree, for tools that build them: `tree.txt`, in the module's folder. Git keeps no empty folders, so the template ships none.

Records are named by the record's own date, not the day they were saved: `wiki/_raw/Health/2026-11-03 Lab results.pdf`.

## Pages
- Every page carries a `type` and a one-line `description`. Nothing in `wiki/_raw/` is a page: a record is kept as it came.
- Facts live on source pages. The other pages gather and compare them, citing source pages with footnotes as [[Knowledge Objects]] sets out.
- Every page carries `domain: ["[[Personal.domain]]"]`, the owner's personal domain hub.
- `status` says how far a page can be relied on: `draft`, `stable`, or `deprecated` for one kept only for links and history, such as a decision that another replaced.
- A page about something that ends on a known date, such as a warranty, a plan or a rate, carries that date in `stale_after`.
- No account numbers, passwords or full ID numbers on any page: the last four digits at most. Secrets stay in the password manager.

The full rules for writing pages, and the templates and classes they use, are in Meta's folder ([[Knowledge Objects]]), not here.
