---
description: Compile a source from raw/ (or a URL) into the wiki
argument-hint: <file in raw/, a URL, or a note I name>
---

Ingest this into the wiki: $ARGUMENTS

1. **Check it's allowed.** The wiki compiles from `raw/`, URLs, and notes I explicitly name. Stop and tell me if the target is in `Projects/` or `Todo/`, has `status: draft`, or is material this vault's `CLAUDE.md` sends to another vault.
2. **Get the source.** If it's a URL, save a clean markdown copy to the top of `raw/` first (use the `defuddle` skill if it's available), with the URL and today's date in its properties. Never modify or rename anything in `raw/` once it's saved.
3. **If it's one of my notes:**
   - A Thinking note, or a write-up of my ideas (such as one in `Content/Originals/`), is ingested because I named it. Ingest it like any source from step 4 on, with me as its `source_author` and the note itself as its `source`, and attribute every claim taken from it to me. In a thread, take claims only from `## Captures` and my plain-text replies, never from `> [!claude]` callouts. Leave the note where it is (skip step 8).
   - A `Daily/` note isn't summarized into the wiki, and wiki pages don't link it: the mapping runs from my notes to the wiki. Never edit it; skip to step 10 and list the pages it bears on.
   - My notes are never ingested unless I name them, so a folder you ingest skips any of mine inside it. For a Thinking note you come across, add the pages it bears on to its `topics` property instead.
4. **Read** the whole source, then read the wiki's index, as this vault's `CLAUDE.md` describes it, to see what the wiki already covers.
5. **Summarize** it in a source page using `Meta/Templates/Source Summary.template.md`: a short abstract, key points, concepts touched, and a link back to the raw file in the `source` property. Put the page where this vault's `CLAUDE.md` places source pages, judged by where step 8 will file the source; without a rule, that's `wiki/sources/<Source Title>.md`. For a whole folder, follow `CLAUDE.md` on one page or one per file. If it doesn't say and the folder holds more than about 20 files, ask first.
6. **Update concept and entity pages** in `wiki/concepts/` and `wiki/entities/`. Read each type's class first, `Meta/Classes/Abstract/Concept.class.md` and `Meta/Classes/Abstract/Entity.class.md`, and revise existing pages rather than duplicating.
   - Create a concept page only for a concept that deserves one (use `Meta/Templates/Concept.template.md`).
   - Create an entity page only when the entity is central to this source, or appears in two or more (use `Meta/Templates/Entity.template.md`). Otherwise mention it in plain text. A name that two or more saves link also earns a page.
   - Cite the source page for every claim you add, in the page layout and citation style this vault's `CLAUDE.md` sets (a footnote, `claim[^label]`, if it sets none), and never cite a synthesis or an analysis as evidence.
7. **Flag contradictions** with existing pages in a `> [!question]` callout on both pages. 
8. **File the source** as this vault's `CLAUDE.md` describes for `raw/` (for example, from the top of `raw/` into its publisher or kind subfolder). If it describes no filing, leave the source where it is. Never rename it.
9. **Index** every new page as this vault's `CLAUDE.md` says: a one-line `description`, then the index script if the vault has one, or a line in a hand-written index. Keep a log only if `CLAUDE.md` asks for one.
10. Report what you created and changed as a list of `[[links]]`.
