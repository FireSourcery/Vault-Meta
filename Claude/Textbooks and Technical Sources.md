---
type: agent-context
fileClass: Agent Context.class
domain:
  - "[[AI.domain]]"
description: Ingesting a textbook or long technical source (math, computer science, engineering)
tags: []
created_by: claude
created: 2026-11-12
---

# Textbooks and Technical Sources

Part of [[CLAUDE]]. Read it before ingesting any textbook or long technical source (math, computer science, engineering), and follow it as you follow CLAUDE.md.

The format below is the reference for any textbook or long technical source (math, computer science, engineering). Never fall back to one broad prose page per chapter.  

## Pages
- One book page named after the book (`type: source`, `kind: textbook`): a short summary and a list of its chapter pages.
- One source page per chapter, `<Author> Ch <n> - <Chapter title>.md`, from `Meta/Templates/Textbook Chapter.template.md`.
- The book page and its chapter pages share a folder of their own, named after the book, with the book page as its folder note ([[Source.class#Where One Lives]]).
- One concept page per idea a chapter defines or proves: a definition, theorem, construction or technique, usually 4–10 per chapter. Names are singular and in title case (`Finite Automaton`, not `Finite automata`). Abbreviations go in `aliases` (DFA). Never fold several concepts into one page through aliases.
- An idea that comes back in later chapters keeps its one page, and later chapters extend it.

## Chapter source page
- Key points under `### <section number> <section title>` headings, which concept pages link to. One bullet per point, with numbered definitions and theorems in bold (**Theorem 1.39:**).
- Every point ends with a link that opens the PDF at that page: `[[<file>.pdf#page=<pdf page>|p. <printed page>]]`. Work out the offset between printed and PDF page numbers from the running headers, and state it under the summary.
- Then a "Results at a glance" table of the main theorems, a "Problems worth doing" list of exercises that add results, and the template's "Concepts touched" and "Contradictions and open questions".

## Concept page
From `Meta/Templates/Concept.template.md`, in the two layers of [[Knowledge Objects#Page layout]]: the formulas, diagrams and tables below lead the visual layer, and the prose below the `---` explains them.
- State definitions formally in LaTeX, inline `$M = (Q, \Sigma, \delta, q_0, F)$` or as a `$$ $$` block for key formulas, with the parts listed underneath.
- Add a Mermaid diagram wherever a structure is easier to see than to read:
  - state diagrams, with accept states as double circles `id(((label)))`
  - maps of conversions between models, with node labels equal to note names and `class A,B internal-link;` so the nodes link
  - before-and-after `subgraph`s for constructions
- Use tables for catalogues (closure properties, example languages, results), numbered lists for procedures and proof recipes, and `tip`, `warning` or `info` callouts for pitfalls and naming notes. Add a short worked example.
- Cite after every claim with a footnote: `[^<author>-<n>]` in the text, and `[^<author>-<n>]: [[<chapter page>#<section heading>|<Author> p. <n>]]` at the end of the page.
- Anything not from the source, such as a link to my work or a standard name the author doesn't use, goes in a callout titled `Claude's note: …`.
- **`textbook`** names the textbook the concept comes from, as a list: its book page, its chapter pages, or both, such as `textbook: ["[[Understanding Philosophy of Science]]"]`. The singular name marks a strong publication, apart from the other sources in `## Sources`.
- Connections go in the page's trailer, as [[Knowledge Objects#Page layout]] says, under `## Connections`: `### Related`, `### Contrasts With`, `### Built From` for the concepts this one is made of, and, optionally and kept by hand, `### Used By` for the concepts made of this one. Link only to pages that exist or are part of the same ingest.

## Writing and checking
- Read the whole chapter, exercises and problems included, from extracted text with page markers. Figures don't survive extraction: look at the PDF page itself, or draw a diagram only from what the text says.
- Use your own words. Quote no more than a short phrase. Formal definitions in standard notation are fine.
- In tables, escape the pipe in wikilinks (`[[Page\|text]]`) and write absolute values as `\lvert x \rvert`, never `|x|`.
- Before reporting, check that every link resolves to a note, a heading or a PDF page in range, and that every page has `type`, `domain` and `created_by`.
