# Meta

The shared core of an Obsidian vault that Claude Code helps keep. It holds the rules Claude follows, the templates, classes, and Bases those rules name, the default domain hubs, the wiki tools, and two Claude Code plugins. Every vault clones it as `Meta/`, or maps it from wherever it sits.

**Setup:** `vault-plugin/README.md`, and `vault-default/README.md` for the default vault. **What each folder in Meta holds:** `SCHEMA.md`. **The rules themselves:** `CLAUDE.md` and `Claude/`.

## Three features
| Feature | What it gives you | Where in Meta | Design notes, in `Docs/`   |
|---|---|---|---|
| **LLM wiki** | Claude compiles the sources you drop into `raw/` into a linked wiki: a page per source, concept and named thing, each with footnote citations, a visual layer above the prose, and a one-line description. An index lists every page for Claude, and a Dashboard lists them for you | `Claude/` rule files, `Claude/Wiki Layout/` tools, the wiki templates, the `Wiki …` Bases and explorers, the plugin's `/ingest`, `/ask`, `/tidy` | *LLM Wikis by Purpose* |
| **Modular vault** | One Obsidian vault, many git repositories. Each module (a domain, a team wiki, a subject) has its own history and origin, so it can be cloned onto another machine, shared with a team, mapped into a project or an agent, or opened as a vault of its own. Your personal records get a module of their own, with a private origin, and it can be the default vault for sessions that nothing else maps | `Module Templates/`, the setup script (`vault_setup.py vault` and `mount`), the `vault-default` plugin, Bases that filter from the module's own root | *Modular Vault*, *Vault Packaging Comparison*, *Modular Vault Constraints*, *Vault Outside Sessions* |
| **Object notes** | Typed records such as a person, a meeting, an account or a project. Each type is a template, a Fileclass class and a Base, paired by name, so notes are made, checked and listed the same way | `Templates/`, `Classes/`, `Bases/` | *Object Notes* |

## What each vault keeps for itself
| Kept by the vault or the machine, not Meta | Why |
|---|---|
| The root `CLAUDE.md` | Your folders, your modules, you. It imports Meta's shared rules with one line |
| `.claude/settings.json` | The vault's absolute path (`VAULT_ROOT_DIR`), written nowhere else in a Root Vault. A module vault opened on its own has it in `settings.local.json` instead (below) |
| `.obsidian/` | A new vault's comes from MetaVault, the starter; then it is yours |
| `Meta/Claude/Wiki Layout/wiki-layout.toml` | Which wiki folders this vault has. Git ignores it; copy `wiki-layout.example.toml` to start |
| Your own domain hubs | Made from `Templates/Domain.template.md`, in any folder. Meta ships default hubs in `Domains/` |
| `VAULT_DEFAULT_DIR`, in your user settings | Which folder is the default vault on this machine, usually your Personal module |
| A workspace's or module vault's `CLAUDE.local.md` and `settings.local.json` | The modules it maps, Meta among them, and a module vault's own absolute path. `vault_setup.py mount` writes them on each machine; keep them out of git |
| The outer folders: `Inbox/`, `Daily/`, `Thinking/`, `Projects/` … | Features some rules use. Keep the ones you want, in the vault's own repository or none |

## One vault, many repositories
```mermaid
flowchart LR
  ide(["A Claude session<br/>in a code project"])
  lost(["A session in a folder<br/>nothing maps"])
  subgraph main["Your main vault"]
    direction TB
    mM["Meta/"]
    mC["Coding/"]
    mT["Acme/Marketing/"]
    mP["Personal/<br/>the default vault"]
  end
  subgraph origins["One origin per repository"]
    direction TB
    oM[("Meta")]
    oC[("Coding")]
    oT[("Marketing")]
    oP[("Personal<br/>private")]
  end
  subgraph laptop["Your laptop's vault"]
    direction TB
    lM["Meta/"]
    lC["Coding/"]
  end
  subgraph team["A teammate's vault"]
    direction TB
    tM["Meta/"]
    tT["Marketing/"]
  end
  ide -.->|"maps"| mC
  lost -.->|"default"| mP
  mM <--> oM
  mC <--> oC
  mT <--> oT
  mP <--> oP
  oM <--> lM
  oC <--> lC
  oM <--> tM
  oT <--> tT
  classDef meta fill:#e9ddff,stroke:#7b4fd6,color:#222
  classDef coding fill:#d7f3f7,stroke:#1f9bb0,color:#222
  classDef team fill:#ffe6cc,stroke:#d9822b,color:#222
  classDef personal fill:#ffd9d9,stroke:#d14b4b,color:#222
  class mM,oM,lM,tM meta
  class mC,oC,lC coding
  class mT,oT,tT team
  class mP,oP personal
```

| What you see | What it means |
|---|---|
| Meta in every vault | The rules, templates and tools reach every vault in step, through one origin |
| `Acme/Marketing/` in yours, `Marketing/` in your teammate's | The same module, under a different parent: each vault puts a module wherever it likes, and both clones push to and pull from one origin |
| Coding on the laptop, Marketing left off | Each machine clones only the modules it needs |
| Personal only in your main vault | Your records have a private origin, and reach only the machines you choose |
| The session in a code project | It maps just the Coding module, and sees nothing else of the vault |
| The session that nothing maps | No guide, repository or vault claims its folder, so the `vault-default` plugin points it at the default vault to file in |

## The vault around Meta
`◆` marks a git repository of its own. The vault's own repository ignores each of them.

```
my-vault/                       one Obsidian vault · your own repository, or none
├─ CLAUDE.md                    your guide: imports Meta/CLAUDE.md, then adds your folders
├─ .claude/settings.json        VAULT_ROOT_DIR and the vault plugin
├─ .obsidian/                   copied once from MetaVault, the starter
│
├─ Meta/                      ◆ this repository: the same in every vault
│
├─ Knowledge/                 ◆ module: sources on any subject without a module of its own
├─ Coding/                    ◆ module: one domain
│  ├─ CLAUDE.md  SCHEMA.md        its guide and its structure
│  ├─ Inbox/                      quick captures, filed like chat input
│  ├─ raw/                        sources, never edited
│  ├─ Thinking/                   your own ideas on the domain
│  └─ wiki/                       sources/ entities/ concepts/ analyses/ meetings/
│                                 the index (for Claude) and the Dashboard (for you)
├─ Acme/Marketing/            ◆ module: a team wiki, shared with the team
│
├─ Personal/                  ◆ module: a wiki of your own records, with a private origin;
│                                 the default vault, through VAULT_DEFAULT_DIR
│
└─ Inbox/ Daily/ Thinking/      the outer folders: optional features you keep or leave out
   Projects/ People/ Todo/ …
```

---

## Why Meta exists
A vault that Claude helps keep needs three things to agree: the rules Claude follows, the templates and classes those rules name, and the tools and Bases that check and show the result. One change to how wiki pages are laid out once touched four templates, the `/ingest` command, thirteen Bases and a rule file at the same time. Kept in separate places, those parts drift apart, and a second machine could pull new templates beside an old command. Meta keeps them in one repository, so they change together and reach every vault in step. Personal notes stay out of it entirely. How it is packaged is in *Modular Vault*, and the layout it was weighed against in *Vault Packaging Comparison*.

## An LLM wiki
The wiki follows Andrej Karpathy's LLM Wiki pattern[^karpathy]. You collect sources, Claude reads each one once and writes or updates the pages it bears on, and the wiki becomes a lasting artifact instead of something re-derived for every question. Meta adds the conventions that make it hold up at scale:

- Every page has a one-line `description`, and a script writes a plain-text index from them that Claude reads first.
- Claims cite their sources in footnotes.
- Concept, synthesis and analysis pages put a visual layer (diagrams, tables, formulas) above the prose, and concept, synthesis and entity pages end with a trailer of connections and sources. A `---` separates each part, so the Slides plugin shows one page per part.
- A page is either sourced synthesis or Claude's own analysis, never a mix.

*LLM Wikis by Purpose* shows how the same pattern serves a personal wiki of records, a knowledge wiki and a team wiki, and what changes between them: what counts as a source, who reviews, and who may see it.

## A modular vault
Three tools each draw a boundary. Obsidian's vault decides which links resolve. A Claude Code session decides which guides load and which files it can reach. A git repository decides what shares a history and what can be cloned. A modular vault draws them separately: one Obsidian vault around everything, one repository per module, and a session per task.

A **module is the unit of sharing**, like a repository or a notebook:

- Another machine clones only the modules it needs.
- A team shares its wiki as a module.
- A **workspace**, a project's or an agent's folder, maps only the modules it uses. A session in a firmware repo can map the Coding module and see nothing else, and an agent harness can give each agent its own set. `vault_setup.py mount` writes the guide imports and folder access into the workspace's own local files.
- A module with a wiki can open on its own, as a **module vault**, with no **Root Vault** (the vault that hosts the modules) on the machine. `mount` maps Meta into it from wherever Meta sits, read only, or the module vault holds its own clone of Meta, which also gives Obsidian Meta's templates, classes and Bases. Claude then compiles the module's wiki there, as it would in the Root Vault.
- Your personal records, such as health, money and home, form a Personal module whose origin stays private. It can also be the **default vault**: a session started in a folder that no guide, repository or vault maps is pointed at it by the `vault-default` plugin, and files there by its guide, or queues captures in its `Inbox/`.

The terms, workspace, module vault and Root Vault among them, are defined in *Modular Vault*. Because a module may sit at a different path in each vault, its Bases filter by paths from the module's own root and its links are name links. *Modular Vault Constraints* records what Obsidian, Claude Code and git each allow. *Vault Outside Sessions* covers sessions started in workspaces, module vaults, and the default vault.

## Object notes
Some notes are writing, read from top to bottom. Others are records, where the properties are the point. Meta treats records as typed objects. Each type has a template (an empty note of the type), a class for the Fileclass plugin (its fields, types and options), and a Base (a table of every note of the type), paired by name. The class's frontmatter is the schema's only copy, and the template and the class can each be derived from the other. Entity pages are where the two halves meet: wiki pages about named things that also have a class. *Object Notes* compares the classes with CMS content types and sketches the agent commands still to build.

## Reading the rules
The rules are written in the voice of the vault's owner: "I" and "my" mean whoever owns the vault that imports them. Each vault's own guide adds its folders and modules, and where it differs from Meta's rules, the vault's guide wins. Rule files in `Claude/` are read only when their task comes up, as the table in `CLAUDE.md` lists. The notes in `Docs/` are records, not rules. They explain why things work as they do, and a rule wins wherever a record disagrees.

## Status
Meta has been built and used in one vault since November 2026, and it is still changing. Some notes link to examples that stay in the author's vault and aren't published, so they show as unresolved links. No note links to a decision record: those are logs, kept in each vault. Running it needs Obsidian, with the community plugins listed in `obsidian-plugins.json`. It also needs Claude Code, git, and Python 3.11 or later for the scripts.

## License
MIT: see `LICENSE`.

[^karpathy]: Andrej Karpathy, *LLM Wiki*, an idea file published as a GitHub gist: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
