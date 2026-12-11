# Dev Team module

The development team's wiki: its meetings, decisions, work in progress, and how the team works. It is a team wiki as [[LLM Wikis by Purpose]] describes it, leaning to ongoing progress: most of what arrives is meetings and threads, and most of what it produces is decisions, owners and a current status.

## Which guide to follow
| Your session | Follow |
|---|---|
| The vault's own guide, headed "Vault guide for Claude", is also in your context | That guide, with this file for what is particular to this module |
| Started elsewhere, with this folder added | This file |
| Started in this folder, with Meta's shared rules in your context but not the Root Vault's guide (a module vault) | This file and Meta's rules, as a vault's own guide: compile the wiki as Meta's rules say |

## Layout
| Path                                                                       | Holds                                                                                                                           | Who writes                                             |
| -------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------ |
| [[Dev Team Board]] | Kanban: Backlog, To Do, In Progress, Waiting, Done. One card per piece of work, with its owner and a link to where it came from | The team. Claude adds cards from follow-ups when asked |
| `Meetings/`                                                                | One note per meeting, from `Meta/Templates/Meeting.template.md`: attendees, notes, follow-ups as tasks                          | Whoever runs the meeting                               |
| `raw/Transcripts/`                                                         | Meeting transcripts, as received                                                                                                | Never edited, renamed or deleted                       |
| `raw/Threads/`                                                             | Exported chat threads and emails                                                                                                | As above                                               |
| `raw/Tickets/`                                                             | Exported issues                                                                                                                 | As above                                               |
| `raw/Specs/`                                                               | Specs and design documents, as received                                                                                         | As above                                               |
| `wiki/sources/`                                                            | One page per transcript, thread or spec: its decisions, actions, owners and open questions, with dates                          | Claude                                                 |
| `wiki/decisions/`                                                          | One page per decision (`type: decision`): what, why, who decided, when, and what it replaces                                    | Claude. Never rewritten                                |
| `wiki/entities/`                                                           | People and their roles (who owns what), components, products, vendors                                                           | Claude                                                 |
| `wiki/concepts/`                                                           | Processes and runbooks: release, review, testing, build                                                                         | Claude                                                 |
| `wiki/synthesis/`                                                          | The team's status: in progress, blocked, recently decided, as of a date                                                         | Claude, weekly                                         |
| `wiki/analyses/`                                                           | Comparisons and proposals                                                                                                       | Claude                                                 |

## After a meeting
1. The meeting note exists in `Meetings/`, or its transcript in `raw/Transcripts/`.
2. A transcript gets a source page: decisions, actions with owners, open questions, each citing where in the transcript it was said.
3. Each decision gets its own page in `wiki/decisions/`. A decision that changes an earlier one is a new page whose `replaces` names the earlier one.
4. Each follow-up becomes a card in To Do on [[Dev Team Board]], with its owner and a link back, or stays as a task under the meeting note's Follow-ups.
5. Owners, roles and the status overview are updated.

## Rules
- Every claim cites its source with date and author: the meeting, the thread, the ticket.
- Decisions are replaced, never rewritten.
- The status overview says "as of" a date, and is rewritten rather than appended to.
- Personnel matters stay out of this module.
- Once the module is shared, changes arrive as a branch for the module's owner to review before they merge. Until then the vault's owner reviews.
- Find things in [[Dev Team index]] first: every page with its one-line description, as plain text. [[Dev Team Dashboard]] shows the same pages through a Base, which only Obsidian can display.
- Lint looks for cards in In Progress or Waiting whose links haven't changed in two weeks, decisions that contradict each other, owners who have left, and specs replaced without a decision saying so.
