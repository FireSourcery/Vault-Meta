# Meta module · schema

The structure of the core that every vault built on Meta shares. Claude's instructions, the shared rules, are in `CLAUDE.md`, which loads this file.

## What it is
The framework of a modular Obsidian vault: the rules Claude follows, the templates and classes they name, the Bases that show the notes, the module templates, the wiki tools, the vault plugin and the design notes. What it is for, and the vault around it: `README.md`. It is one git repository, cloned as `Meta/` into a Root Vault or a module vault, or mapped from where it sits; either way, a path starting `Meta/` means Meta's folder.

## Folders
| Folder                  | What lives there                                                                                                                                                                                                                                                       | Who writes it                                                                                        |
| ----------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| `Claude/`               | Rule files (`type: agent-context`): parts of the shared rules that are read only when their task comes up, listed in `CLAUDE.md`                                                                                                                                       | Edit only when asked                                                                                 |
| `Claude/Wiki Layout/`   | The wiki tools (covers, figures, indexes), an example page, and `wiki-layout.example.toml`. Each vault copies that file to `wiki-layout.toml`, its own settings, which git ignores. How to draw a visual layer is the rule file [[Visual Layers]]                      | Me and you                                                                                           |
| `Templates/`            | Note templates, each named `<Name>.template.md` ([[Classes and Templates]])                                                                                                                                                                                            | Use them; edit only when asked                                                                       |
| `Classes/`              | One `<Name>.class.md` per class: the fields of one kind of note, for the Fileclass plugin ([[Classes and Templates]])                                                                                                                                                  | Me and you. You derive a class from its template, or the reverse, as [[Classes and Templates]] says. |
| `Bases/`                | Database views (`.base` files): an object type's Base, `<Name>.base`, filtering by `type`; the wiki-wide `Wiki …` Bases; and the lenses (`Wiki Lens`, `Wiki … Lens`) that a module's Dashboard and category pages embed. How to write them: [[Base Filters and Views]] | Edit only when asked                                                                                 |
| `Domains/`              | The default domain hubs (`<Domain>.domain.md`), `Domain Lens.base`, the views each hub embeds, and `Domains.md`, which explains domains and lists every hub. A vault's own hubs can sit in any folder                                                                  | Me and you. New domains only when I ask                                                              |
| `Docs/`                 | Design notes (`type: doc`) on how a modular vault works, published with Meta, such as [[Modular Vault]]. Records, not rules                                                                                                                                            | Me and you                                                                                           |

## Packaging and setup
- `vault-plugin/`: the vault plugin: its commands, skills and scripts, the setup script among them, and `examples/`, a configuration for each place a session starts
- `vault-default/`: the default-vault plugin, a session-start hook for sessions that nothing maps
- `.claude-plugin/`: `marketplace.json`, which makes Meta the `modular-vault` marketplace
- `example.obsidian/`: the Obsidian settings a new vault starts from
- `obsidian-plugins.json`: the manifest of the community plugins turned on in `example.obsidian/`, written by a script
- `Module Templates/`: the folders a new module starts from (`Subject/`, `Team/`, `Dev Team/`, `Personal/`), and `Generic Knowledge SCHEMA.md`

What a new vault or module is built from, kept apart because few sessions touch it. Edit only when asked, except `Module Templates/`, which we both write. How each works: `vault-plugin/README.md`, and `vault-default/README.md` for the default-vault plugin.
