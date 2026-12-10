---
type: dashboard
tags: []
created_by: claude
---

A **domain** is a broad field a note belongs to, such as Motor or Coding. A note names its domains in its `domain` property, as links to their hubs: `domain: ["[[Motor.domain]]", "[[Coding.domain]]"]`. Each hub, `<Domain>.domain.md`, lists the notes that name it through views of [[Domain Lens.base]].

| Compared with         | Shared                                                         | Different                                                                                                                                                                                 |
| --------------------- | -------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Categories**[^ango] | A note links its hub, and the hub lists the notes that link it | Domains cut across kinds of note: a project, a concept and a source can share one. A category that stands for one kind of object note (books, people) is a class here, in `Meta/Classes/` |
| **Tags**              | A label many notes share                                       | The label is a note of its own, with a scope and views of its notes: a glorified tag                                                                                                      |
| **Areas** (PARA)      | A standing field with no end date                              | Not necessarily something you are working on now                                                                                                                                          |

Hubs can sit in any folder: a note joins a domain by linking its hub, wherever the hub is. The default hubs are the ones here, in `Meta/Domains/`.

![[Domains.base#Domains]]

[^ango]: Steph Ango, [How I use Obsidian](https://stephango.com/vault): notes are organized by a `categories` property, each category note shows its notes through a Base, and each category has its own template.
