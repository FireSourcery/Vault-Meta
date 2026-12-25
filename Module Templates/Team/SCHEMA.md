---
type: schema
description: "What each folder of the Marketing module holds and how its wiki pages are written."
---

# Marketing module · schema

The structure and conventions of this module: what each folder holds and how its pages are written. It holds for any person or tool working here. Claude's instructions are in the module's `CLAUDE.md`, which loads this file.

This file sits in the module's folder, beside `wiki/`, and paths here start at that folder. `wiki/` is the module's wiki: an Open Knowledge Format bundle, with its originals in `_raw/` and one folder per type of page.

## What it is
The marketing team's wiki: products, customers, the market, and published material. It is a team wiki as [[LLM Wikis by Purpose]] describes it, leaning to static reference: most of what arrives is spreadsheets and documents, and most of what it keeps is one accurate page per product, customer and competitor.

It is one module of an Obsidian vault: a folder with its own git repository, used inside a vault or cloned on its own, at whatever path suits that vault.

## Folders
| Path | Holds | Who writes |
|---|---|---|
| `wiki/_raw/Products/` | Product spreadsheets (`.xlsx`, `.csv`), spec sheets, price lists. Every version is kept, named with its date: `2026-12-01 Product list.xlsx` | As received. Never edited, renamed or deleted |
| `wiki/_raw/Customers/` | Customer lists and records. Sensitive: ingested only when asked | As above |
| `wiki/_raw/Market/` | Competitor material, market research | As above |
| `wiki/_raw/Collateral/` | Brochures, decks, published copy | As above |
| `wiki/sources/` | One page per spreadsheet or document version, in folders that mirror `wiki/_raw/`: what it covers, its date, and what changed from the version before | Claude |
| `wiki/entities/` | One page per product or model (`product`), with its specs as properties; customers, distributors and competitors (`organization`, with `role: customer`, `distributor` or `competitor`); trade shows and launches (`event`) | Claude |
| `wiki/concepts/` | Segments, positioning, messaging, pricing rules | Claude |
| `wiki/synthesis/` | The product line overview and the market overview | Claude |
| `wiki/analyses/` | Competitor comparisons, pricing analyses | Claude |
| `wiki/.index.md` | For Claude: every wiki page with its one-line description, as plain text, generated from the pages. Its frontmatter holds the wiki's `name` | A script |

**More folders can be added under `wiki/`** beside these when it makes sense, such as for a kind of page that none of them holds. Ask the user for permission first. Once added, a folder gets its row in this table and its line in `tree.txt`.

The same folders as a tree, for tools that build them: `tree.txt`, in the module's folder. Git keeps no empty folders, so the template ships none.

Brand assets live in the team's Branding module, beside this one. Pages link them rather than copy them.

## Static information
- The latest spreadsheet is the source of truth. A product page's properties match it.
- When a new version arrives, its source page lists what changed, and the product pages are updated to match. Earlier versions stay in `wiki/_raw/Products/`, and the source page of a replaced version takes `status: deprecated`.
- Product properties take their names from the spreadsheet's column headers. When the first spreadsheet is ingested, they become a `Product` class in `Meta/Classes/`, and product pages carry `fileClass: Product.class` ([[Classes and Templates]]).
- [[Marketing Dashboard]] shows the products as a table, which is the spreadsheet view in Obsidian.

## Pages
- Every page carries a `type` and a one-line `description`. Nothing in `wiki/_raw/` is a page: a spreadsheet or a document is kept as it came.
- `status` says how far a page can be relied on: `draft`, `stable`, or `deprecated` for one kept only for links and history. A page whose content stops being current on a known date, such as a price list with an end date, carries that date in `stale_after`.
- Customer pages hold business facts only: the company, what it bought, its region, and dates. Contact details and anything about individual people stay in `wiki/_raw/Customers/`.
- Every claim cites its source and that source's date.

## Checks
Lint looks for product pages that disagree with the latest spreadsheet, discontinued products still named in collateral, and the same customer under two names.

The full rules for writing pages, and the templates and classes they use, are in Meta's folder ([[Knowledge Objects]]), not here.
