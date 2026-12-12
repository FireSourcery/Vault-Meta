# Personal wiki

A wiki compiled from records about one life: health, money, home, work and correspondence. It is the personal kind of wiki in [[LLM Wikis by Purpose]]: the same raw sources, wiki pages and rules as a knowledge wiki, about a person instead of a subject. A session that also has the vault's guide follows it; this file adds what is particular to this wiki.

> [!warning] Ingesting means sending
> Whatever Claude reads here goes to the model's provider. A record that must never be read belongs in a private folder that the vault's settings keep Claude out of, not in `raw/`.

Paths in this file are relative to this module's folder, wherever it sits; a path starting `Meta/` is in Meta's folder.

## Layout
| Folder            | Holds                                                                                                                       | Who writes                           |
| ----------------- | --------------------------------------------------------------------------------------------------------------------------- | ------------------------------------ |
| `raw/Health/`     | Lab results, visit notes, prescriptions, imaging reports                                                                    | Me. Never edited, renamed or deleted |
| `raw/Money/`      | Bills, statements, receipts, tax documents                                                                                  | Me                                   |
| `raw/Home/`       | Warranties, manuals, repair invoices                                                                                        | Me                                   |
| `raw/Work/`       | Contracts, payslips, reviews                                                                                                | Me                                   |
| `raw/Mail/`       | Emails worth keeping, saved as files                                                                                        | Me                                   |
| `wiki/sources/`   | One page per record, in folders that mirror `raw/`: its date, provider, amounts or results, each with its page              | Claude                               |
| `wiki/entities/`  | Providers and employers (`person`, `organization`); accounts, as the provider's page with a ledger; possessions (`product`) | Claude                               |
| `wiki/concepts/`  | Conditions, plans and policies (`concept`)                                                                                  | Claude                               |
| `wiki/synthesis/` | One overview per area, with a timeline                                                                                      | Claude                               |
| `wiki/analyses/`  | Reviews and comparisons, such as subscriptions or insurance options                                                         | Claude                               |
| `wiki/projects/`  | Not yet defined                                                                                                             | Claude                               |
| `wiki/meetings/`  | Not yet defined                                                                                                             | Claude                               |
| `wiki/decisions/` | Decisions and conflict records                                                                                              | Claude                               |
| `wiki/tasks/`     | Tasks and recurring obligations                                                                                             | Claude                               |
| `wiki/daily/`     | Not yet defined                                                                                                             | Claude                               |
| `wiki/logs/`      | Dev and work logs, apart from operation logs                                                                                | Claude                               |
| `wiki/reviews/`   | Not yet defined                                                                                                             | Claude                               |
| `wiki/agenda/`    | Not yet defined                                                                                                             | Claude                               |

The same folders as a tree, for tools that build them: `tree.txt`. Git keeps no empty folders, so the template ships none.

Records are named by the record's own date, not the day they were saved: `raw/Health/2026-11-03 Lab results.pdf`.

## Ingesting a record
1. The source page, from `Meta/Templates/Source Summary.template.md`, holds the record's facts, each with its page. Its `source` property links the file in `raw/`.
2. The provider's or account's page gets a ledger row: date, amount, cycle, and a footnote to the source page. A possession's page gets a warranty or service row.
3. The condition, plan or policy it bears on, and the area's overview and timeline, are updated the same way.
4. Where two records disagree, a `> [!question]` callout goes on both pages.

## Rules
- Facts live on source pages. The other pages gather and compare them, citing source pages with footnotes as [[Wiki Pages]] sets out.
- Every page carries `domain: ["[[Personal.domain]]"]`, the owner's personal domain hub.
- No account numbers, passwords or full ID numbers on any page: the last four digits at most. Secrets stay in the password manager.
- The journal and thinking notes are never compiled in. They link the pages they bear on.
- Find things in [[Personal index]] first: every page with its one-line description, as plain text, split into parts when it grows large. [[Personal Dashboard]] shows the same pages through a Base, which only Obsidian can display.
- Lint looks for renewals due within 30 days, expiring documents (warranties, IDs), a missing month in a regular series of statements, and records that disagree.
