---
type: dashboard
tags: []
created_by: claude
---

> [!info] 
> A domain is a **glorified tag** for a **topic**.
> A **domain** is a broad field a note belongs to, such as Motor or Coding. Like a tag, it is a label many notes share; unlike a tag, the label is a note of its own, the domain's hub, with a scope and views of its notes. Domains group notes by **topic, not by type of thing**: a project, a concept and a source on motors all belong to Motor, and what kind of note each one is stays in its `type` and its class.

A note names its domains in its `domain` property, as links to their hubs: `domain: ["[[Motor.domain]]", "[[Coding.domain]]"]`. Each hub, `<Domain>.domain.md`, lists the notes that name it through its tracker, [[Domain.tracker.base]], embedded once, with a view per kind of note in its menu.

On trial, a hub can also hold a set of tags in `domain_tags`, such as `domain_tags: [motor-control]`: a note carrying any of them joins the domain without a link, and the hub's views list it too. The trial's rule is in Meta's `CLAUDE.md`, under Domains.

| Compared with         | Shared                                                         | Different                                                                                                                                     |
| --------------------- | -------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| **Categories**[^ango] | A note links its hub, and the hub lists the notes that link it | A category can stand for a type of thing (books, people). Here a type of object note is a class, in `Meta/Classes/`; a domain is only a topic |
| **Areas** (PARA)      | A standing field with no end date                              | Not necessarily something you are working on now                                                                                              |
|                       |                                                                |                                                                                                                                               |

Hubs can sit in any folder: a note joins a domain by linking its hub, wherever the hub is. The default hubs are the ones here, in `Meta/Domains/`.

![[Domains.base#Domains]]

[^ango]: Steph Ango, [How I use Obsidian](https://stephango.com/vault): notes are organized by a `categories` property, each category note shows its notes through a Base, and each category has its own template.
