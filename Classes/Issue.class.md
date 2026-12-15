---
type: class
tags:
  - class
created_by: claude
icon: circle-dot
version: "2.0"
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

The fields of an issue: one bug, feature or task, tracked until it closes, modelled on GitHub Issues. Where a project note is a coversheet that's rewritten as the work changes, an issue is mostly its **thread**: a running conversation of dated comments from everyone working on it, kept in order and never edited by anyone but each comment's writer. Its template is [[Issue.template|Issue]].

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

## An issue note
- **The opening post**, under the properties: what's wrong or wanted. It's the one part rewritten as understanding improves, as a GitHub issue's description is edited.
- **`## Tasks`**: the work, as a checklist.
- **`## Relationships`**: [[Issue Relationships Lens.base]], which lists its sub-issues, the issues it blocks, and every note that links to it, such as a test run or a commit note.
- **`## Thread`**, last, so it grows at the end of the note: one callout per comment, `> [!comment] Name · YYYY-MM-DD`, or `> [!claude] YYYY-MM-DD` for Claude. Status changes, commits and pull requests get a one-line comment, and the comment that closes the issue says why.

## Where an issue lives
- With its work: beside its project's coversheet, or where its module's `SCHEMA.md` puts issues.
- One with no home yet starts in `Inbox/`, and is filed from there.

## Every issue
![[Issue.base]]

Fileclass ignores this text. How classes, templates and Bases fit together: [[Classes and Templates]].
