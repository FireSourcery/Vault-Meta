---
type: class
tags:
  - class
created_by: claude
icon: file-text
version: "2.0"
baseFile: Meta/Bases/Wiki Sources.base
base: "[[Meta/Bases/Wiki Sources.base]]"
template: "[[Meta/Templates/Source Summary.template.md]]"
newNotes:
  - name: Source
    folder: wiki/sources
    template: Meta/Templates/Source Summary.template.md
fieldsOrder:
  - source
  - covers
  - source_url
  - source_author
  - published
  - domain
  - description
  - status
  - stale_after
fields:
  - name: source
    id: ptojxj
    type: File
    options: {}
    path: ""
  - name: covers
    id: xd8pbg
    type: Input
    options: {}
    path: ""
  - name: source_url
    id: kwetll
    type: Input
    options: {}
    path: ""
  - name: source_author
    id: 9oi5pa
    type: Input
    options: {}
    path: ""
  - name: published
    id: 4o1zt8
    type: Input
    options: {}
    path: ""
  - name: domain
    id: adm4cn
    type: MultiFile
    options: {}
    path: ""
  - name: description
    id: pxl2ry
    type: Input
    options: {}
    path: ""
  - name: status
    id: sr7st2
    type: Select
    options:
      sourceType: ValuesList
      valuesList:
        "1": draft
        "2": testing
        "3": stable
        "4": deprecated
    path: ""
  - name: stale_after
    id: sr9sa4
    type: Input
    options: {}
    path: ""
---

# Source.class

A source page: the summary of one source, such as an article, a paper, a book, a transcript or a record. It says what the source says, each fact with its place in the original. Its template is [[Source Summary.template|Source Summary]].

[[Textbook Chapter.template|Textbook Chapter]] pages are sources too, with `book`, `chapter` and `pages` besides. They have no class of their own.

## Guide
### When to Make One
- **One page per source.** A raw file that compiles into several pages, such as a textbook with a page per chapter, gets a page for the whole source and one for each part.
- **Each ingested folder gets one cover page,** with `covers:` set to the folder's path relative to `raw/` (`covers: "Courses/Example Course"`). It sits in the folder's mirror with the other pages, and lists them.
  - Covers don't nest: ingesting a subfolder of a covered folder updates that folder's cover page.
  - When I ingest a folder as one source, its cover page is its only page.
  - Before giving each file its own page in a folder of more than about 20 files that no cover page covers, ask me.
- **A save is a source page kept outside the wiki,** in `Media/X/`, `Media/Instagram/`, `Media/Pinterest/` and `Media/YouTube/`, with nothing behind it in `raw/`. An entity or concept page links and cites it like any source page.

### Where One Lives
- **A source page sits at the same folder path as its raw file.** It goes in `wiki/sources/`, or a domain folder's `wiki/sources/`, at the path of the `raw/` folder it was ingested from. `raw/Blogs/Example Blog/` gives `wiki/sources/Blogs/Example Blog/`. A file at the top of `raw/` gives a page at the top of `wiki/sources/`, and a single file ingested on its own goes in the mirror of its folder.
- **Mirroring stops at the ingested folder:** inside it, pages are flat however deep the `raw/` folder goes.
- **A raw file that compiles into several source pages gets a folder of its own.** The folder sits where the file's page would, and is named after the page for the whole source (a textbook's book page), which is its folder note. `raw/Textbooks/Example Book.pdf` gives `wiki/sources/Textbooks/Example Book/`, holding `Example Book.md` and the chapter pages. This holds inside an ingested folder too, where the other pages stay flat.
- **The raw file decides the place.** A source's first domain decides where it's filed in `raw/`. If I re-file it later, its page follows, even into another wiki.
- **When I reorganize `raw/`,** `/tidy` reports the pages to move and any `covers` to update. Move them through Obsidian so links follow.

### Writing One
- **A source page takes whatever structure best captures its source,** and keeps its own way of citing it, such as a textbook chapter's links to PDF pages ([[Textbooks and Technical Sources]]). The sections below are the default.
- **Page names stay titles, unique across the vault.** They never copy the raw file's name.
- **What every knowledge object shares** is in [[Knowledge Objects]]: descriptions and status.

## Fields
| Field | Holds |
|---|---|
| `source` | A link to the raw file the page summarizes. |
| `covers` | Only on the cover page of an ingested folder: the folder's path, relative to `raw/`. |
| `source_url` | The original's web address. |
| `source_author` | Who made the source: a link to their entity page, or plain text for someone without one. |
| `published` | When it was published, as exactly as is known: `2021`, `2018-09` or a full date. It is text because a date field takes only full dates. |
| `description` | One line on what the page is, for the wiki's index and Dashboard. |
| `status`, `stale_after` | Whether the page is ready to use, and when its content stops being current ([[Knowledge Objects#Status and freshness]]). |

## Sections
The default, for a source that no other structure fits better.

| Section | Holds |
|---|---|
| *(top)* | The `[!abstract] Summary` callout: three to five plain sentences on what the source argues and why it matters |
| `## Key points` | The source's main points |
| `## Concepts touched` | The concepts the source backs |
| `## Contradictions and open questions` | A `[!question]` callout: where it disagrees with other sources, or what it leaves unanswered |

## Formulas
What the type's Base and the trackers and explorers that list it compute. Each expression lives in its Base; this says what it gives.

| Formula | Base | Gives |
|---|---|---|
| `days_since_update` | [[Domain.tracker.base\|Domain.tracker]] | Days since the file last changed |
| `wiki` | [[Meta/Bases/Wiki Sources.base\|Wiki Sources]], [[Meta/Bases/Wikis.base\|Wikis]] | The module the page belongs to: its path before `/wiki` |
| `picture` | [[Meta/Bases/Wiki Sources.base\|Wiki Sources]], [[Wiki Sources.explorer.base\|Wiki Sources.explorer]] | The card's picture: `cover`, else the picture of the first save that links to it: its `cover`, or `thumbnail` on a page not migrated yet |

> [!example]- Expressions, read from the Bases
> ```dataviewjs
> await dv.view("Meta/Classes/scripts/formula-expressions")
> ```

## Every source
![[Wiki Sources.base]]

Fileclass ignores this text. How classes, templates and Bases fit together: [[Classes and Templates]].
