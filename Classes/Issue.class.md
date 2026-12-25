---
type: class
tags:
  - class
created_by: claude
icon: circle-dot
version: "2.0"
base: "[[Meta/Bases/Issue.base]]"
template: "[[Meta/Templates/Issue.template.md]]"
baseFile: Meta/Bases/Issue.base
newNotes:
  - name: Issue
    folder: Inbox
    template: Meta/Templates/Issue.template.md
fieldsOrder:
  - status
  - kind
  - priority
  - assignees
  - project
  - parent
  - blocked_by
  - domain
  - repo
  - url
  - due
  - closed
  - description
fields:
  - name: status
    id: i3s7t2
    type: Select
    options:
      sourceType: ValuesList
      valuesList:
        "1": open
        "2": active
        "3": on-hold
        "4": completed
        "5": not-planned
        "6": duplicate
    path: ""
  - name: kind
    id: k8n4d1
    type: Select
    options:
      sourceType: ValuesList
      valuesList:
        "1": bug
        "2": feature
        "3": task
    path: ""
  - name: priority
    id: p2r9y6
    type: Select
    options:
      sourceType: ValuesList
      valuesList:
        "1": urgent
        "2": high
        "3": medium
        "4": low
    path: ""
  - name: assignees
    id: a5g1n8
    type: MultiFile
    options: {}
    path: ""
  - name: project
    id: j7p3c4
    type: File
    options: {}
    path: ""
  - name: parent
    id: e6p2r5
    type: File
    options: {}
    path: ""
  - name: blocked_by
    id: b4k9d3
    type: MultiFile
    options: {}
    path: ""
  - name: domain
    id: d1m8n7
    type: MultiFile
    options: {}
    path: ""
  - name: repo
    id: r6e3p9
    type: Input
    options: {}
    path: ""
  - name: url
    id: u9r2l5
    type: Input
    options: {}
    path: ""
  - name: due
    id: q4d7u1
    type: Date
    options: {}
    path: ""
  - name: closed
    id: c2l5s8
    type: Date
    options: {}
    path: ""
  - name: description
    id: x8d3s6
    type: Input
    options: {}
    path: ""
---

# Issue.class

An issue: one bug, feature or task, tracked until it closes, modelled on GitHub Issues. Where a project note is a coversheet that's rewritten as the work changes, an issue is mostly its **thread**: a running conversation of dated comments from everyone working on it, kept in order and never edited by anyone but each comment's writer. Its template is [[Issue.template|Issue]].

## Guide
### When to Make One
- **One note per bug, feature or task that is tracked until it closes.**

### Where One Lives
- **With its work:** beside its project's coversheet, or where its module's `SCHEMA.md` puts issues.
- **One with no home yet starts in `Inbox/`,** and is filed from there.

### Writing One
- **A bug's report says what happened, what was expected, and how to make it happen again.**

## Fields
| Field         | Holds                                                                                                                                                      |
| ------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `status`      | `open`, `active` or `on-hold` while the issue is open; `completed`, `not-planned` or `duplicate` once closed, which are GitHub's three reasons for closing |
| `kind`        | GitHub's issue type: `bug`, `feature` or `task`                                                                                                            |
| `priority`    | The values of GitHub's default Priority field                                                                                                              |
| `project`     | The project the issue belongs to, as a GitHub issue belongs to a milestone or project                                                                      |
| `parent`      | The issue this one is a sub-issue of. An issue's own sub-issues show in its Relationships table                                                            |
| `blocked_by`  | Issues that must close before this one can. The issues it blocks show in its Relationships table                                                           |
| `url`         | The same issue on GitHub or another tracker, when there is one                                                                                             |
| `closed`      | The day it closed, so the Base can list what closed recently                                                                                               |
| `description` | One line on what's wrong or wanted, which the Base and wiki indexes show                                                                                   |

Labels are tags: `tags` holds them, as on any note.

## Sections
The `##` headings every note of this type has, in this order, and what each holds. What they hold is specified here; the template carries the headings and, at most, hints in comments.

| Section | Holds |
|---|---|
| *(top)* | A `> [!summary]` callout: the issue in two or three sentences, why it matters and where it stands. Written when the issue is opened; Claude keeps it current whenever it updates the issue. Under it, **the report**: what's wrong or wanted, as first seen, like a GitHub issue's opening post. Corrected, not rewritten: what's learned since goes in the analysis |
| `## Analysis` | Claude's analysis, rewritten in place as it develops: candidate causes or designs, the evidence for and against each, what's ruled out, and what would settle it, citing the runs and notes it draws on. With several candidates, it leads with a table of them and their standing. Each revision gets a one-line comment in the thread, so the thread keeps its history |
| `## Tasks` | The work, as a checklist |
| `## Relationships` | [[Issue Relationships.tracker.base]]: its sub-issues, the issues it blocks, and every note that links to it, such as a test run or a commit note |
| `## Thread` | Last, so it grows at the end of the note: the conversation, oldest first, one callout per comment, `> [!comment] Name · YYYY-MM-DD`, or `> [!claude] YYYY-MM-DD` for Claude. Nobody edits another's comment. Status changes, commits and pull requests get a one-line comment, and the comment that closes the issue says why: what fixed it, or `Duplicate of [[…]]` |

## Formulas
What the type's Base and the trackers and explorers that list it compute. Each expression lives in its Base; this says what it gives.

| Formula | Base | Gives |
|---|---|---|
| `status_icon` | [[Meta/Bases/Issue.base\|Issue]] | An icon for `status`: 🟢 open, 🔵 active, ⏸️ on-hold, ✅ completed, ⚪ not-planned, 🔁 duplicate, ❔ anything else |
| `priority_rank` | [[Meta/Bases/Issue.base\|Issue]] | `priority` as a number to sort by: 0 urgent, 1 high, 2 medium, 3 low, 4 none |
| `recently_closed` | [[Meta/Bases/Issue.base\|Issue]] | Whether `closed` is within the last 14 days |
| `relation` | [[Issue Relationships.tracker.base\|Issue Relationships.tracker]] | How a listed issue relates to the issue showing the tracker: `Sub-issue` when its `parent` names it, `Blocking` when its `blocked_by` does, else `Mention` |

> [!example]- Expressions, read from the Bases
> ```dataviewjs
> await dv.view("Meta/Classes/scripts/formula-expressions")
> ```

## Every issue
![[Issue.base]]

Fileclass ignores this text. How classes, templates and Bases fit together: [[Classes and Templates]].
