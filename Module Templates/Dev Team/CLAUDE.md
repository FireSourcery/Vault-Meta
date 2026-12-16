# Dev Team module

The development team's wiki: its meetings, decisions, work in progress, and how the team works. It is a team wiki as [[LLM Wikis by Purpose]] describes it, leaning to ongoing progress: most of what arrives is meetings and threads, and most of what it produces is decisions, owners and a current status.

## Which guide to follow
| Your session | Follow |
|---|---|
| The vault's own guide, headed "Vault guide for Claude", is also in your context | That guide, with this file for what is particular to this module |
| Started elsewhere, with this folder added | This file |
| Started in this folder, with Meta's shared rules in your context but not the Root Vault's guide (a module vault) | This file and Meta's rules, as a vault's own guide: compile the wiki as Meta's rules say |

## Layout
| Path               | Holds                                                                                                                           | Who writes                                             |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------ |
| [[Dev Team Board]] | A Base board of every issue and project under `wiki/`, one card each, in columns by `status`; dragging a card sets it          | Nobody: it updates itself                              |
| `Inbox/`           | Quick captures, such as a meeting's notes, filed by `/process-inbox`                                                            | The team                                               |
| `wiki/meetings/`   | One page per meeting, from `Meta/Templates/Meeting.template.md`: attendees, notes, decisions, follow-ups. Its own source of truth: the page is the record | Claude, from a meeting's notes in `Inbox/` or its transcript |
| `wiki/issues/`     | One page per bug being fixed, an Issue note from `Meta/Templates/Issue.template.md`: its work as tasks under `## Tasks`, its conversation under `## Thread`. Its own source of truth | The team, and Claude when asked                        |
| `wiki/projects/`   | One page per project or backlog, a Project note from `Meta/Templates/Project.template.md`, its work as tasks under `## Next actions`. Its own source of truth | The team, and Claude when asked                        |
| `raw/Transcripts/` | Meeting transcripts, as received                                                                                                | Never edited, renamed or deleted                       |
| `raw/Threads/`     | Exported chat threads and emails                                                                                                | As above                                               |
| `raw/Tickets/`     | Exported issues                                                                                                                 | As above                                               |
| `raw/Specs/`       | Specs and design documents, as received                                                                                         | As above                                               |
| `wiki/sources/`    | One page per transcript, thread or spec: its decisions, actions, owners and open questions, with dates                          | Claude                                                 |
| `wiki/decisions/`  | One page per decision (`type: decision`): what, why, who decided, when, and what it replaces. Its own source of truth          | Claude. Never rewritten                                |
| `wiki/entities/`   | People and their roles (who owns what), components, products, vendors                                                           | Claude                                                 |
| `wiki/concepts/`   | Processes and runbooks: release, review, testing, build. A bug under investigation is an issue, not a concept                  | Claude                                                 |
| `wiki/synthesis/`  | The team's status: in progress, blocked, recently decided, as of a date                                                         | Claude, weekly                                         |
| `wiki/analyses/`   | Comparisons and proposals                                                                                                       | Claude                                                 |

The same folders as a tree, for tools that build them: `tree.txt`. Git keeps no empty folders, so the template ships none.

## After a meeting
1. A meeting arrives as its notes in `Inbox/`, or as a transcript in `raw/Transcripts/`.
2. Claude writes its page in `wiki/meetings/`, from the Meeting template: attendees, notes, decisions, actions with owners, open questions. From notes, the page is the record; from a transcript, each point cites where in the transcript it was said.
3. Each decision gets its own page in `wiki/decisions/`. A decision that changes an earlier one is a new page whose `replaces` names the earlier one.
4. Each follow-up becomes a task on the issue or project it belongs to, with its owner and a link back; a bug no issue covers yet gets a new issue. Or it stays as a task under the meeting page's Follow-ups.
5. Owners, roles and the status overview are updated.

## Rules
- A page's `type` says whether it is a record or compiled. Meeting, decision, issue and project pages are records, their own source of truth, and other pages cite them as they cite a source page; source, entity, concept, synthesis and analysis pages are compiled and cite their sources ([[Access First Wiki Layout]]).
- Every claim cites its source with date and author: the meeting, the thread, the ticket.
- Decisions are replaced, never rewritten.
- The status overview says "as of" a date, and is rewritten rather than appended to.
- Personnel matters stay out of this module.
- Once the module is shared, changes arrive as a branch for the module's owner to review before they merge. Until then the vault's owner reviews.
- Find things in [[Dev Team index]] first: every page with its one-line description, as plain text. [[Dev Team Dashboard]] shows the same pages through a Base, which only Obsidian can display.
- Lint looks for active issues whose pages haven't changed in two weeks, decisions that contradict each other, owners who have left, specs replaced without a decision saying so, and pages of a compiled type that cite no source.
