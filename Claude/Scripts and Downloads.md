---
type: agent-context
fileClass: Agent Context.class
created: 2026-11-21
domain:
  - "[[AI.domain]]"
description: "Writing a reusable script or downloading files for a vault task"
tags: []
created_by: claude
---

# Scripts and Downloads

Part of [[CLAUDE]]. Read it before writing a reusable script or downloading files for a vault task, and follow it as you follow CLAUDE.md.

## Where they go
- Inside the vault from the start, next to the work they serve. Never the session scratchpad or anywhere else under `C:\Users\…\AppData`.
- Scripts go in a `scripts/` folder beside the feature: `Resources/Accounts/scripts/`, `Projects/Logo/scripts/`.
- Downloaded files go in a folder named for what they are, beside the notes that use them: `Resources/Accounts/icons/`, `Resources/Accounts/covers/`.
- Never a dot-folder. Those hold only what can be rebuilt or lost.

## Downloads
- Keep one set of files: as they came, converted only when Obsidian can't display the format (ICO to PNG, for example).
- Keep a second "originals" copy only when it differs from what the notes use, such as a full-size file beside a compressed one.

## The scratchpad
Only for checks that are thrown away as soon as they're done. Anything I might want to see, rerun or keep goes in the vault.
