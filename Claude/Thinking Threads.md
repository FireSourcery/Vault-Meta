---
type: agent-context
fileClass: Agent Context.class
created: 2026-11-24
domain:
  - "[[AI.domain]]"
description: "Sorting ## Thinking bullets or Inbox/Jots.md, or writing in a Thinking thread"
tags: []
created_by: claude
---

# Thinking Threads

Part of [[CLAUDE]]. Read it before sorting the `## Thinking` section of daily notes or `Inbox/Jots.md` (`/process-inbox` does), or before writing in a Thinking note, and follow it as you follow CLAUDE.md.

Sorting is granularizing: a day's bullets split into small notes, one idea each, filed by topic. The overview with diagrams, written for me, is [[Thinking System]]. Then we talk each one through on the [[Thinking/Thinking]] until it's written up in `Content/`, or dropped. `Thinking/` is the working directory: threads leave it once they're written up.

```
Daily/YYYY-MM-DD ## Thinking ─┐            Thinking/<Topic>/<Idea>.md
                              ├─ sort ──►  Synthesis    yours, kept current
Inbox/Jots.md ────────────────┘            ## Captures  my bullets, exact
                                           ## Thread    rounds: your callout, my reply

Board columns (stage):
  Parked │ Seed │ Answer │ Reply │ Develop ──► Content/Originals/: one write-up per idea,
                  mine    yours    yours                       then the threads go to the trash
```

## Where I capture
- **The daily note's `## Thinking` section**, the main place. The daily note never changes, so it stays the source every thread traces back to.
- **`Inbox/Jots.md`**, the backup. Bullets filed from it leave it, so it only holds what's unsorted.

| I write | You |
|---|---|
| `- idea` | file it in a thread, new or existing |
| nested `- ` | keep it with the bullet above |
| `- ? question` | open the thread at `stage: Reply`, `kind: Question`, and answer it while sorting |
| `- [[Some Project]] …` | append it word for word to that project's `## Log`, with a link to the day; no thread |
| `- [[Existing thread]] …` | add it to that thread's `## Captures`; its card stays where it is |
| `- [[A write-up]] …` | start a new thread on that idea, with the write-up in its `topics` |
| `- [ ] task` | add it to the right list in `Todo/`. While no list there can take it, list it in your report instead. |

## Sorting
- **One idea per thread.** Split a day's bullets by idea, and group only bullets about the same idea. A later bullet on an idea that already has a thread goes into its `## Captures`.
- **Topic folders.** File each thread in `Thinking/<Topic>/`, or `<Domain>/Thinking/<Topic>/` when it's clearly about a domain with a folder (`Motor/`, `Coding/`). Keep topics narrow: a folder holds a handful of closely related ideas. When an idea fits no folder, make a new one; speculative folders are fine, because I regroup them by moving or merging. The folder is the topic: never sort by a property.
- Move threads you created freely. Propose moving my own notes in your table.
- Copy each bullet word for word, nested bullets included. Never edit a daily note. Move filed bullets out of `Jots.md`.
- Name a thread after its idea in plain words, unique across the vault, and the same for a topic folder.
- Give each new thread a `kind` (below).
- Not every bullet needs questions. A passing scratch idea gets a thread at `stage: Parked`, or joins an existing thread, without an interrogation.
- Keep track in [[Sort Log]]: append one line per day or Jots run under its `## Log`, saying how many bullets went where. Sort the days after the last logged one, and check the last logged day again for bullets added since: a bullet is sorted once its exact text is in a thread's `## Captures`, a project's `## Log` or a reminders list, or the log names it. With no log entry yet, ask which days to start from.

## A Thinking note

```markdown
---
type: thinking
created: YYYY-MM-DD
stage: Answer
kind: Proposal
topics:
  - "[[Folder tree is single axis]]"
sources:
  - "[[YYYY-MM-DD#Thinking]]"
tags:
  - thinking
created_by: claude
---

# Folders by dominant identity

> [!claude] Synthesis · YYYY-MM-DD
> Two to four sentences: the idea as far as you can make it out, what's settled, what's open.

## Captures
From [[YYYY-MM-DD#Thinking|YYYY-MM-DD]]:
- file layer by dominant identity
  - linux cheetsheet -> linux/resources, when large

## Thread
> [!claude] YYYY-MM-DD
> 1. **Dominant:** does it mean thought of first, or used most?
> 2. **Exceptions:** …

1. thought of first
2. …
```

- **Synthesis:** every Thinking note starts with one, directly under its title, or at the top when it has none. It's the one callout you rewrite in place: update it whenever the thread moves, and keep it short. Mark guesses as guesses. My own notes get one too, above my text.
- **`## Captures`:** my bullets exactly as written, under a `From [[day]]:` line per source. List each source day in `sources` too.
- **`## Thread`:** your rounds go in `> [!claude] YYYY-MM-DD` callouts, added at the end. My replies are plain text. Never edit text outside your own callouts, apart from adding to `## Captures` and setting properties.
- **`topics`:** links to existing notes elsewhere in the vault that the idea bears on: concept pages, hubs, projects, design records, other Thinking notes in other topics. It shows on the board's cards, but it's for relations only: never sort by it. Notes in the same folder need no link.
- A thread you create gets `created_by: claude`. My own notes keep `created_by: me`; when you write in one, add a `## Thread` section at its end if it has none, and write only there and in its synthesis.

## `kind`: what sort of thought it is

`kind` shapes your rounds. It shows on the board's cards, but like `topics` it never decides a folder or a column.

| `kind` | It is | Your questions and replies |
|---|---|---|
| `Question` | something I'm asking | answer it, or say what would: sources to read, a study to run |
| `Claim` | something I hold true | test it: what it rests on, counter-examples, where it stops holding |
| `Proposal` | something I might do or build | options and trade-offs, and the smallest way to try it |
| `Observation` | something I noticed | what follows from it, and what it might be a case of |
| `Problem` | something that isn't working | causes before solutions |

- Set it when you sort a thread, and on your first run over a Thinking note that has none, my own included.
- When a thread changes what it is, such as a question answered into a claim, change `kind` and say so in that round.
- When an idea fits two kinds, pick the one that should shape the next round.

## `stage`: the board's columns

The column says whose move it is and what happens next. I move a card by dragging it; you move it by setting `stage`.

| `stage` | Who moves a card here | Means | You, on a run |
|---|---|---|---|
| `Parked` | either | backlog: kept for later | nothing |
| `Seed` | either; the template's default | an idea, not under discussion | nothing |
| `Answer` | you | my turn: you asked or replied | nothing |
| `Reply` | me | your turn: answer what I wrote | write a round, update the synthesis, then `Answer` |
| `Develop` | me only | your turn: write it up | a write-up (below), then trash the thread |
| `Done` | either | finished, or dropped | nothing |

- Take every card at `Develop` in the same run, so cards that share an idea are written up together.
- Only I move a card to `Develop`.
- A missing or unknown `stage` counts as `Seed`; name it in your report.
- Every Thinking note is a working note, and so is a write-up while it's `status: draft`. The wiki never cites either unless I name it for ingest ([[Knowledge Objects]]).

## A round
**Me:** I reply under your last callout, in plain text, answering by your question numbers (`1.`, `2.`). I skip what I don't care about, and add new thoughts as `-` bullets, as in the daily note. Then I drag the card to `Reply`, or to `Develop`.

**You:** one new dated callout per round:
1. **Where it stands:** one line.
2. Answers to my points by their numbers, and what follows from them.
3. New questions only where they help, numbered again from 1, shaped by the thread's `kind`.
4. When nothing is left to ask, say so and suggest `Develop`, `Parked` or `Done`.

Then update the synthesis and move the card to `Answer`.

## A write-up
`Develop` means: flesh the idea out and write it formally, as one finished piece in `Content/Originals/`. Every card at `Develop` that shares an idea goes into the same piece. It's one pass, not a loop, and what comes next, a project or anything else, is my call once it's written.

**Explore before you commit** (the key point of Matt Pocock's writing-fragments skill): first widen what could be written, then choose a structure, as two separate steps. Done together, the first outline decides what the piece is allowed to say.

1. **Gather fragments.** From each thread take my words (`## Captures`, my replies and my own text) and the notes in its `topics`. List them in a scratch list that stays out of the note: every line that might belong, kept only if it reads well on its own, in no order yet. Your callouts are only notes.
2. **Find the idea:** the one claim the fragments add up to. Title the piece with it, in plain words.
3. **Flesh it out.** Develop each point: the problem it answers, how it works, what follows, an example (from the vault where there is one), and where it stops. Where two notes are halves of one idea, join them. Link the wiki pages it bears on.
4. **Write it formally:** finished prose in paragraphs under a few headings, not fragments and not an audit of what's built. Keep my meaning: add reasoning and examples, never a different conclusion. Don't invent facts, and say when you draw on general knowledge.
5. **Lay out the page:**

   | Section | Holds |
   |---|---|
   | the title, then a `> [!claude] In short` callout | the idea in two or three sentences: the piece's synthesis, so the body needn't open by restating it |
   | `## What to take from it` | your brief analysis of the whole piece: how to use it in the vault, lessons for future projects, what you deduce or infer. Write it **last**. |
   | the body, under a few headings | the idea, fleshed out |
   | `## Open questions` | numbered, with how to pick up from here; say so when little hangs on them |
   | `## From the notes` | my words from the threads, exactly as written, under the day (or note) each came from. Because they're kept here, the threads can go. |

6. **Properties:** `type: note`, `status: draft`, `sources` (the days), `topics`, `tags: [original]`, `created_by: claude`.
7. **Trash the threads** through Obsidian once the write-up holds every word of mine from them, and turn links to them into plain names. List them in your report.

- To pick an idea up again, I write `- [[Its write-up]] …` in the daily note.
- A write-up is the stored version and stays exact. A version to share is a separate draft in `Content/Publish/<Title>/`, with its images, made only when I ask. It can drop the open questions and tidy my notes.
- The first one: [[Thoughts first, structure after]].

## The Suggestions board
> [!trial] Since 2026-11-25 #trial
> This whole section.

[[Suggestions]] holds one card per topic from outside the vault, such as a method, a framework or someone's idea, that may bear on my threads or on [[Thinking System]]. I sort the cards by dragging them; `verdict` is the column.

It runs on its own: only when I ask for a suggestions pass, never as part of `/process-inbox` or a thread's run. In a thread you may mention a card at `Maybe related` or `Research further`, but you don't add or act on cards.

- **What to add:** in a suggestions pass, cards for topics my notes touch that the vault has no note on.
- **Search first,** by name and alias. Never suggest a topic again that already has a card, whatever its verdict. A note already in the vault goes in the thread's `topics` instead.
- **A card:** `Thinking/Suggestions/<Topic>.md` with `type: suggestion`, `verdict: New`, `for` (links to the threads or notes it bears on) and a one-line `description`. Its body: a `> [!claude] Why it might relate` callout, what it is, and where to start. It's your general knowledge, so say it's unsourced.

| `verdict` | Who sets it | You, on a run |
|---|---|---|
| `New` | you | nothing |
| `Not related` | me | nothing; it stays, so you never suggest it again |
| `Maybe related` | me | nothing; you may mention it in a thread it bears on |
| `Research further` | me | in a suggestions pass, propose one to three sources in your report. Once I approve, save them to `raw/` and ingest them, then rewrite the card as the wiki page they call for ([[Knowledge Objects]]) and move it there through Obsidian, so it leaves the board |

## Provenance
- In a Thinking note, my view is `## Captures`, my plain-text replies and my own text. Every `> [!claude]` callout, the synthesis included, is yours, never my view: `/ask` says so, and `/ingest` attributes only my words to me.
- A write-up holds my idea in your wording. It isn't my view until I take it out of `status: draft`, and concept pages never cite it. An analysis is your work, like any analysis.
