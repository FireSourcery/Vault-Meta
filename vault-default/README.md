# vault-default plugin

A default vault folder for sessions that belong nowhere. When a session starts in a folder that nothing maps, and `VAULT_DEFAULT_DIR` names an existing folder, a session-start hook tells Claude that folder's path, and to file there by its guide, as a session in that vault would. Queueing captures in its `Inbox/` instead is an option. It is a second plugin in Meta's marketplace, `modular-vault`, beside the `vault` plugin, so it can be on in every session without bringing the vault's routines along.

How the hook decides, check by check, with an example to try: [Default vault selection](docs/default-vault-selection.html), a page to open in a browser.

## Where it sits in vault selection
A session takes its vault storage from the first of these that applies:

```mermaid
flowchart LR
  G["1 · Guide here or above?<br/>yes → <b>the vault it names</b>"] -->|"no"| R["2 · .git here or above?<br/>yes → <b>the repo's folders</b>"]
  R -->|"no"| V["3 · Inside a vault?<br/>yes → <b>that vault</b>"]
  V -->|"no"| D["4 · VAULT_DEFAULT_DIR a folder?<br/>yes → <b>filed by its guide</b>"]
  D -->|"no"| N["5 · <b>No vault storage</b>"]
  classDef plugin fill:#2e6f8e,stroke:#2e6f8e,color:#ffffff
  class D plugin
```

1. **A guide** maps a folder to a vault: `CLAUDE.md`, `CLAUDE.local.md` or `.claude/CLAUDE.md` in the folder or any folder above it. `vault_setup.py mount` writes a `CLAUDE.local.md` that imports a vault's modules (the `vault` plugin's README); a project's own guide maps its folder to the project. Your own `~/.claude/CLAUDE.md` doesn't count, since every session loads it.
2. **A repository**, a `.git` in the folder or above, keeps its own folders, even with no guide.
3. **A vault**, a `Meta/CLAUDE.md` in the folder or above, keeps the folders inside it.
4. **This plugin** names the default folder, to file in by its guide like any other vault, or to queue captures in its `Inbox/` (below). It names the folder rather than loading its guide, so nothing from the default enters the session until something is filed there.
5. **Nothing:** the session runs as usual, and nothing is set aside for a vault session to file.

Settings alone map nothing. `additionalDirectories` grants access to folders, and `env.VAULT_ROOT_DIR` tells the `vault` plugin's scripts which vault to use when they don't run inside one, but a folder with settings and no guide still reaches step 4. Its settings can only pick another default or none, or turn on Inbox queueing (below).

## Turn it on
1. Set the default folder in the `env` block of your user settings (`~/.claude/settings.json`), usually one module of your vault:
   ```json
   { "env": { "VAULT_DEFAULT_DIR": "<absolute path to the default vault folder>" } }
   ```
2. With Meta added as a marketplace (the `vault` plugin's README), install the plugin at user scope and turn it on:
   ```
   claude plugin install vault-default@modular-vault --scope user
   claude plugin enable vault-default@modular-vault --scope user
   ```

Without `VAULT_DEFAULT_DIR`, or when it names no existing folder, the hook does nothing.

## Queue captures in the Inbox instead
By default, Claude files in the default folder as a session in that vault would: it reads the folder's `CLAUDE.md`, and Meta's shared rules when it finds them, and follows them. It finds Meta mapped into the default folder (`VAULT_META_DIR` in the `env` block of its `.claude/settings.local.json`, as `vault_setup.py mount` writes for a module vault), else the nearest `Meta/` in that folder or above it. To have it queue captures in the folder's `Inbox/` instead, for a vault session to file later as Meta's Inboxes rules describe, set `VAULT_DEFAULT_FILING` in the same `env` block:
```json
{ "env": { "VAULT_DEFAULT_FILING": "inbox" } }
```
Any other value, or none, files by the guide. A folder can set it too, in its `.claude/settings.local.json`.

## Opt a folder out, or pick another default
Set `VAULT_DEFAULT_DIR` in the folder's `.claude/settings.local.json`: to `""` for no default, or to another folder. Settings layer, so the folder's value wins over the user one. Opting out turns off only step 4: a folder that a guide, repository or vault maps keeps that mapping.

## Tests
```
python -I -m unittest discover -s tests
```
