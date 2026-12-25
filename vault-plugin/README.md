# vault plugin

The modular vault's plugin: the routines `/ingest`, `/process-inbox`, `/ask`, `/tidy` and `/weekly-review`, and the setup script. It lives in Meta, the core that every vault clones or maps, and Meta is its marketplace, `modular-vault`: add the Meta folder, or Meta's repository, as a marketplace. Why it is packaged this way: *Modular Vault* and *Vault Packaging Comparison*, in `Meta/Docs/Modular Vault/`. The same marketplace holds a second plugin, `vault-default`, which gives sessions that nothing maps a default vault folder: its [README](../vault-default/README.md).

## Set up a vault on a new machine
A new vault can instead start from [MetaVault](https://github.com/FireSourcery/MetaVault), a starter with Meta as a submodule: its README has the steps. For a vault that already exists:
1. Clone Meta into the vault folder as `Meta/`, and beside it the modules this machine uses.
2. Run the setup script:
   ```
   python -I Meta/vault-plugin/scripts/vault_setup.py vault <vault folder>
   ```
   It writes the root guide `CLAUDE.md`, which imports Meta's shared rules, where it is missing; the vault keeps its own Obsidian settings. It sets `VAULT_ROOT_DIR` (removing an old `VAULT_DIR`), the marketplace and the plugin in `.claude/settings.json`.
3. In the vault folder, install and turn on the plugin:
   ```
   claude plugin install vault@modular-vault --scope project
   claude plugin enable vault@modular-vault --scope project
   ```

## Obsidian plugins
A vault's `obsidian-plugins.json`, at its root, lists the community plugins turned on in its `.obsidian/`, each with its version and GitHub repo. MetaVault, the starter, keeps the one a new vault begins with, beside each plugin's settings (`data.json`) and no plugin code. Run from the vault root:

- **After changing the plugins** (turning one on or off in `.obsidian/community-plugins.json`, or updating one):
  ```
  python -I Meta/vault-plugin/scripts/plugin_manifest.py export
  ```
  It reads the `.obsidian/` of the vault you run it in (`--from` names another) and writes that vault's `obsidian-plugins.json` (`--out`). Names and versions come from the plugins installed there, else in `--vault`, else `$VAULT_ROOT_DIR`. Repos come from Obsidian's community plugin list. A plugin outside that list is named in the output: set its `repo` in the manifest by hand, and the next export keeps it. The export also names any settings file that holds a filled-in key, token, secret or password, and then exits 1: clear it before you commit.
- **Install them into a vault**, from its own `obsidian-plugins.json` unless `--manifest` names another:
  ```
  python -I Meta/vault-plugin/scripts/plugin_manifest.py install <vault folder> [--manifest FILE] [--enable] [--force] [--dry-run]
  ```
  Each plugin comes from its GitHub release at the recorded version, as Obsidian installs it; settings already there are kept. Plugins already at that version are skipped unless `--force`. `--enable` also turns them on.

A plugin you have patched loses the patch when it is installed again, as with any update: re-apply the patch afterwards.

## Map modules into a workspace or a module vault
`examples/` holds a configuration for each place a session starts: a project workspace, an agent workspace, a module vault and an unmapped folder. Which to use, and where each file goes: *Vault Outside Sessions*, in `Meta/Docs/Modular Vault/`. A project workspace needs no `mount`: it adds the folders by hand and imports nothing, so its own guide comes first.

A session started outside the Root Vault gets a module's guide through an `@` import and its files through `additionalDirectories`. Claude Code expands no variables in either, so the script resolves each folder and writes the paths out. The target is a **workspace** (a project's or an agent's folder) or a **module vault** (a module with a wiki, opened on its own); both terms, and *Root Vault*, are defined in *Modular Vault*, in `Meta/Docs/Modular Vault/`.

1. Run, naming the modules the target reads:
   ```
   python -I <Meta>/vault-plugin/scripts/vault_setup.py mount TARGET MODULE [MODULE ...] [--vault ROOT_VAULT] [--meta META] [--plugin] [--notes-only] [--dry-run]
   ```
   | Case | Command |
   |---|---|
   | A workspace reads Meta and a module of the Root Vault | `mount <agent folder> Meta Personal` |
   | A module vault maps Meta from where it sits | `mount <module vault> Meta` |
   | A module vault holds its own clone of Meta | `mount <module vault> Meta --meta <module vault>/Meta` |
   | A workspace reads a module cloned outside any Root Vault | `mount <agent folder> Meta D:/repos/Coding` |
   | A folder uses only the notes system, such as an agent's memory or a project's documentation | `mount <folder> Meta --notes-only` |
2. Start an interactive session in TARGET and approve the imports once. Until then, print-mode runs (`claude -p`) skip them.

### What it finds
| Argument | Resolves to, the first that applies |
|---|---|
| **TARGET** | A workspace, or a module vault: a folder holding a `CLAUDE.md` and a `wiki/` folder |
| **`Meta`** | `--meta`, else `$VAULT_META_DIR`, else the Meta that holds the script you ran, else the Root Vault's `Meta/`. A `--meta` folder without a `CLAUDE.md` stops the command |
| **A path**, absolute or starting with `.` | That folder, which must hold a `CLAUDE.md`. Its import is labelled with the folder's name. A path to a Meta, a folder holding `CLAUDE.md` and `vault-plugin/`, is mapped as `Meta` is, and must agree with `--meta` and `$VAULT_META_DIR` |
| **Any other name** | The folder of that name directly under the Root Vault that holds a `CLAUDE.md`, else the one such folder a level further down (`FireSourcery/Personal`), skipping dot-folders |
| **The Root Vault** | `--vault`, else the Root Vault that holds the script you ran, else `$VAULT_ROOT_DIR`, else `VAULT_ROOT_DIR` in the `env` block of TARGET's `.claude/settings.local.json`. Each must be a Root Vault, a folder holding `Meta/CLAUDE.md` and a `CLAUDE.md` that imports `@Meta/CLAUDE.md`, and not TARGET itself |

Only names other than `Meta` need a Root Vault, so a module vault that maps only Meta needs none on the machine. A folder holding a clone of Meta beside other clones, such as `D:/repos/`, isn't a Root Vault, since no guide there imports Meta's.

### What it writes
| Where | What |
|---|---|
| `CLAUDE.local.md` | One block of its own, replaced on each run; text outside it is kept. It holds a table of local paths, then an `@` import of each module's guide. The table's rows: TARGET as its own vault root, when it is a module vault that maps Meta; the Root Vault, when one is used (below); the folder that a path starting `Meta/` means, when Meta is mapped; and each other module |
| `additionalDirectories` | Each module folder outside TARGET. The folders an earlier run imported, and any folder inside the Root Vault, are replaced; others are kept |
| `deny` | `Edit` on Meta's folder, so Meta is read only here, a clone inside TARGET included; and, when a Root Vault is used, its project-relative `Read` and `Edit` denies, such as `Read(/Private/)`, rewritten as absolute rules. Rules its settings already write with an absolute path (`//…`) aren't carried: add the ones TARGET needs by hand. An earlier run's Meta deny is replaced; a deny added by hand is kept |
| `env`, in a module vault that maps Meta | The **module vault marker**: `VAULT_ROOT_DIR` is TARGET and `VAULT_META_DIR` is Meta's folder. The vault scripts read it and treat TARGET as the vault root, never the Root Vault in the user settings. A later run that doesn't map Meta removes it, unless `VAULT_ROOT_DIR` names another folder |
| With `--plugin` | Meta's folder declared as the marketplace, and this plugin turned on. Without Meta among the modules, it does nothing and says so |
| With `--notes-only` | In `CLAUDE.local.md`, Meta's import is `SCHEMA.md` in place of `CLAUDE.md`: what a note carries, the note types and their classes, without the vault's rules. A Meta without a `SCHEMA.md` stops the command; without Meta among the modules, it does nothing and says so |

The `additionalDirectories`, `deny`, `env` and `--plugin` rows are in `.claude/settings.local.json`. Both files, as written for a project workspace, an agent workspace and a module vault with Meta mapped or cloned: `examples/mount/`.

**A Root Vault is used** when `--vault` names it, a name resolves under it, or a mapped folder, Meta among them, sits inside it. One that is only found, such as an unrelated `$VAULT_ROOT_DIR` while a module vault maps its own clone of Meta, is neither named in the block nor fenced. A module vault that takes only Meta from a Root Vault is fenced, but its block doesn't name the Root Vault.

### When it stops
`mount` writes nothing, and says why, when:
- TARGET isn't a folder, or is a Root Vault or sits inside one, whose guide already loads Meta. A TARGET that holds its own clone of Meta, its guide not importing Meta's, is allowed.
- `--vault` names TARGET, or a folder that isn't a Root Vault.
- `--meta` holds no `CLAUDE.md`.
- A path names a Meta that `--meta` or `$VAULT_META_DIR` contradicts, or two paths name two Metas.
- A name needs a Root Vault and none is found, or the name is in two places under it. When none is found, the error names each candidate passed over, and why.
- No module is named.
- The used Root Vault's own `.claude/settings.json` isn't valid JSON: it holds the denies `mount` carries over.

A module that isn't found is reported and skipped. A malformed `settings.local.json` is kept as `.bak` and replaced.

### Run it again after something moves
The paths are written out, so they go stale when Meta, the Root Vault or a module moves: run `mount` again. A run replaces what an earlier one wrote, wherever those modules were, and keeps what was added by hand; with nothing changed, it changes nothing. A `.claude/vault.json` from an earlier version is no longer read.

Both files belong to the machine: keep them out of git. When TARGET is in a git repository, `mount` warns about each of the two files that git doesn't ignore, saying to add it to `.gitignore`; it doesn't edit `.gitignore` itself. The module templates' `.gitignore` lists both.

## Tests
```
python -I -m unittest discover -s tests
```
