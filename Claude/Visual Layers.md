---
type: agent-context
fileClass: Agent Context.class
created: 2026-12-06
domain:
  - "[[AI.domain]]"
description: "Drawing or redrawing a wiki page's visual layer or cover, after Wiki Pages"
tags: []
created_by: claude
---

# Visual Layers

Part of [[CLAUDE]]. Read it before drawing or redrawing a wiki page's visual layer or its cover, and follow it as you follow CLAUDE.md. What a visual layer holds, and where covers come from, is in [[Wiki Pages#Page layout]]; this file says how to draw one and check it.

## Before you draw
- Read [[Wiki Pages#Page layout]].
- Match the exemplars in `Meta/Claude/Wiki Layout/`: [[Example - Where a New Note Goes]] (an analysis) and [[Example - LLM Wiki]] (a concept page). Its style: a few `###` sections, each a visual with at most a line or two of text.

## What to draw
- **2–5 visuals per page.** It's an at-a-glance layer, not a copy of the prose. On an analysis or overview, lead with the answer or the map of the domain.
- **Forms:** the simplest that holds each idea's shape, as [[Wiki Pages#Page layout]] says: tables, nested bullets, LaTeX, callouts, Mermaid (prefer `flowchart`) or a drawn SVG. Never redraw an existing Mermaid diagram as an SVG.
- **Content:** redraw or rearrange what the page says (a table of cases, a comparison, a timeline or a sequence of steps as a table, a map of how ideas relate, a process that branches or loops, a key formula). Since the layer adds no claim of its own, it cites only footnotes the page already defines: use their labels (`[^label]`) in headings, captions, bullets or table cells, never inside a Mermaid block.
- **On an existing page, change only the visual layer and `cover`.** The prose and the trailer below the first `---`, footnote definitions, `## Connections`, `## Sources`, embedded save lists (`## Instagram saves` and the like) and every other property stay as they are. The opening callout stays first, unchanged.
- **Move, never copy.** If the prose already holds the page's best diagram or table, move it up into the visual layer, and fix the prose words that point at it by position ("In the diagram" → "In the diagram above"). A diagram appears once on a page.
- **No opening callout or no `---`:** put the visual layer right after the H1 (after an intro paragraph that acts as the answer), add a single `---` before the first `##` section, and mention it when you report.

## Covers
Each page gets one key figure, named in `cover`.
- **Mermaid:** put a `%% cover %%` line right before the key diagram's ```` ```mermaid ```` block (or make it the first block in the visual layer), and set `cover: "[[<Name>.svg]]"`. `render_covers.js` writes the SVG; don't write it yourself.
- **Drawn:** write `<wiki>/figures/<Name>.svg` with a white background `<rect>` covering the viewBox and explicit colors (no `currentColor`, no CSS variables). Embed it in the visual layer with `![[<Name>.svg|420]]` and set `cover` to it. `Meta/Claude/Wiki Layout/scripts/theme_figures.py` then removes the white background and adds the dark-mode rule: run it once the figures are drawn, as a dry run first, then with `--apply`.
- **`<Name>`:** plain words for what it shows. Check it's free by globbing only the `figures/` folders of the wikis listed under `wikis` in `Meta/Claude/Wiki Layout/wiki-layout.toml`, never the whole vault.
- **Size:** Gallery cards are 5:3 and about 220 px wide. Draw at about 5:3 (500×300). Mermaid covers are padded to 5:3, so a very wide or tall diagram shrinks: keep the key one compact, with short labels.
- If the page's Gallery card already shows a save's thumbnail and the best key figure would be weak, leave `cover` empty and say why.

## Mermaid in this vault
A custom renderer draws it.
- Quote every label: `A["text"]`, `-->|"label"|`.
- Use `<br/>` for line breaks.
- No LaTeX or footnotes inside Mermaid, no `%%{init}%%`. Unicode symbols are fine.
- `class … internal-link`, which turns nodes into links to the notes their labels name, only in a textbook page's concept maps ([[Textbooks and Technical Sources]]).

## Markdown
- In tables, escape the pipe in wikilinks (`[[Page\|text]]`) and write absolute values as `\lvert x \rvert`.

## Check
- **Mermaid:** from the vault root, run `timeout 300 obsidian vault="<vault>" eval code="$(cat 'Meta/Claude/Wiki Layout/scripts/render_covers.js')"`. It renders every Mermaid block in every visual layer and writes Mermaid covers. The CLI usually returns before the script finishes and prints nothing: read the report at the `report` path in `Meta/Claude/Wiki Layout/wiki-layout.toml`, and wait until its `finished` time is later than your run's start. Fix every `failed` entry on your pages and run it again until none are left.
- **Drawn SVGs parse:** `python -I -c "import sys,xml.dom.minidom as m;[m.parse(p) for p in sys.argv[1:]]" <files>`.
- Check locally. Never send a page's content to an outside service, such as an online Mermaid validator.
- A possible error you notice in the prose gets a `> [!question] Claude's note: …` callout, as [[Wiki Pages#Page layout]] says. Mention it when you report.
