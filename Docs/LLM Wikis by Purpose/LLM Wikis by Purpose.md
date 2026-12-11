---
type: doc
fileClass: Doc.class
created: 2026-12-04
updated: 2026-12-11
status: draft
domain:
  - "[[AI.domain]]"
inputs:
  - "[[LLM Wiki idea file (Andrej Karpathy)]]"
  - "[[LLM Wiki]]"
  - "[[Modular Vault]]"
  - "[[Modular Vault Constraints]]"
  - "[[Element First Wiki Layout]]"
tags:
  - vault-design
created_by: claude
---

# LLM Wikis by Purpose

> [!abstract] Summary
> A module is a **wiki**, which may tune its own schema to its purpose, and a **repository**, the unit of sharing. Both boundaries fall on the same folder, so the concerns separate cleanly along one line: what the pages are about, how they are written, what travels together and who may change it. Modules are element first, like a software project's feature modules, and inside each the wiki is access first. The sections that follow are examples by purpose: a personal wiki compiles records about one life, a knowledge wiki compiles sources about a subject, and a team wiki compiles the team's own traffic, with humans reviewing every change.

## A module is a wiki and a repository
| Concern | Settled by | How |
|---|---|---|
| What the pages are about | The wiki | One domain, subject, team or life per module |
| How the pages are written | The wiki's schema | Meta's shared rules, plus the module's own `CLAUDE.md` and `SCHEMA.md`, tuned to its purpose |
| What travels together | The repository | Cloned to a machine, synced by a team or mapped into a session, always whole |
| Who reads and who changes it | The repository's remote | Its permissions; the vault has nothing to enforce |
| What a session loads | The module's guide | A session maps only the modules it uses |

![Module Boundaries Align|640](<Module Boundaries Align.svg>)

![Module Boundary Layers|640](<Module Boundary Layers.svg>)

A wiki and a repository each draw a boundary, and in a modular vault **they draw the same one**, so every concern above separates along it. As a wiki, a module holds one subject, and its schema may optimize for it: Meta's shared rules keep every module's pages in one shape, and the module's own `SCHEMA.md` adds what its purpose needs, such as a ledger per account in a personal wiki or a dated page per decision in a team wiki. As a repository, the same folder is the unit of sharing ([[Modular Vault#A module is the unit of sharing]]). Sharing a wiki hands over all of it and nothing more, its schema travels with the pages it governs, and access follows the subject. When one concern needs a line of its own, the answer is another module, which keeps the boundaries aligned: material that needs narrower access than the rest of a team wiki gets a module of its own.

**Nested wikis, despite Obsidian's advice against nested vaults.** Modules nest as wikis and repositories, not as Obsidian vaults: on the main machine one vault holds them all, and every link resolves. Obsidian's main reason against nesting, that links resolve only inside the open vault ([[Modular Vault Constraints#Obsidian's constraints]]), returns when a module is used alone. A central wiki softens it: modules link mostly to it and to the domain hubs in Meta rather than to each other, and the full vault files the connections between modules there. A module used alone loses only its links into the central wiki or a sibling ([[Modular Vault Constraints#How modules connect back]]).

## Module first, access first inside
| | Access first | Element first |
|---|---|---|
| Also called | Type first, qualifier first, stage first | Feature first, domain first, module first |
| Orders a folder by | Who may write | What it is about |
| A path reads | `raw/Filings/` and `wiki/sources/Filings/` | `Filings/_raw/` and `Filings/` |
| In software ([[Element First Wiki Layout#The same choice in software\|trees]]) | Package by layer | Package by feature, the usual layout of a software project |
| In a modular vault | Inside each module: the LLM wiki pattern | The module itself; inside it, the [[Element First Wiki Layout]] feature |

A module is **element first**: one folder per subject, team or life, the way a software project splits into feature modules. Inside it, the LLM wiki pattern is **access first**: `raw/` and `wiki/` say who may write, and the subject comes second. The element then comes back under each access folder as parallel trees, such as `raw/Filings/` beside `wiki/sources/Filings/`. [[Element First Wiki Layout]] would extend element first into the module's contents, with the module's schema setting a path pattern for access. How the vault root orders its own folders, mixing type first and domain first, is a separate question.

## Examples by purpose
|                      | Personal                                                                      | Knowledge                                                      | Team or business                                                            |
| -------------------- | ----------------------------------------------------------------------------- | -------------------------------------------------------------- | --------------------------------------------------------------------------- |
| **`raw/` holds**     | Records: medical results, bills and statements, emails, contracts, warranties | Sources: articles, papers, books, transcripts, saved posts     | Traffic: meeting transcripts, chat threads, tickets, specs, customer calls  |
| **Pages are about**  | You: conditions, accounts, providers, possessions, a timeline                 | A subject: concepts, people, tools, an overview per domain     | The work: products, customers, decisions, owners, runbooks                  |
| **A typical ingest** | A bill → its source page, then the account's ledger and the provider's page   | A paper → its source page, then 10–15 concept and entity pages | A meeting → its summary, then each decision, owner and open item it touched |
| **Who reviews**      | You, now and then                                                             | You, by reading what changed                                   | A named owner per area, before changes merge                                |
| **Who may see it**   | Only you                                                                      | Anyone you share the module with                               | The team, by module and permission                                          |
| **Lint looks for**   | Renewals, expiring documents, missing statements, contradicting doses         | Contradictions, stale claims, orphans, gaps                    | Stale owners, decisions that contradict, superseded specs                   |
| **As a module**      | A Personal module, with a private origin                                      | One module per domain or subject                               | One module per team or area                                                 |
| **Starts from**      | `Meta/Module Templates/Personal/`                                             | `Meta/Module Templates/Subject/`                               | `Meta/Module Templates/Team/`, `Dev Team/`                                  |

The mechanism is the same for every purpose. What changes is everything around it: what counts as a source, what a page is about, how much a wrong page costs, and who may see what. A module's own schema and repository settle these. Each use Karpathy lists ([[llm-wiki (Clipping)]]) is a module of one of these purposes or of a new one, and each purpose starts from a folder in `Meta/Module Templates/`, where more can be added.

### Personal: a structured picture of yourself
| `raw/` folder | Holds | Compiles into |
|---|---|---|
| `raw/Health/` | Lab results, visit notes, prescriptions, imaging reports | A page per condition and per provider; a health timeline |
| `raw/Money/` | Bills, statements, receipts, tax documents | A page per account with a ledger: amount, cycle, renewal, evidence |
| `raw/Home/` | Warranties, manuals, repair invoices | A page per appliance or system: model, warranty end, service history |
| `raw/Work/` | Contracts, payslips, reviews | A page per employer: terms, dates, documents |
| `raw/Mail/` | Emails worth keeping, saved as files | Whichever pages they bear on |

- File each record as `raw/<Area>/<YYYY-MM-DD> <What>.pdf`, dated by the record, not by the day it was saved.
- One source page per record holds its facts, each with its page. Pages about you only gather and compare.
- Your own writing (journal, thinking) links the pages it bears on and is never compiled into them.

A personal wiki's sources are records, not writing about a subject. They are mostly facts with dates and amounts, so the source page does more of the work: it holds the facts with their pages, and the pages about you gather and compare, such as an account's ledger over time or a condition's results in order. Filing by area and by the record's own date keeps `raw/` navigable by eye as well as by the agent. Lint looks for renewals, a missing month of statements, or two records that disagree.

> [!warning] Ingesting means sending
> Whatever Claude reads goes to the model's provider. Records that must never be read stay in a folder that the settings deny to every route. A record that is ingested is sent.

### Team or business: an internal wiki the team doesn't have to maintain
| Part               | How it's set up                                                                                                          |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------ |
| Modules            | One repository per team or area, so access follows repository permissions; every module shares Meta ([[Modular Vault]])  |
| Pages              | One per product or feature, customer, decision, process or runbook, and person or role. A glossary. An overview per area |
| Decisions          | One page each, dated, with what it replaces. A new decision never rewrites an old one                                    |
| Provenance         | Every claim cites its source with date and author                                                                        |
| Review             | Changes arrive as a branch or merge request, approved by the module's named owners                                       |
| Freshness          | Pages say "as of" a date. Lint lists pages whose sources are older than the area's limit                                 |
| Sensitive material | Customer data, personnel matters and contracts get a module with narrower access, or stay out of `raw/`                  |
| Retention          | Where chat or mail has a retention policy, `raw/` keeps a link and the excerpt used, not a full copy                     |

A team wiki's sources are the team's own traffic, and it fails differently: a wrong page misleads colleagues, and an unreviewed rewrite of a decision can quietly change policy. That is why review sits in the pipeline, as in code review, why provenance needs dates and authors (the same question has different answers at different times), and why a decision is replaced, never rewritten. Splitting the wiki into modules lets repository permissions do the access control, while the shared Meta keeps every module's pages in the same shape.

#### A team wiki is a live workspace
| The pattern assumes | A live team workspace also has |
|---|---|
| Sources arrive finished and never change (`raw/`) | Material still being written: test forms half filled, a note ending "update" |
| Pages converge on settled knowledge | Matters under investigation, such as a fault nobody has explained yet |
| One kind of input: sources about a subject | Work state: cards, runs in progress, decisions pending |
| Sources accumulate and are kept | Temporary material, such as debug runs, that can be deleted once its answer is kept |

Karpathy's list of uses names the team case: "an internal wiki maintained by LLMs, fed by Slack threads, meeting transcripts, project documents, customer calls"[^karpathy-uses]. The pattern fits research and knowledge best, where sources are finished and pages settle. A team's own traffic arrives unfinished and keeps changing, so a team wiki rubs against it. The Dev Team module, the first in use, meets it in three ways for now, and the rest is to be worked out as the team uses it:

- **Live material stays out of `raw/` and `wiki/`.** A `Workbench/` folder holds runs in progress. A finished run is promoted to `raw/` if it's kept, or archived or deleted if it only served debugging.
- **Work state lives on a board** of card notes with a `stage`, not in the wiki.
- **Unsettled pages are marked, not kept out.** A concept or entity page carries `status: testing` until its matter settles, then `stable`. The alternative is to reserve the wiki for settled matters only.

[[Element First Wiki Layout]] bears on all three. A Workbench run folder is already element first: one folder holds a run's data and its write-up. Its `_draft/` stage, for pages not yet settled, would mark the unsettled by place instead of by property.

### Knowledge
The knowledge wiki is the purpose the pattern was first written for: sources on subjects, compiled into concept, entity and overview pages. It is Meta's default, and [[Wiki Pages]] sets out its pages. Reference material such as datasheets and manuals behaves differently inside it, as [[Reference Material in a Module]] sets out.

[^karpathy-uses]: [[llm-wiki (Clipping)#The core idea]].
