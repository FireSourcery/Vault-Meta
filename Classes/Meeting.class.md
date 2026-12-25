---
type: class
tags:
  - class
created_by: claude
icon: calendar-clock
version: "2.0"
baseFile: Meta/Bases/Meeting.base
base: "[[Meta/Bases/Meeting.base]]"
template: "[[Meta/Templates/Meeting.template.md]]"
newNotes:
  - name: Meeting
    folder: Inbox
    template: Meta/Templates/Meeting.template.md
fieldsOrder:
  - kind
  - scheduled
  - timeEstimate
  - status
  - priority
  - projects
  - attendees
  - contexts
  - reviewed
fields:
  - name: kind
    id: t9f5gk
    type: Input
    options: {}
    path: ""
  - name: scheduled
    id: rvmzfq
    type: DateTime
    options: {}
    path: ""
  - name: timeEstimate
    id: hy5gqe
    type: Number
    options: {}
    path: ""
  - name: status
    id: vkqhcv
    type: Input
    options: {}
    path: ""
  - name: priority
    id: u2a9q8
    type: Input
    options: {}
    path: ""
  - name: projects
    id: guaft8
    type: MultiFile
    options: {}
    path: ""
  - name: attendees
    id: 6nehxp
    type: MultiFile
    options: {}
    path: ""
  - name: contexts
    id: m4p817
    type: Multi
    options: {}
    path: ""
  - name: reviewed
    id: b4hgcl
    type: Boolean
    options: {}
    path: ""
---

# Meeting.class

A meeting note: when it is, who comes, which projects it serves, and whether its notes have been reviewed. The fields match TaskNotes' own, so TaskNotes can show meetings with tasks. Its template is [[Meeting.template|Meeting]]; [[Meeting Wizard.template|Meeting Wizard]] is the Templater version that names the note `YYYY-MM-DD Title`.

## Guide
### When to Make One
- **One note per meeting.** A new one starts in `Inbox/`.

## Fields
| Field | Holds |
|---|---|
| `kind` | `One-on-One`, `Team Meeting`, `Client Meeting`, `Interview`, `Presentation`, `Workshop`, `Conference` or `Brainstorming` |
| `reviewed` | Ticked once every follow-up is a task or a project |

## Sections
The `##` headings every note of this type has, in this order, and what each holds. What they hold is specified here; the template carries the headings and, at most, hints in comments.

| Section | Holds |
|---|---|
| `## Notes` | What was said and decided |
| `## Follow-ups` | A checklist, one item per follow-up, until each becomes a task or a project |

## Formulas
What the type's Base and the trackers and explorers that list it compute. Each expression lives in its Base; this says what it gives.

No Base computes a formula for this type yet.

## Every meeting
![[Meeting.base]]

Fileclass ignores this text. How classes, templates and Bases fit together: [[Classes and Templates]].
