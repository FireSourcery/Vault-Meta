---
type: schema
description: "What each folder of the Dev Team module holds and how its wiki pages are written."
---

# Dev Team module · schema

The structure and conventions of this module: what each folder holds and how its pages are written. It holds for any person or tool working here. Claude's instructions are in the module's `CLAUDE.md`, which loads this file.

This file sits in the module's folder, beside `wiki/`, and paths here start at that folder. `wiki/` is the module's wiki: an Open Knowledge Format bundle, with its originals in `_raw/` and one folder per type of page.

## What it is
The development team's wiki: its meetings, decisions, work in progress, and how the team works. It is a team wiki as [[LLM Wikis by Purpose]] describes it, leaning to ongoing progress: most of what arrives is meetings and threads, and most of what it produces is decisions, owners and a current status.

It is one module of an Obsidian vault: a folder with its own git repository, used inside a vault or cloned on its own, at whatever path suits that vault.

## Folders
| Path                    | Holds                                                                                                                           | Who writes                                             |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------ |
| [[KellyControls/Dev Team/Vault/Dev Team Board]]      | A Base board of every issue and project under `wiki/`, one card each, in columns by `status`; dragging a card sets it          | Nobody: it updates itself                              |
| `Inbox/`                | Quick captures, such as a meeting's notes, filed by `/process-inbox`                                                            | The team                                               |
| `wiki/_raw/Transcripts/` | Meeting transcripts, as received                                                                                               | Never edited, renamed or deleted                       |
| `wiki/_raw/Threads/`    | Exported chat threads and emails                                                                                                | As above                                               |
| `wiki/_raw/Tickets/`    | Exported issues                                                                                                                 | As above                                               |
| `wiki/_raw/Specs/`      | Specs and design documents, as received                                                                                         | As above                                               |
| `wiki/sources/`         | One page per transcript, thread or spec, in folders that mirror `wiki/_raw/`: its decisions, actions, owners and open questions, with dates | Claude                                     |
| `wiki/meetings/`        | One page per meeting, from `Meta/Templates/Meeting.template.md`: attendees, notes, decisions, follow-ups. Its own source of truth: the page is the record | Claude, from a meeting's notes in `Inbox/` or its transcript |
| `wiki/decisions/`       | One page per decision (`type: decision`): what, why, who decided, when, and what it replaces. Its own source of truth          | Claude. Never rewritten                                |
| `wiki/issues/`          | One page per bug being fixed, an Issue note from `Meta/Templates/Issue.template.md`: its work as tasks under `## Tasks`, its conversation under `## Thread`. Its own source of truth | The team, and Claude when asked                        |
| `wiki/projects/`        | One page per project or backlog, a Project note from `Meta/Templates/Project.template.md`, its work as tasks under `## Next actions`. Its own source of truth | The team, and Claude when asked                        |
| `wiki/entities/`        | People and their roles (who owns what), components, products, vendors                                                           | Claude                                                 |
| `wiki/concepts/`        | Processes and runbooks: release, review, testing, build. A bug under investigation is an issue, not a concept                  | Claude                                                 |
| `wiki/synthesis/`       | The team's status: in progress, blocked, recently decided, as of a date                                                         | Claude, weekly                                         |
| `wiki/analyses/`        | Comparisons and proposals                                                                                                       | Claude                                                 |
| `wiki/.index.md`        | For Claude: every wiki page with its one-line description, as plain text, generated from the pages. Its frontmatter holds the wiki's `name` | A script                                    |

**More folders can be added under `wiki/`** beside these when it makes sense, such as for a kind of page that none of them holds. Ask the user for permission first. Once added, a folder gets its row in this table and its line in `tree.txt`.

The same folders as a tree, for tools that build them: `tree.txt`, in the module's folder. Git keeps no empty folders, so the template ships none.

## After a meeting
1. A meeting arrives as its notes in `Inbox/`, or as a transcript in `wiki/_raw/Transcripts/`.
2. Claude writes its page in `wiki/meetings/`, from the Meeting template: attendees, notes, decisions, actions with owners, open questions. From notes, the page is the record; from a transcript, each point cites where in the transcript it was said.
3. Each decision gets its own page in `wiki/decisions/`. A decision that changes an earlier one is a new page whose `replaces` names the earlier one, and the earlier page takes `status: deprecated`.
4. Each follow-up becomes a task on the issue or project it belongs to, with its owner and a link back; a bug no issue covers yet gets a new issue. Or it stays as a task under the meeting page's Follow-ups.
5. Owners, roles and the status overview are updated.

## Pages
- Every page carries a `type` and a one-line `description`. Nothing in `wiki/_raw/` is a page: an original is kept as it came.
- A page's `type` says whether it is a record or compiled. Meeting, decision, issue and project pages are records, their own source of truth, and other pages cite them as they cite a source page; source, entity, concept, synthesis and analysis pages are compiled and cite their sources ([[Type First Layout#Live Work and Records]]).
- `status` says how far a page can be relied on: `draft`, `stable`, or `deprecated` for one kept only for links and history. A page whose content stops being current on a known date carries that date in `stale_after`.
- Every claim cites its source with date and author: the meeting, the thread, the ticket.
- Decisions are replaced, never rewritten.
- The status overview says "as of" a date, and is rewritten rather than appended to.
- Personnel matters stay out of this module.

## Changes
Once the module is shared, changes arrive as a branch for the module's owner to review before they merge. Until then the vault's owner reviews.

## Checks
Lint looks for active issues whose pages haven't changed in two weeks, decisions that contradict each other, owners who have left, specs replaced without a decision saying so, and pages of a compiled type that cite no source.

The full rules for writing pages, and the templates and classes they use, are in Meta's folder ([[Knowledge Objects]]), not here.
