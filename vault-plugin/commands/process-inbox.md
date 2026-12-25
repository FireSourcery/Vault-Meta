---
description: File everything in Inbox/ and each module's Inbox/, sort quick thoughts into threads, and work through threads waiting on Claude
---

Process my captures, following `CLAUDE.md` and the `obsidian-markdown` skill. If the vault's `CLAUDE.md` lists a Thinking Threads rule file under "Read when the task comes up", read that file first: it sets out the thread steps below, the capture conventions, and where the sort log is. Without it, skip every thread step.

1. **Gather** what's waiting:
   - every note in `Inbox/`, apart from a standing capture list such as `Inbox/Jots.md`
   - the bullets in that capture list
   - new bullets under `## Thinking` in `Daily/` notes, from the last day in the sort log on (check that day again for bullets added since). With no log entry yet, ask which days to start from.
   - Thinking notes whose `stage` asks Claude to act, as the thread rules say (such as `Reply` and `Develop`)
   - `Clippings/`, if this vault's `CLAUDE.md` asks `/process-inbox` to triage it
   - every note and file in each module's `Inbox/`. Find the modules from the vault's `CLAUDE.md`, never by searching the vault for `Inbox/` folders, which could reach a folder kept from Claude

   If all of it is empty, say so and stop.
2. **Decide where each note belongs:**
   - `Thinking/` if it's my own idea, analysis or conclusion that isn't a project yet (keep my wording exactly)
   - `Projects/` if it serves an active project (check what's there first). Temporary references go here too, linked from the project note.
   - `Areas/` for ongoing responsibilities, `Resources/` for vetted reference material
   - `Todo/` for transient to-dos: add the items to the right list (such as `Todo/Shopping List.md`) instead of keeping a separate note
   - `raw/` only for a source worth keeping and ingesting later
   - a module's wiki, formalized as the Inboxes rule in `CLAUDE.md` says, if it belongs to a module (a meeting note goes to its `wiki/meetings/`)
   - for an item from a module's `Inbox/`: always as the Inboxes rule says, within that module. Writing worth keeping is formalized into its wiki, and files move to its `raw/`
   - appended to an existing note, if one already covers the idea
   - not filed here, if this vault's `CLAUDE.md` sends it to another vault: mark it for that vault
   - left in `Inbox/` and flagged, if you genuinely can't tell
3. **Decide where each bullet belongs**, as the thread rules say: a new note of its own in a topic folder (one idea per note), an existing thread's `## Captures`, a project's `## Log`, or a reminders list. Group only bullets about the same idea.
4. **Show me one table first:** each note, bullet group, thread action and clipping, with its destination, the reason, and the links you'll add. Wait for my OK.
5. **Once I approve:**
   - **Notes:** add any missing properties (`type`, `created`, `tags`; set `created_by: me` on my captures if it's missing; a note going to `Thinking/` also gets the properties of the vault's Thinking template, if it has one, at its starting stage, such as `stage: Seed`), link each note to the 1–3 most related existing notes with `[[wikilinks]]`, then move it. For reminders, add the items as checkboxes to the list, then ask before deleting the emptied capture.
   - **Module inbox items:** write the wiki pages as `Meta/Claude/Knowledge Objects.md` and each page's class say, or move the file unchanged into the module's `raw/` folder for its kind. Then remove the filed item from the Inbox.
   - **Bullets:** copy them word for word into their notes, open each with a synthesis and your first callout, and set `stage`. Move filed bullets out of the capture list. Append one line per day to the sort log.
   - **Threads:** do what each card's `stage` asks, update its synthesis, then move it as the thread rules say. A write-up joins every card at `Develop` that shares an idea, and its threads then go to the trash.
6. **Finish** with anything actionable you found (tasks, deadlines, follow-ups), each linked to its note, the cards now waiting on me (`stage: Answer`), the write-ups made and the threads they trashed, and anything waiting to move to another vault.

Never delete a note without asking, apart from threads the thread rules trash once they're written up and module inbox items filed from the table I approved. Never edit `Daily/` or `raw/`, and never edit my words in `Thinking/`.
