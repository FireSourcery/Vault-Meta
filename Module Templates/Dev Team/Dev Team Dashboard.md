---
type: dashboard
created: 2026-12-05
tags:
  - wiki
created_by: claude
---

# Dev Team Dashboard

For Claude, the same pages as plain text: `wiki/.index.md`.

The Dev Team module: its meetings, decisions and wiki, listed from each page's `description`. The lists below update themselves.

- Guide: this module's `CLAUDE.md`
- Board: [[Dev Team Board]]

## Pages
- **Issues:** Bugs being fixed, one page each in `wiki/issues/`, grouped by status. The board shows them by status too.
- **Projects:** Projects and backlogs in `wiki/projects/`.

![[Dev Team Wiki.base]]

## Open actions
> [!info] The work on each issue and project
> Each action is a task under an Issue note's **Tasks** or a Project note's **Next actions**, with a link to where it came from. **Pick one up:** add your name to its line, and a comment in the issue's `## Thread`. **Done:** tick the task; what it settled is written into the wiki, citing where it came from.

```tasks
not done
filter by function task.file.folder.includes(query.file.folder + 'wiki/')
filter by function !task.file.folder.includes(query.file.folder + 'wiki/_raw/')
group by filename
```
