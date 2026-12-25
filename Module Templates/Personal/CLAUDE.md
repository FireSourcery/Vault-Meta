# Personal wiki

A wiki compiled from records about one life: health, money, home, work and correspondence. It is the personal kind of wiki in [[LLM Wikis by Purpose]]: the same raw sources, wiki pages and rules as a knowledge wiki, about a person instead of a subject. A session that also has the vault's guide follows it; this file adds what is particular to this wiki.

> [!warning] Ingesting means sending
> Whatever Claude reads here goes to the model's provider. A record that must never be read belongs in a private folder that the vault's settings keep Claude out of, not in `wiki/_raw/`.

Its structure and conventions are in `wiki/SCHEMA.md`, loaded here:

@wiki/SCHEMA.md

If the schema isn't in your context, read `wiki/SCHEMA.md` before anything else. A session that added this folder from another project doesn't load its imports.

Paths in this file and in the schema are relative to this module's folder, wherever it sits; a path starting `Meta/` is in Meta's folder.

## Ingesting a record
1. The source page, from `Meta/Templates/Source Summary.template.md`, holds the record's facts, each with its page. Its `source` property links the file in `wiki/_raw/`, the folder the vault's rules call `raw/`.
2. The provider's or account's page gets a ledger row: date, amount, cycle, and a footnote to the source page. A possession's page gets a warranty or service row.
3. The condition, plan or policy it bears on, and the area's overview and timeline, are updated the same way.
4. Where two records disagree, a `> [!question]` callout goes on both pages.

## Rules
- The journal and thinking notes are never compiled in. They link the pages they bear on.
- Read `wiki/.index.md` first: every page with its one-line description, as plain text. A large index lists the indexes of its folders instead. [[Personal Dashboard]] shows the same pages through a Base, which only Obsidian can display.
- Lint looks for renewals due within 30 days, expiring documents (warranties, IDs), a missing month in a regular series of statements, and records that disagree.
