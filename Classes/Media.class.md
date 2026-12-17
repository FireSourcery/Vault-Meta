---
type: class
tags:
  - class
created_by: claude
icon: clapperboard
version: "2.0"
fieldsOrder:
  - source
  - source_url
  - source_author
  - source_author_name
  - published
  - saved
  - media
  - files
  - people
  - subjects
  - themes
  - hashtags
  - domain
  - description
  - online
  - thumbnail
fields:
  - name: source
    id: m1s0rc
    type: Input
    options: {}
    path: ""
  - name: source_url
    id: m2u7rl
    type: Input
    options: {}
    path: ""
  - name: source_author
    id: m3a4th
    type: Input
    options: {}
    path: ""
  - name: source_author_name
    id: m4a8nm
    type: Input
    options: {}
    path: ""
  - name: published
    id: m5p2bd
    type: Date
    options: {}
    path: ""
  - name: saved
    id: m6s9vd
    type: Date
    options: {}
    path: ""
  - name: media
    id: m7m3dk
    type: Select
    options:
      sourceType: ValuesList
      valuesList:
        "1": photo
        "2": video
        "3": carousel
    path: ""
  - name: files
    id: m8f1ls
    type: Number
    options: {}
    path: ""
  - name: people
    id: m9p6pl
    type: MultiFile
    options: {}
    path: ""
  - name: subjects
    id: n1s5bj
    type: MultiFile
    options: {}
    path: ""
  - name: themes
    id: n2t8hm
    type: MultiFile
    options: {}
    path: ""
  - name: hashtags
    id: n3h4sh
    type: Multi
    options: {}
    path: ""
  - name: domain
    id: n4d7mn
    type: MultiFile
    options: {}
    path: ""
  - name: description
    id: n5d2sc
    type: Input
    options: {}
    path: ""
  - name: online
    id: n6o9nl
    type: Boolean
    options: {}
    path: ""
  - name: thumbnail
    id: n7t3hb
    type: Input
    options: {}
    path: ""
---

# Media.class

The parent class of every media object: a post, video or image saved from somewhere, such as an Instagram save, an X bookmark or a YouTube clip. It has no notes or template of its own. Each kind of media gets a child class that inherits these fields with `extends: Media.class`, adds its own id (`shortcode`, `tweet_id`, `video_id`…) and drops what it lacks with `excludes`, the way [[Idea.class]] extends [[Project.class]].

The fields are the page schema that ASSMedia's Instagram and X pages already share, in the same order.

## Fields
| Field | Holds |
|---|---|
| `source` | The platform: `Instagram`, `X`, `YouTube`… |
| `source_url` | The original's link. |
| `source_author` | The account that posted it, plain text. |
| `source_author_name` | That account's display name. |
| `published` | The day it was posted. |
| `saved` | The day I saved it. |
| `media` | `photo` (one image), `video` (one video) or `carousel` (2+ files). |
| `files` | How many media files it has. |
| `people` | Links to the people, characters or groups in it. |
| `subjects` | Links to concrete topics, things, works, products, places. |
| `themes` | Links to broader ideas or genres. |
| `hashtags` | Its hashtags, without `#`. |
| `domain` | Links to domain hubs, or empty. |
| `description` | One plain sentence on what it is. |
| `online` | `true` while the original is still up. |
| `thumbnail` | The thumbnail's location, for Gallery cards. |

## Sections
Its notes are wiki source pages, outside the sections trial; [[Wiki Pages]] lays them out.

## Formulas
What the type's Base and the trackers and lenses that list it compute. Each expression lives in its Base; this says what it gives.

The Bases of its kinds of media:

| Formula | Base | Gives |
|---|---|---|
| `vid` | [[Meta/Bases/YouTube.base\|YouTube]] | The 11-character video id: `video_id`, else the id read out of `source` |
| `thumbnail` | [[Meta/Bases/YouTube.base\|YouTube]] | `image_local`, else YouTube's own thumbnail for `vid` |

[[Meta/Bases/Instagram Saves.base|Instagram Saves]] and [[Meta/Bases/X Bookmarks.base|X Bookmarks]] compute none.

> [!example]- Expressions, read from the Bases
> ```dataviewjs
> await dv.view("Meta/Classes/scripts/formula-expressions")
> ```

> [!question] Open
> - Media local and ref, from [[Vault Media]]: whether a media object also records where its local copy lives (`V:\Media\…`), beside `source_url` and `thumbnail`.
> - YouTube clip pages use the Web Clipper's names (`title`, `source` as the URL, `author`), so a YouTube child class needs them mapped first.
> - No existing page carries `fileClass:` yet. Binding the ASSMedia pages means changing what ASSMedia writes, not the pages by hand.

Fileclass ignores this text. How classes and templates derive each other: [[Classes and Templates]].
