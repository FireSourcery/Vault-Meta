# mount examples

What `vault_setup.py mount` writes for each kind of target, written by the script against the example vault below.

| Case | Folder | Command, run as `python -I D:/Notes/MyVault/Meta/vault-plugin/scripts/vault_setup.py …` | What to notice |
|---|---|---|---|
| Project workspace | `project-workspace/` | `mount D:/Code/firmware Coding Motor` | Module guides only: no Meta, so no Meta deny and no marker. The Root Vault's denies, since its modules are used |
| Agent workspace | `agent-workspace/` | `mount D:/Agents/researcher Meta Personal --plugin` | Meta's rules loaded and Meta read only; the vault plugin declared and turned on |
| Module vault, Meta mapped | `module-vault-mapped/` | `mount D:/Repos/Coding Meta` | The module vault marker in `env`; Meta added and read only; the Root Vault's denies, since Meta sits in it, but no row naming it, since only Meta comes from it |
| Module vault, Meta cloned | `module-vault-cloned/` | `mount D:/Repos/Motor Meta --meta D:/Repos/Motor/Meta` | No added folder, since Meta is inside the target; no Root Vault used, so neither its row nor its denies |

Each folder holds the two files `mount` writes into the target:

| Example file | Written to |
|---|---|
| `CLAUDE.local.example.md` | `<target>/CLAUDE.local.md` |
| `settings.local.example.json` | `<target>/.claude/settings.local.json` |

The files carry `.example` in their names, as `wiki-layout.example.toml` does, so Claude Code never loads them: a file named `CLAUDE.local.md` here would be read into any session that opens this folder. What each line means: the `mount` section of the plugin's [README](../../README.md).

## The example vault
```
D:/Notes/MyVault/          the Root Vault
  CLAUDE.md                imports @Meta/CLAUDE.md
  .claude/settings.json    denies Read(/Private/) and Edit(/Private/)
  Meta/                    run from here, so this is the Meta found by default
  Coding/  Motor/  Personal/
D:/Code/firmware/          a project
D:/Agents/researcher/      an agent's folder
D:/Repos/Coding/           a clone of Coding: CLAUDE.md and wiki/
D:/Repos/Motor/            a clone of Motor, holding its own clone of Meta in Meta/
```

Each target started with no `CLAUDE.local.md` or settings, so the files show only what `mount` writes. Run against a real target, `mount` keeps the text and settings already there. The paths were rewritten from a temporary folder to `D:/`; the script wrote everything else.
