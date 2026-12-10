# vault plugin

The modular vault's plugin: the routines `/ingest`, `/process-inbox`, `/ask`, `/tidy` and `/weekly-review`, and the setup script. It lives in Meta, the core that every vault clones, and Meta is its marketplace, `modular-vault`: add the Meta folder, or Meta's repository, as a marketplace. Why it is packaged this way: *Modular Vault* and *Vault Packaging Comparison*, in `Meta/Design/Modular Vault/`. The same marketplace holds a second plugin, `vault-default`, which gives sessions that nothing maps a default vault folder: its [README](../vault-default/README.md).

## Set up a vault on a new machine
1. Clone Meta into the vault folder as `Meta/`, and beside it the modules this machine uses.
2. Run the setup script:
   ```
   python -I Meta/vault-plugin/scripts/vault_setup.py vault <vault folder>
   ```
   It writes, each only where missing: the root guide `CLAUDE.md`, which imports Meta's shared rules; `.obsidian/`, copied from `Meta/example.obsidian/`, with the Obsidian plugins downloaded into it (below; `--no-plugins` skips them). It sets `VAULT_ROOT_DIR` (removing an old `VAULT_DIR`), the marketplace and the plugin in `.claude/settings.json`.
3. In the vault folder, install and turn on the plugin:
   ```
   claude plugin install vault@modular-vault --scope project
   claude plugin enable vault@modular-vault --scope project
   ```

## Obsidian plugins
Meta keeps no plugin code. `Meta/example.obsidian/` holds each plugin's settings (`data.json`), and `Meta/obsidian-plugins.json` lists the plugins turned on there, each with its version and GitHub repo. Run from the vault root:

- **After changing the plugins** (turning one on or off in `example.obsidian/community-plugins.json`, or updating one in your vault):
  ```
  python -I Meta/vault-plugin/scripts/plugin_manifest.py export
  ```
  Names and versions come from the plugins installed in the vault: `--vault`, else the vault you run it in, else `$VAULT_ROOT_DIR`. Repos come from Obsidian's community plugin list. A plugin outside that list is named in the output: set its `repo` in the manifest by hand, and the next export keeps it. The export also names any settings file that holds a filled-in key, token, secret or password, and then exits 1: clear it before you commit.
- **Install them into a vault** (the setup script does this for a new vault):
  ```
  python -I Meta/vault-plugin/scripts/plugin_manifest.py install <vault folder> [--enable] [--force] [--dry-run]
  ```
  Each plugin comes from its GitHub release at the recorded version, as Obsidian installs it; settings already there are kept. Plugins already at that version are skipped unless `--force`. `--enable` also turns them on.

A plugin you have patched loses the patch when it is installed again, as with any update: re-apply the patch afterwards.

## Let an agent or project read modules
A session started outside the vault gets a module's guide through an `@` import and its files through `additionalDirectories`. Claude Code expands no variables in either, so the script resolves the vault and writes the paths out.

1. Run, naming the modules the agent or project reads:
   ```
   python -I <vault>/Meta/vault-plugin/scripts/vault_setup.py mount <agent folder> Meta Personal [--plugin]
   ```
   - **The vault:** `--vault`, else `$VAULT_ROOT_DIR`, else `VAULT_ROOT_DIR` in the `env` block of the agent's `.claude/settings.local.json`, else the vault this script sits in.
   - **A module:** the folder of that name directly under the vault root that holds a `CLAUDE.md`, else the one such folder a level further down (`FireSourcery/Personal`), skipping dot-folders. Two such folders stop the command, naming both.
   - **`--plugin`:** also declares and turns on this plugin for the agent.

   It writes `CLAUDE.local.md` (a sentence naming the vault, and one import per module found) and adds to `.claude/settings.local.json`: the module folders, and the vault's own `Read` and `Edit` denies as absolute rules. Both files belong to the machine: keep them out of git. Run it again after the vault moves or the modules change. A `.claude/vault.json` from an earlier version is no longer read.
2. Start an interactive session in the agent's folder and approve the imports once. Until then, print-mode runs (`claude -p`) skip them.

## Tests
```
python -I -m unittest discover -s tests
```
