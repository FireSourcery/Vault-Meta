---
description: Vault health check. Reports problems and fixes only what I approve
---

Run a health check on the vault. Report before changing anything.

1. **Run the mechanical checks first**, from the vault root: `python "${CLAUDE_PLUGIN_ROOT}/scripts/tidy_check.py" .` (use `python3` where `python` isn't Python 3; add `--limit 0` for full lists or `--json` for data). The script is read-only. It covers wanted pages (names several notes link to that have no page), broken links, orphans, missing properties, missing descriptions, misplaced sources, stale projects, index drift, evidence-leak candidates, done reminders, duplicate note names and alias collisions, and lists suggested links as leads. This vault's folder rules come from its `.claude/tidy-check.toml` (the script's docstring lists the settings). The report counts what those rules make by design without listing it, and names any check the settings don't configure: do those by hand, but only the ones whose convention this vault's `CLAUDE.md` uses (a vault without a hand-written index has no index drift; one without page descriptions has none missing). Take its findings as given rather than re-checking them by reading notes. If it can't run, do every check below by hand.
2. **Then make the judgment calls** the script can't:
   - **Near-duplicates**: start from its alias collisions and duplicate names, then look for the same idea under different names.
   - **Evidence leaks**: of its candidates, decide which concept pages cite an analysis as evidence. A link in `sources:` always does; a "see also" pointer doesn't.
   - **Misplaced material**: notes this vault's `CLAUDE.md` sends to another vault.
   - **Suggested links**, when the settings turn them on: pick the leads worth proposing and say why each link helps. Skip a mention that uses the name in another sense. Your own notes are only ever linked *from* a concept page (in the section the settings name), never edited. When a two-sided list disagrees, ask what the list should mean before making the sides match.

What each check looks for:
- **Orphans**: notes with no links in or out (ignore `Daily/`, `raw/`, `Meta/Templates/` and `Todo/`)
- **Broken links**: `[[links]]` to notes that don't exist
- **Near-duplicates**: notes covering the same idea under different names
- **Missing properties**: notes without `type`, `created` or `tags`
- **Stale projects**: `status: active` but untouched for 30+ days
- **Missing descriptions** (vaults whose `CLAUDE.md` gives wiki pages a `description`): pages without the one-line `description` their index Bases show
- **Misplaced sources** (vaults whose source pages mirror `raw/`): source pages that aren't at the mirror of their raw folder (or in the book folder inside it, for a raw file with several pages), cover pages whose folder moved, sources that can't be placed, and raw files with several pages but no book page to name their folder. The fix is a move through Obsidian, so links follow, or a corrected `covers` or `source`; ask before moving more than 10.
- **Index drift** (vaults with a hand-written index): wiki pages missing from `wiki/index.md`, or index entries that point nowhere
- **Evidence leaks**: concept pages that cite `wiki/analyses/` as a source
- **Done reminders**: checked items in `Todo/`, only while this vault's `CLAUDE.md` says checked items get deleted (the fix is deleting them, never archiving)
- **Misplaced material**: notes this vault's `CLAUDE.md` sends to another vault
- **Suggested links**: lists that should mirror each other but don't, page names written out without a link, your own notes no concept page links, and pages that share specific sources without linking each other

Group the findings by type with a suggested fix for each, then wait for me to pick which fixes to apply. Never delete anything except done reminders I've approved. To merge duplicates, move the content into one note and leave a link in the other until I confirm it can go.
