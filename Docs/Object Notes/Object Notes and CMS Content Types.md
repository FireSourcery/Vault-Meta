---
type: doc
fileClass: Doc.class
created: 2026-12-09
updated: 2026-12-09
status: draft
domain:
  - "[[AI.domain]]"
inputs:
  - "[[Meta/Docs/Object Notes/Object Notes]]"
tags:
  - vault-design
created_by: claude
---

# Object Notes and CMS Content Types

> [!abstract] Summary
> A class maps closely onto a CMS content type: WordPress's custom post type with an ACF field group, a Decap collection, or an Astro content collection. Exporting the schema from each class is the safe first step, since the class stays the source. Markdown-first CMSs, Decap and Astro, can publish object notes with no conversion; WordPress takes them one way only. Every path has to turn wikilinks into the CMS's references and needs a per-class flag for public types. What a class is: [[Meta/Docs/Object Notes/Object Notes]].

## Classes and content types
| Object notes             | WordPress with ACF                                            | Decap CMS                            | Astro                                 |
| ------------------------ | ------------------------------------------------------------- | ------------------------------------ | ------------------------------------- |
| Class                    | Custom post type                                              | Collection                           | Content collection                    |
| Its fields               | A field group, tied to the post type by a location rule[^acf] | `fields`, each with a widget[^decap] | A Zod `schema`[^astro]                |
| A required field         | A field setting                                               | `required`, true by default[^decap]  | Required unless `.optional()`[^astro] |
| A field's description    | `instructions`[^acf]                                          | `hint`[^decap]                       |                                       |
| A link to another object | Relationship field                                            | Relation widget[^decap]              | `reference()`[^astro]                 |
| The Base                 | Archive and query pages                                       | The collection's list                | Pages built from the collection       |
| Where notes live         | Database rows                                                 | Markdown with frontmatter, in git    | Markdown with frontmatter, in git     |

Each CMS has a place for what a class's Fields section says in prose, a field's description, which Fileclass lacks. ACF can also save field groups as JSON and show them in the REST API[^acf], and a Decap collection is just a folder of markdown files declared in `config.yml`[^decap].

## Three ways to publish
| Path | How | Fits |
|---|---|---|
| **A · Export the schema** | Generate a CMS's schema from each class, one way | Any of the three |
| **B · Publish markdown** | Point a markdown CMS at the object folders, or copy them | Decap, Astro: no conversion, git stays the source |
| **C · Publish to WordPress** | Create posts with their ACF fields through the REST API or the WordPress connector | A site that already runs WordPress; one way only |

Exporting the schema is the safe first step, since the class stays the source; it is the `/export-schema` command [[Meta/Docs/Object Notes/Object Notes]] plans for agents. Publishing markdown fits Decap and Astro best, because they read the same files from git. Publishing to WordPress suits a site that already runs on it, kept one way. Every path has two problems: wikilinks have to become the CMS's references or URLs, and only public types should go out, which needs a per-class flag that classes don't have yet.

[^acf]: [ACF resources: field groups, location rules and Local JSON](https://www.advancedcustomfields.com/resources/local-json/), read through Context7 on 2026-12-05.
[^decap]: [Decap CMS: configuration options and the relation widget](https://decapcms.org/docs/configuration-options/), read through Context7 on 2026-12-05.
[^astro]: [Astro: content collections](https://docs.astro.build/en/guides/content-collections/), read through Context7 on 2026-12-05.
