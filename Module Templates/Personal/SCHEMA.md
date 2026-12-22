# Personal wiki · schema

The structure and conventions of this module: what each folder holds and how its pages are written. It holds for any person or tool working here. Claude's instructions are in `CLAUDE.md`, which loads this file.

## Folders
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

**More folders can be added under `wiki/`** beside these when it makes sense, such as for a kind of page that none of them holds. Ask the user for permission first. Once added, a folder gets its row in this table and its line in `tree.txt`.

The same folders as a tree, for tools that build them: `tree.txt`. Git keeps no empty folders, so the template ships none.

Records are named by the record's own date, not the day they were saved: `raw/Health/2026-11-03 Lab results.pdf`.

## Pages
- Facts live on source pages. The other pages gather and compare them, citing source pages with footnotes as [[Wiki Pages]] sets out.
- Every page carries `domain: ["[[Personal.domain]]"]`, the owner's personal domain hub.
- No account numbers, passwords or full ID numbers on any page: the last four digits at most. Secrets stay in the password manager.

The full rules for writing pages, and the templates and classes they use, are in Meta's folder ([[Wiki Pages]]), not here.
