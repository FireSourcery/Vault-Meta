---
type: class
tags:
  - class
created_by: claude
icon:
version: "2.0"
baseFile:
newNotes: []
fieldsOrder: []
fields: []
---

# {{Name}}.class

%% The template for class notes. Copy it to `Meta/Classes/{{Name}}.class.md`, then fill it in as [[Classes and Templates]] says. Fileclass reads every note in this folder as a class, this one too, so its frontmatter stays empty here: it can't make or bind notes. %%

%% Frontmatter, filled in a real class:
- `icon`: a Lucide icon name.
- `baseFile`: Meta/Bases/{{Name}}.base
- `newNotes`: one entry with `name: {{Name}}`, the `folder` new notes go to, and `template: Meta/Templates/{{Name}}.template.md`.
- `extends` and `excludes`, only for a class that inherits another's fields.
- `fieldsOrder` and `fields`: the schema, derived from the template. Each field has `name`, `id`, `type`, `options` and `path: ""`. A field that must be filled gets `options: {required: true}`.
The frontmatter is the schema and the only copy of it. Don't repeat names, types or options in the body, and don't put YAML comments in it: Fileclass rewrites the frontmatter when a field is edited, and the comments are lost. %%

%% One or two sentences: what a note of this type is, where it lives, and how it differs from its neighbours. Then link the template. %%
Its template is [[{{Name}}.template|{{Name}}]].

## Fields
%% What a field holds, when its name doesn't say: its meaning, its values or format, and why it's there. Never its type or options, which the frontmatter holds. Leave out fields that explain themselves, and the whole section if they all do. %%

| Field | Holds |
|---|---|
|  |  |

## Every {{name}}
%% The Base shows the notes; this note only embeds it. Views, filters and columns belong in the Base. %%
![[{{Name}}.base]]

Fileclass ignores this text. How classes, templates and Bases fit together: [[Classes and Templates]].
