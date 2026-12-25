---
type: doc
fileClass: Doc.class
created: 2026-12-25
updated: 2026-12-25
aliases:
  - Type First vs Domain First
tags:
  - vault-design
created_by: claude
description: The ideas the vault's folder layouts turn on, where each now lives, and the ideas from the layout research that no rule uses yet.
status: stable
domain:
  - "[[AI.domain]]"
inputs:
  - "[[Type First Layout]]"
  - "[[Structure First Layout]]"
  - "[[LLM Wikis by Purpose]]"
  - "[[llm-wiki (Clipping)]]"
  - "[[knowledge-catalogokfSPEC.md at main (Clipping)]]"
---

# Layout Research Takeaways

> [!abstract] Summary
> The conclusions of the vault's layout research: two studies, a survey of 27 repositories, an example Open Knowledge Format (OKF) bundle, and the layouts drafted from them. **A folder level does one job, frontmatter carries what changes, and an index or a view carries every other arrangement.** The layouts that came of it are [[Type First Layout]], for a wiki, and the folder map in [[CLAUDE]], for the vault's root. This note keeps the reasoning and findings that neither repeats, and lists the ideas no rule uses yet.

## Quick Reference

### Ideas the Layout Turns On
| Idea | Where it lives now |
|---|---|
| **A folder level does one job.** Seven jobs, told apart by renaming the folder and seeing what breaks | [[#Folders]] |
| **An axis earns a folder only when a tool or a rule acts on it.** Every other axis is a property, shown through a Base | [[#Root Layout]] |
| **A path holds only values that are single, stable and always known.** A note's type qualifies; its status and topic don't | [[Type First Layout#Folders]] |
| **Frontmatter carries what changes:** whether a page is finished, current, checked and sourced | [[Type First Layout#Frontmatter]] |
| **A folder still does what frontmatter can't: one rule protects everything under it.** That is why `_raw/` stays a folder | [[Type First Layout#Folders]] |
| **An index is read before the pages** | [[Knowledge Objects#Descriptions and indexes]] |
| **The tree is the one arrangement that reads without Obsidian,** and the one Claude reads | [[Structure First Layout#How much the tree still matters]] |
| **A wiki fed by live work holds content of its own,** not only a view of its sources | [[#Module Layout]] |

### Ideas No Rule Uses Yet
| Idea | Status | Detail |
|---|---|---|
| `verified`: who checked a page, which gives it a trust tier | Left out when OKF was adopted | [[#Frontmatter and Views]] |
| A deny rule or a hook that enforces "never edit an original" | Unused: the rule holds by its text alone | [[#Folders]] |
| A map file from roles to folder names | Unused | [[#Other Systems]] |
| Dates on a fact, and a mark on every claim | Partly: syntheses and analyses mark inferred claims | [[#Frontmatter and Views]] |
| A review gate on what an agent writes | Named for team wikis in [[LLM Wikis by Purpose]] | [[#Team Vaults]] |
| Ingesting only what changed, and a sanitize step for restricted originals | Unused | [[#Team Vaults]] |
| Typed links, and a summary in every folder | Partly: `replaces`, and `.index.md` per folder on trial | [[#Other Systems]] |

## Folders

### The Jobs a Folder Does
| Job | The folder says | Rename it and | Example |
|---|---|---|---|
| Key | Which one it is | Lookups by path fail | `entities/`, a date folder |
| Module | What it is part of | Every full name changes | A project's own folder |
| Divider | Where to look | Nothing should break | A numbered or grouping folder |
| Scope | These rules apply below | The rule stops applying | `_raw/`: never edited |
| State | Where the item stands now | Nothing, since items move through it | An inbox, an archive |
| Unit | This folder is one thing | The thing is renamed | A page with its attachments |
| Workplace | The shape of the work | The plan changes | A project template |

Key, module and divider are the owner's definitions. The rename test and the other four jobs are a study's reading of published examples, and no source lists all seven together.

### Working Rules for a Folder Level
1. **One job per level.** Decide whether a level is a key, a module or a divider, and don't mix jobs among siblings.
2. **Keys** take only values that are single, stable and always known. Topic and status stay out.
3. **Modules** read aloud with dots. If a step isn't "part of" the one before, it isn't a module.
4. **Dividers** are marked to look different, such as with a number prefix, and kept out of anything that reads paths.
5. **State** prefers a property. As folders, it sits at the top level, where a move is easy to see.
6. **Two values that vary independently** become properties or tags, never nested folders.

The jobs layer: scope or state at the top, modules in the middle, keys at the bottom where a set is uniform. These are Claude's working rules, untested.

#### Type earns the folder because the most rules act on it.
A note has one `type`, known when the note is made and never changed, which is what a path segment needs to serve as a key. The type already picks the note's template, class, Base and row in `SCHEMA.md`, so one folder stands for all of them. An access folder holds an attribute instead: `raw/` says "kept as received", which is true of a transcript and a datasheet alike.

> [!warning] Type is an attribute too
> A type folder works only while each note has exactly one lasting type. Where notes often have two, a property with a view per type fits better, as in Steph Ango's vault[^kepano].

#### Type as a property alone was set aside because Claude reads files, not Bases.
With type only in a property, the tree shows nothing and every listing needs a view.

#### A divider isn't free.
On disk it is still a path segment, so anything that reads the path makes the label part of a key or a name. Next.js and Visual Studio each added a grouping folder that stays out of the name: a route group is left out of the URL, and a solution folder has no folder on disk[^nextjs]. A vault's links name a note without its folder, so a divider is safe there until a Base, a script or a rule reads the path, as the wikis' Bases and commands do (inferred).

#### A module name isn't a boundary.
Parnas defined a module by the design decision it hides from the others, and held that hierarchy and clean decomposition are independent[^parnas]. A folder named as a module names its contents and hides nothing.

#### Nothing enforces "never edit an original" yet.
`_raw/` gives the rule one path, and the vault's settings deny no path under it. A deny pattern on `_raw/`, or a hook, would be the first enforcement.

### What Studies Found
| Finding | From |
|---|---|
| Retrieval time and success depend on a folder's size and its depth. Folders averaged 2.86 levels deep and about 12 files each | 296 people retrieving 1,131 files[^bergman] |
| People preferred folders to tags, and tags were slower and less successful | Two user studies and a retrieval test[^tags] |
| People make dividers by hand: "aa" in front of a name, or a number | A 14-person study[^folders14] |
| Developers' own packages beat every random grouping on cohesion, and they avoided large reorganizations even where the measures could improve | 233 releases of 10 Java systems[^paixao] |
| Two folders deep and fewer than ten entries each: the only advice on width and depth among the systems surveyed | Letta Code[^letta] |
| A flat type layout reached about 19 top folders | obsidian-second-brain[^osb] |

The two retrieval studies were read as abstracts, and the small studies show what people do, not how common it is.

## Frontmatter and Views

### What Carries Each Fact About a Note
| A fact about a note | Carried by |
|---|---|
| Which wiki it belongs to | The top folder: a module |
| What kind of note it is | A type folder, and `type` |
| That it must never be edited | A folder acting as a scope: `_raw/` |
| Whether it is finished or current | `status`, `stale_after` |
| Who wrote it, and who checked it | `created_by`; `verified` in OKF |
| Where each claim comes from | `sources`, and a footnote on the claim |
| Any other grouping | An index or a saved view |

#### Status doesn't belong in an address, because it changes.
Tim Berners-Lee advises leaving topic and status out of a web address, and says the creation date is safe[^cool]. A note that keeps one path from its first draft to its retirement breaks no link. Whether `Workbench/` and `_raw/Archive/` give way to `status` is still open ([[Type First Layout#Open]]).

#### `Inbox/` is the one state that has to be a folder.
A capture has no type yet, so no type folder can hold it. Every other state has a note to carry it.

### Trust and Provenance Below the Page
| Idea | Seen in | Against the vault today |
|---|---|---|
| `verified`: who confirmed a page and when. A reader derives a tier: unverified, machine-confirmed or human-reviewed | OKF §5.2 | No field. Open: whether a person sets it in Obsidian, or the merge that approves a branch |
| Signals are stored, never a score, since a score is subjective and goes stale | OKF | Followed |
| A mark on each claim: extracted, inferred or ambiguous, with a ledger of human reviews | obsidian-wiki[^ow] | Syntheses and analyses mark their own claims ([[Knowledge Objects]]); other pages don't |
| Links the agent guessed are tagged inferred, with a confidence score | llm-wiki-agent[^lwa] | Unused |
| Dates for when a fact became true and stopped being true | Graphiti[^graphiti] | `stale_after` dates a page, not a fact |
| Every stored fact is timeless, dated or a pointer | obsidian-second-brain[^osb] | Unused |

#### Trust and freshness each read from one comparison.
Who is in `verified`, whether `stale_after` has passed, what `status` says: no folder and no lookup. `stale_after` is an absolute instant, so a warranty page can be current until the day the warranty ends.

## Root Layout

### Which Order Each Root Folder Takes
| Folders | Order | Because |
|---|---|---|
| Inbox, Clippings, Daily, Attachments | Type first | A tool wants one fixed folder each: capture, the Web Clipper, daily notes, attachments |
| Thinking, Zetteln, Content | Type first | A rule acts on each |
| Projects, Areas, Resources, Archive | Type first, by PARA | Lifecycle: projects end and archive |
| Knowledge, Coding, Motor; team and personal folders | Domain first | Each is a module: shared, synced and owned whole |
| A project | Small ones in `Projects/`, a big effort inside its domain folder ([[Project.class]]) | One effort stays in one place |

- **Type first where type changes behaviour:** permissions, lifecycle, plugin targets.
- **Domain first for content.**
- **Size decides inside that.** A note files under the word you'd think of first, and a small domain stays inside a type folder until it grows.
- **A subject that cuts across types earns a domain folder.** `Vault/Graphics/` and `Vault/Resources/` keep whole what `Graphics/Vault/` and `Resources/Vault/` scatter.

#### A folder tree has one axis, so the others leak into names, properties or parallel files.
Whichever axis a level takes, the rest need another carrier ([[Folder tree is single axis]]). Bases and the domain hubs give the views that cut across both orders.

### The Case for Type First
| Argument | Why it bites |
|---|---|
| Rules follow types | "Never edit originals", "Daily is read-only": one folder, one rule. Domain first repeats each rule per domain, or states it as a pattern |
| Lifecycle follows types | Inbox empties, projects end, Daily only grows. A stage that is a folder is easy to move through |
| Types are stable, domains drift | Domains get added, split and renamed, and each change moves files |
| Cross-domain notes have no home | A note on two domains fits one type folder but two domain folders |
| Whole-life review | "What's active everywhere?" is one folder, where domain first needs a Base |
| Tools expect type folders | Daily notes, templates, attachments and the Web Clipper |
| Privacy and sharing by type | Sync, publish or encrypt by type |
| Small domains | A three-note domain grows a tree of near-empty folders |

### The Case for Domain First
| Argument | Why it bites |
|---|---|
| What's used together sits together | A domain's projects, sources and notes open side by side |
| The unit of sharing is a domain | A team's folder is synced and permissioned whole |
| Domains grow independently | A new domain adds one folder, not one inside every type folder |
| Lifetimes follow efforts | A big project ends and archives as one folder |
| The tree says what the vault is about | Top folders name subjects, not mechanics |
| A session's context is one module | A session maps one module and loads only its guide |
| Cross-cutting subjects stay whole | One subject spread over several types keeps one folder |

Domain first gives up the single rule per folder and the fixed tool folders, so the root keeps both orders.

## Module Layout

### What Each Layout Put in the Folder
| Layout | A top folder says | Gains | Gives up |
|---|---|---|---|
| Access first: `raw/`, `wiki/` | Who may write, and how a file may change | One rule per folder; state read from a file's place | The first click chooses between two folders; `wiki/sources/` mirrors `raw/` |
| Type first, originals beside their pages | A note's type | No mirror; one path for a note's whole life | "Never edit an original" loses its path; Markdown originals mix with pages |
| Type first with `_raw/` ([[Type First Layout]], adopted) | A note's type; an underscore marks what isn't one | Types show at the root; originals keep one protected path | `sources/` mirrors `_raw/` |
| Element first ([[Structure First Layout]], an option) | The subject | One element's files in one folder | Access needs a path pattern |

### Where a Live Workspace Rubs Against the Pattern
| The pattern assumes | A live team workspace also has |
|---|---|
| Sources arrive finished and never change | Material still being written: a half-filled test form |
| Pages converge on settled knowledge | Matters under investigation, such as an unexplained fault |
| One kind of input: sources about a subject | Work state: runs in progress, open issues, decisions pending |
| Sources accumulate and are kept | Temporary material, such as debug runs, retired once its answer settles |

The pattern fits research and knowledge best. A team's own traffic arrives unfinished and keeps changing, which the first team module met in its first week. The kinds of note that answer it are in [[Type First Layout#Live Work and Records]].

#### A pure view of the originals cost more than it gave.
With the wiki as only a view, every settled fact needed a record first, and a debug run was split: its answer among the originals, the rest in an archive beside them. So the wiki keeps what a run settled on its own pages, and the run can leave. The price is that a page can't be rebuilt once its source has left.

#### The folder a run sits in is its retention class.
Moving a run between two subfolders of the originals keeps it as received, so telling a temporary debug run from a lasting calibration run costs one move, not a split.

#### A record kept current is one page, partly compiled.
An equipment sheet's specifications are the record, and its observations are added from each run, as master data keeps one maintained record per entity, enriched from transactions.

### Folder Names Set Aside
| Name | Why |
|---|---|
| `notes/` | It says who edits, not what it holds |
| `records/` | In records management a record is kept unaltered as evidence, which is the originals' property |
| `resources/` | PARA's Resources is a broad bucket |
| `data/` | It reads as measurement logs |
| `docs/` | It collides with the convention that `docs/` is for people, not agents |
| `archive/` beside the originals | It held the other half of each debug run |

## Open Knowledge Format

### What OKF Fixes and What It Leaves Open
| OKF fixes | OKF leaves to the producer |
|---|---|
| A bundle is a tree of Markdown files with frontmatter | How the tree is arranged |
| `type` on every document | Which types exist |
| The names `index.md` and `log.md` | Whether to write them |
| The fields for provenance, trust and lifecycle | Whether to use them: a document with only `type` conforms |
| Links are Markdown links | What a link means |

### Frictions in Obsidian
| Friction | What happens | The adopted answer |
|---|---|---|
| Nested fields | Properties can't edit `generated`, `verified` or `sources` | A script writes `sources`; the other two are unused |
| `index.md` | It repeats in every folder, against unique file names | `.index.md` |
| A link to a folder | Obsidian doesn't resolve it | None |
| Root-relative links | Obsidian reads `/wiki/…` from the vault's root, so they hold only when the module is its own vault | Wikilinks, rewritten by an export |
| The guide | `CLAUDE.md` is neither a document nor a reserved file | A typed page, or outside the bundle |

Each answer is set out in [[Type First Layout#Departures From OKF]].

#### A module was a bundle without moving a folder.
An example Personal module of 16 Markdown files passed OKF's three conformance rules with its folders unchanged, since OKF leaves the tree to whoever writes it. Only the index and log files, the frontmatter and the links changed.

#### Relative Markdown links are the one form valid in both.
They are valid OKF, and Obsidian resolves and renames them. They cost the short wikilink, break when a file moves outside Obsidian, and name a path when they cross modules.

#### OKF is young, and has no place for an agent's guide.
The format is at 0.2, a revision that broke the first in two places, and it leaves the kinds of link untyped. It defines documents and two reserved files, so the pattern's third layer, the schema, has no slot (inferred).

## Other Systems

### How 19 File-Based Systems Sort
| Sorting | Systems | Shows |
|---|---|---|
| Access, then type | LLM Wiki (nashsu), llm-wiki-agent, claude-obsidian | The usual build of the pattern. claude-obsidian hides `raw` as `.raw/` |
| Type at the root | obsidian-wiki, obsidian-second-brain, memU | The closest to the adopted layout |
| A repository or project layer, then type | ai-memory, EverOS | Precedent for module first with types inside |
| Module by subject | Letta Code, Dendron, obsidian-mind | Rare. Every vault needs its own names, so nothing is ready to copy |
| Properties and views, few folders | Steph Ango's vault | One note can show in several type views |
| State, then type | My Brain Is Full Crew | PARA, numbered |
| Processing stage | TencentDB Agent Memory | Raw and wiki taken to four steps |
| Date as key | memsearch | Suits logs, and leans on search for the rest |
| Another axis, or left to the user | OpenViking (scope), Ars Contexta (purpose); OpenKnowledge, Basic Memory | No layout to copy |

Eight more keep memory in a database and have no layout to copy.

#### The `raw/` and `wiki/` pair comes from the builds, not the pattern.
Karpathy's note names three layers and leaves "the exact directory structure" to each wiki[^karpathy]. Six of the seven wiki-style repositories sort pages into type folders, mostly under `wiki/`.

### Ideas Worth Borrowing
| Idea | Seen in | Against the vault today |
|---|---|---|
| A map file from roles to folder names, so a layout change edits one file | My Brain Is Full Crew[^mbif] | Rules, commands and scripts spell out `raw/` and `wiki/`, and the move to type first has to edit each |
| A short and a longer summary in every folder; an index at every level as the only route to a page | OpenViking[^openviking]; Letta Code[^letta] | `.index.md` per folder is on trial ([[Knowledge Objects#Descriptions and indexes]]) |
| Typed links: `requires [[Burr Grinder]]`, `supersedes` | Basic Memory; Beads[^typed] | `replaces` on a decision |
| A session starts from a short index and loads detail on request | claude-mem | Followed |
| Facts kept apart from how-to steps | memU | `procedures/` is a type a purpose adds ([[Type First Layout#Types Left Out of the General Schema]]) |
| Agent working files kept apart from the owner's notes | Ars Contexta[^ars] | `.claude/` holds Claude's memory and plans |
| Unused memory fades, and expired facts are forgotten | ai-memory; Supermemory | `stale_after` flags a page, and nothing is removed |

## Team Vaults
> [!warning] Unverified
> These come from a Google AI Mode answer on extending the pattern to a team. The projects it credits (OpenKnowledge, vouch, Falconer, two Obsidian LLM wiki plugins) weren't opened, so each claim about them is its own.

| Takeaway | The vault's answer today |
|---|---|
| Keep provisional knowledge apart from canonical, with an explicit step that promotes a draft | `status`: `draft`, then `stable`. A property, not two folders |
| Gate an agent's writes behind a diff with citations, approved like a pull request | Review by branch, named for team wikis in [[LLM Wikis by Purpose]] |
| Put a folder's rules beside the folder, and keep the root guide short | A guide per module, and rule files read when their task comes up |
| The agent never edits human notes or originals, and processes only new or changed files | The first half is a rule. Change detection by hash or diff is unused |
| Replace, never overwrite: a `supersedes` chain | `replaces` on a decision, and `status: deprecated` |
| Keep high-churn streams and personal data outside the originals, with a sanitize step that writes a scrubbed copy in | A module with narrower access, or kept out. No sanitize step |

The answer's own layout numbered six tiers by security, mutability and maturity: inbox, raw, workbench, research, wiki, restricted.

## Known Patterns
| Pattern | Bears on |
|---|---|
| Package by layer or by feature: Robert C. Martin, "Screaming Architecture" | Type first against domain first ([[Structure First Layout#The same choice in software]]) |
| Layers at the top of a small system, domain modules with layers inside a large one: Martin Fowler[^fowler] | Module first with type first inside |
| PARA: Tiago Forte | Type first by actionability. Here it sits beside the domain folders, not above them |
| Content types by folder: Hugo sections, Astro content collections[^ssg] | A folder per type and a class per type |
| Cool URIs don't change: Tim Berners-Lee[^cool] | Status and topic stay out of a path |
| Concatenated key; hierarchical namespace | A folder as key; a folder as module |
| Partition, facet, query and numbered folders (Johnny.Decimal) | Variants of key and divider, not new jobs |
| Event Sourcing and CQRS: Martin Fowler | The pure view: originals as the log, the wiki as the read model. Not adopted |
| File plan with a retention schedule: ISO 15489 | The folder a run sits in carries its retention |
| Digital garden growth stages: Maggie Appleton[^garden] | `status` as how settled a page is |

## Gaps
> [!question] Left unsettled
> - **No comparison of layouts by outcome.** No controlled study of type first against module first turned up; Fowler's ordering is expert opinion.
> - **How wide and how deep.** Only Letta Code gives numbers.
> - **Whether the vault and code share one folder convention,** or each has its own.
> - **Whether a module folder only names its contents,** or also hides them.
> - **Which wins when a divider would change a key or a module name.**
> - **Whether `_raw/Archive/` is ever emptied,** and who decides. Where calibration runs go.
> - **Limits of the survey.** Several repositories' trees come from documentation, not a live store, and no project's own speed or accuracy figures were checked.

[^karpathy]: [[llm-wiki (Clipping)#Architecture]].
[^kepano]: Steph Ango, [How I use Obsidian](https://stephango.com/vault), and [kepano-obsidian](https://github.com/kepano/kepano-obsidian).
[^nextjs]: Next.js documentation, [Project structure](https://nextjs.org/docs/app/getting-started/project-structure), route groups.
[^parnas]: David L. Parnas, [On the Criteria To Be Used in Decomposing Systems into Modules](https://cse.sc.edu/~mgv/csce330f24/ParnasCriteria.pdf), 1972.
[^bergman]: Bergman and others, [JASIST 61(12), 2010, pp. 2426–2441](https://econpapers.repec.org/RePEc:bla:jamist:v:61:y:2010:i:12:p:2426-2441).
[^tags]: Bergman and others, [JASIST 64(10), 2013, pp. 1995–2012](https://ideas.repec.org/a/bla/jamist/v64y2013i10p1995-2012.html).
[^folders14]: A study of how 14 people use folders, in the University of Washington's repository: [download](https://digital.lib.washington.edu/researchworks/bitstreams/3c073ade-ff7b-459f-bbec-8808855af2fa/download).
[^paixao]: An empirical study of package cohesion, in University College London's repository: [PDF](https://discovery-pp.ucl.ac.uk/id/eprint/1576532/1/Paixao_Empirical_study_cohesion.pdf).
[^letta]: [Letta Code](https://github.com/letta-ai/letta-code).
[^openviking]: [OpenViking](https://github.com/volcengine/OpenViking).
[^osb]: [obsidian-second-brain](https://github.com/eugeniughelbur/obsidian-second-brain).
[^cool]: Tim Berners-Lee, [Cool URIs don't change](https://www.w3.org/Provider/Style/URI), W3C, 1998.
[^ow]: Ar9av, [obsidian-wiki: Architecture](https://github.com/Ar9av/obsidian-wiki/blob/main/docs/architecture.md).
[^lwa]: [llm-wiki-agent](https://github.com/SamurAIGPT/llm-wiki-agent).
[^graphiti]: [Graphiti](https://github.com/getzep/graphiti).
[^mbif]: My Brain Is Full Crew, [vault mapping](https://github.com/gnekt/My-Brain-Is-Full-Crew/blob/HEAD/docs/vault-mapping.md).
[^typed]: [Basic Memory](https://github.com/basicmachines-co/basic-memory), and [Beads](https://github.com/gastownhall/beads).
[^ars]: Ars Contexta, [three spaces](https://github.com/agenticnotetaking/arscontexta/blob/HEAD/reference/three-spaces.md).
[^fowler]: Martin Fowler, [PresentationDomainDataLayering](https://www.martinfowler.com/bliki/PresentationDomainDataLayering.html), 2015.
[^ssg]: Hugo documentation, [Sections](https://gohugo.io/content-management/sections/); Astro documentation, [Content collections](https://docs.astro.build/en/guides/content-collections/).
[^garden]: Maggie Appleton, [A Brief History & Ethos of the Digital Garden](https://maggieappleton.com/garden-history).
