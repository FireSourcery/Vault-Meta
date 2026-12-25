---
type: note
created: 2026-12-11
domain:
  - "[[AI.domain]]"
tags:
  - vault-design
created_by: claude
---

# Knowledge - Domain

A module template for one knowledge domain, such as electric motors or programming: sources on the domain and a wiki compiled from them. A subject the owner also practises, a hobby or a course, starts from `Subject/` instead, and a subject too small for a module stays in the vault's central wiki.

Its files use `Generic` as the module's name, because `Knowledge Dashboard` and `Knowledge index` already name the central wiki's pages, and file names are unique across the vault.

## Making a module from it
1. Copy this folder without this note to where the module goes, named for the domain: `Motor/`.
2. Replace `Generic` with that name everywhere, file names included: `Motor Dashboard.md`, `[[Motor.domain]]`, and `name: Motor` in `wiki/.index.md`.
3. In `wiki/SCHEMA.md`, say what the domain covers under "What it is", and what its sources and entities are in the `wiki/_raw/` and `wiki/entities/` rows.
4. Create the folders in `tree.txt`, or let them appear as notes are filed. `wiki/` is already here: it is the module's wiki, an Open Knowledge Format bundle, with its originals in `wiki/_raw/` ([[Type First Layout]]).
5. Set it up as [[Domain Folders]] says for a new domain folder: its hub, its line in `wikis`, its line on [[Knowledge Dashboard]]. Then `wiki_index.py --apply` writes its index into `wiki/.index.md`. The Dashboard is already here and lists the folder it sits in, so it needs no path.
6. Make the folder a git repository, then add it to the vault as a submodule (`git submodule add <origin> <folder>`) or list it in the vault's `.gitignore`, as the vault's other modules are.
