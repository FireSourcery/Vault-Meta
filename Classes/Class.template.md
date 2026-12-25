---
type: class
icon:
base:
template:
tags:
  - class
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
- `baseFile`: the type's Base as a plain path, `Meta/Bases/{{Name}}.base`, for Fileclass.
- `base` and `template`: links to the type's Base and template, `"[[Meta/Bases/{{Name}}.base]]"` and `"[[Meta/Templates/{{Name}}.template.md]]"`. Fileclass reads neither; they're for me.
- `newNotes`: one entry with `name: {{Name}}`, the `folder` new notes go to, and `template: Meta/Templates/{{Name}}.template.md`.
- `extends` and `excludes`, only for a class that inherits another's fields.
- `fieldsOrder` and `fields`: the schema, derived from the template. Each field has `name`, `id`, `type`, `options` and `path: ""`. A field that must be filled gets `options: {required: true}`.
The frontmatter is the schema and the only copy of it. Don't repeat names, types or options in the body, and don't put YAML comments in it: Fileclass rewrites the frontmatter when a field is edited, and the comments are lost. %%

%% One or two sentences: what a note of this type is, and how it differs from its neighbours. Then link the template. %%
Its template is [[{{Name}}.template|{{Name}}]].

## Subtypes
%% Only for a class whose notes take several `type` values, such as an entity's kinds: one row per value. A kind held in a property of its own, such as `kind`, goes under Fields instead. Leave the section out otherwise. %%

| `type` | A note about |
|---|---|
|  |  |

## Guide
%% What whoever writes a note of this type follows. Each rule is a bold sentence, with its reason or detail after it. Keep to the three headings below, and leave out one that would be empty. %%

### When to Make One
%% What earns a note of this type, and what gets a line in another note instead. %%
- 

### Where One Lives
%% Only when the folder in `newNotes` doesn't say it all. %%
- 

### Writing One
%% Rules for the note as a whole. What one section holds goes in the Sections table. %%
- 

## Fields
%% What a field holds, when its name doesn't say: its meaning, its values or format, and why it's there. Never its type or options, which the frontmatter holds. Leave out fields that explain themselves, and the whole section if they all do. %%

| Field | Holds |
|---|---|
|  |  |

## Sections
%% The `##` headings every note of this type has, in order, and what each holds: the one place that specifies them. Hints for the writer may stay in the template as a `%%` comment. Put what comes before the first heading in a *(top)* row. A class that `extends` another and lists no sections has its parent's. An article type, whose template starts with `# {{title}}`, writes one line instead: "An article, outside the sections trial." %%
The `##` headings every note of this type has, in this order, and what each holds. What they hold is specified here; the template carries the headings and, at most, hints in comments.

| Section | Holds |
|---|---|
|  |  |

## Formulas
What the type's Base and the trackers and explorers that list it compute. Each expression lives in its Base; this says what it gives.
%% One row per formula in the type's Base, and in any tracker, explorer or other Base that lists notes of this type. Say what the formula gives and which views use it; never copy the expression, which the Base holds. A formula with the same name in two Bases but a different expression gets a row for each. With none, write "No Base computes a formula for this type yet." %%

| Formula | Base | Gives |
|---|---|---|
|  |  |  |

> [!example]- Expressions, read from the Bases
> ```dataviewjs
> await dv.view("Meta/Classes/scripts/formula-expressions")
> ```

## Every {{name}}
%% The Base shows the notes; this note only embeds it. Views, filters and columns belong in the Base. %%
![[{{Name}}.base]]

Fileclass ignores this text. How classes, templates and Bases fit together: [[Classes and Templates]].
