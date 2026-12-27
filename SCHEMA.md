# Meta module · schema

What every vault built on Meta shares in structure: what a note carries, the types of note and where each is specified, and Meta's own folders. It holds for any person or tool. A vault's session reads it through `CLAUDE.md`, the shared rules, which loads this file. A session that uses only the notes system, to keep a knowledge base such as an agent's memory or a project's documentation, loads this file alone.

## What it is
The framework of a modular Obsidian vault: the rules Claude follows, the templates and classes they name, the Bases that show the notes, the module templates, the wiki tools, the vault plugin and the design notes. What it is for, and the vault around it: `README.md`. It is one git repository, cloned as `Meta/` into a Root Vault or a module vault, or mapped from where it sits; either way, a path starting `Meta/` means Meta's folder.

## Notes
Every note starts with these properties:

```yaml
---
type: note        # one type, from the tables under Note Types
created: YYYY-MM-DD
tags: []
created_by: claude
---
```

| Property | Rule |
|---|---|
| `type` | What the note is: one value, from [[#Note Types]] |
| `created` | The day the note was made. Classes and domain hubs leave it out |
| `created_by` | `claude` on every note you create. Never change it on my notes, which say `me` or have none |
| `fileClass` | `<Name>.class`, right after `type`, on a note whose type has a class. It binds the note to its class ([[Classes and Templates]]) |
| `status` | Maturity, in place of folder names: `draft`, `testing`, `stable`, `active`, `done`, `deprecated` |
| `updated` | On a note dated as of its last revision, such as a design note's summary or a synthesis, set when you revise it. The date goes there, never in the text, such as a callout's title |

- **Before making a note, search for an existing one,** `aliases` included, and update it instead of making a second. On trial, a concept's focused page in another domain isn't a duplicate ([[Concept.class#When to Make One]]).
- **File names are plain titles** (`Spaced Repetition.md`), unique across the vault. Daily notes and reviews use dates.
- **A note's level 1 heading follows its template:** a note gets one only if its template has one. A note made without a template takes the same test the templates do ([[Classes and Templates#Title headings]]).

## Note Types
**A type's class specifies it.** Before making or editing a note, read the class its type names and follow it as you follow this file: its subtypes, its fields, its sections, and its `## Guide`, which says when to make one and how to write it. The class also names the type's template and its Base. A class is `Meta/Classes/<Name>.class.md`, or `Meta/Classes/Abstract/<Name>.class.md` for a knowledge object.

### Knowledge Objects
What is known about a subject. A **knowledge base** is a bundle of them, laid out as [[Type First Layout]] says: a wiki, a project's documentation and an agent's memory are each one.

| `type` | A note of this type is | Class |
|---|---|---|
| `source` | One source: what it says, each fact with its place in the original | [[Source.class]] |
| `guide` | One resource, a thing that is used: what it is, how it is laid out and how to use it | [[Resource Guide.class]] |
| `person`, `organization`, `place`, `event`, `product`, `tool`, `channel`, `entity` | One named thing there is only one of: who or what it is | [[Entity.class]] |
| `concept` | One idea that many things are cases of: what it means and how it works | [[Concept.class]] |
| `synthesis` | Separate pieces or sources combined into a bigger picture | [[Synthesis.class]] |
| `analysis` | One question or thing broken down into its parts, with the reasoning marked | [[Analysis.class]] |

Which of two types a page takes, and the rules all six share: [[Knowledge Objects]].

### Other Objects
| `type`      | A note of this type is                                                  | Class               |
| ----------- | ----------------------------------------------------------------------- | ------------------- |
| `person`    | A person I know. A person the knowledge is about is an entity, above    | [[Person.class]]    |
| `project`   | An effort with a goal and an end: its coversheet                        | [[Project.class]]   |
| `idea`      | Something to make or do, not yet a project                              | [[Idea.class]]      |
| `area`      | The front page of a folder, for something ongoing                       | [[Area.class]]      |
| `issue`     | One bug, feature or task, tracked until it closes                       | [[Issue.class]]     |
| `meeting`   | A meeting: when it is, who comes, its notes and follow-ups              | [[Meeting.class]]   |
| `account`   | An account with a service                                               | [[Account.class]]   |
| `todo`      | A list of items, one line each, or a Kanban board                       | [[Todo List.class]] |
| `zettel`    | One idea, titled with the idea                                          | [[Zettel.class]]    |
| `principle` | One named design principle                                              | [[Principle.class]] |

### The Framework's Own
| `type` | A note of this type is | Specified in |
|---|---|---|
| `doc` | How part of the vault works and why: a record, never a rule | [[Doc.class]] |
| `agent-context` | A file the agent loads and follows as part of its guide | [[Agent Context.class]] |
| `class` | One type's specification | [[Classes and Templates]] |
| `domain` | A domain's hub | [[Domain Folders]] |
| `schema`, `index`, `dashboard` | A module's structure; a list of pages for the agent; a view of notes kept elsewhere | Nothing yet |

### Types Without a Class
| `type` | A note of this type is | Specified in |
|---|---|---|
| `note` | Any note no other type fits | Nothing |
| `daily`, `review` | A day's journal; a week's review | Its template in `Meta/Templates/` |
| `thinking`, `suggestion` | A thread of my own thinking; a card on the suggestions board | [[Thinking Threads]] |
| `capture`, `devlog`, `snippet`, `prompt` | A quick capture; a dev log; a code snippet; a prompt | Its template in `Meta/Templates/` |
| `decision` | One decision, replaced and never rewritten | The vault's own guide |

## Folders
| Folder                  | What lives there                                                                                                                                                                                                                                                       | Who writes it                                                                                        |
| ----------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| `Claude/`               | Rule files (`type: agent-context`): parts of the shared rules that are read only when their task comes up, listed in `CLAUDE.md`                                                                                                                                       | Edit only when asked                                                                                 |
| `Claude/Wiki Layout/`   | The wiki tools (covers, figures, indexes), example pages (a concept and an analysis), and `wiki-layout.example.toml`. Each vault copies that file to `wiki-layout.toml`, its own settings, which git ignores. How to draw a visual layer is the rule file [[Visual Layers]]                      | Me and you                                                                                           |
| `Templates/`            | Note templates, each named `<Name>.template.md` ([[Classes and Templates]]).                                                                                                                                                                                            | Use them; edit only when asked                                                                       |
| `Classes/`              | One `<Name>.class.md` per class: one type's specification, with its fields, for the Fileclass plugin, and its guide. `Abstract/` holds the general ones that others can extend: the knowledge objects and Media ([[Classes and Templates]])                                                      | Me and you. You derive a class from its template, or the reverse, as [[Classes and Templates]] says. |
| `Bases/`                | Database views (`.base` files): an object type's Base, `<Name>.base`, filtering by `type`; and the wiki-wide `Wiki …` Bases. How to write them: [[Base Filters and Views]] | Edit only when asked                                                                                 |
| `Explorers/`            | The explorers, `<Name>.explorer.base`: Bases that list the folder of the page that embeds them, subfolders included. `Wiki.explorer` and `Wiki ….explorer`, which a module's Dashboard and category pages embed; `Image`, `Scripts`, `Doc`, `Project`, `Webmark` and `Media`, for any folder; and `Area.explorer`, which every area note embeds. Each but `Area` sits beside its page to copy, `<Name>.explorer.md`. Also the trackers, `<Name>.tracker.base`: Bases that list the notes that link the page that embeds them. `Issue Relationships.tracker`, which every issue embeds; `Backlinks.tracker`, which every wiki entity and concept embeds under `## Links`; and `Save.tracker`, the Instagram, Pinterest, X and YouTube saves that name a wiki page. How to write them: [[Base Filters and Views]] | Edit only when asked                                                                                 |
| `Domains/`              | The default domain hubs (`<Domain>.domain.md`), `Domain.tracker.base`, which each hub embeds, and `Domains.md`, which explains domains and lists every hub. A vault's own hubs can sit in any folder                                                                  | Me and you. New domains only when I ask                                                              |
| `Docs/`                 | Design notes (`type: doc`) on how a modular vault works, published with Meta, such as [[Modular Vault]]. Records, not rules                                                                                                                                            | Me and you                                                                                           |

## Packaging and setup
- `vault-plugin/`: the vault plugin: its commands, skills and scripts, the setup script among them, and `examples/`, a configuration for each place a session starts
- `vault-default/`: the default-vault plugin, a session-start hook for sessions that nothing maps
- `.claude-plugin/`: `marketplace.json`, which makes Meta the `modular-vault` marketplace
- `Module Templates/`: the folders a new module starts from (`Knowledge/`, `Subject/`, `Team/`, `Dev Team/`, `Personal/`)

What a new vault or module is built from, kept apart because few sessions touch it. Edit only when asked, except `Module Templates/`, which we both write. How each works: `vault-plugin/README.md`, and `vault-default/README.md` for the default-vault plugin.
