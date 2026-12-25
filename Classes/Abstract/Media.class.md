---
type: class
tags:
  - class
created_by: claude
icon: clapperboard
version: "2.0"
baseFile: Meta/Bases/Media.base
base: "[[Meta/Bases/Media.base]]"
fieldsOrder:
  - source_platform
  - source_id
  - source_url
  - title
  - source_author
  - source_author_name
  - published
  - saved
  - media
  - duration
  - files
  - lists
  - link
  - pinned
  - cover
  - banner
  - people
  - subjects
  - themes
  - hashtags
  - domain
  - description
  - tagged
  - online
  - thumbnail
fields:
  - name: source_id
    id: m1i5id
    type: Input
    options: {}
    path: ""
  - name: title
    id: m2t4tl
    type: Input
    options: {}
    path: ""
  - name: duration
    id: m7d6dr
    type: Input
    options: {}
    path: ""
  - name: lists
    id: m8l3ls
    type: Multi
    options: {}
    path: ""
  - name: link
    id: m8k7lk
    type: Input
    options: {}
    path: ""
  - name: pinned
    id: m8p2pn
    type: Boolean
    options: {}
    path: ""
  - name: cover
    id: m8c9cv
    type: Input
    options: {}
    path: ""
  - name: banner
    id: m8b5bn
    type: Input
    options: {}
    path: ""
  - name: tagged
    id: n5g8tg
    type: Date
    options: {}
    path: ""
  - name: source_platform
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

The parent class of every media object: a post, video or image saved from somewhere, such as an Instagram save, an X bookmark or a YouTube clip. It has no notes or template of its own. Its Base lists every kind together; each platform's own Base has the views only that platform needs.

## Subtypes
Each kind of media gets a child class that inherits these fields with `extends: Abstract/Media.class`, adds its own id (`shortcode`, `tweet_id`, `video_id`…) and drops what it lacks with `excludes`, the way [[Idea.class]] extends [[Project.class]].

## Guide
### When to Make One
- **Never by hand.** ASSMedia writes one page per saved post, video or image.

## Fields
The fields are the page schema ASSMedia writes, in the same order. Its Pinterest and YouTube pages have all of it. Its Instagram and X pages have all but `banner`, `duration` and `link`. ASSMedia still writes those two in an older form, with `source` for the platform, `shortcode` or `tweet_id` for the id and `thumbnail` for the cover, until its `scripts/migrate_frontmatter.py` is run on them.

ASSMedia's page templates (`page.template.json` in each platform's folder) hold the same list of properties. The tool can't read a class and still run in another vault, so a field changed in one is changed in the other by hand.

| Field | Holds |
|---|---|
| `source_platform` | The platform: `Pinterest`, `YouTube`… `source` stays free for the file or page a note is made from. |
| `source_id` | The post's id on its platform. |
| `source_url` | The original's link. |
| `title` | The original's full title. The file name is a cut and cleaned copy. |
| `source_author` | The account that posted it, plain text. |
| `source_author_name` | That account's display name. |
| `published` | The day it was posted. |
| `saved` | The day I saved it. |
| `media` | `photo` (one image), `video` (one video) or `carousel` (2+ files). |
| `duration` | A video's length, such as `10:28`. |
| `files` | How many media files it has. Instagram and X only. |
| `lists` | The board or playlists it's saved in. |
| `link` | The web page a pin points to. |
| `pinned` | `true` shows it first in its Bases. |
| `cover` | The card's picture, which Pretty Properties also draws in the note. |
| `banner` | The picture Pretty Properties draws across the top. |
| `people` | Links to the people, characters or groups in it. |
| `subjects` | Links to concrete topics, things, works, products, places. |
| `themes` | Links to broader ideas or genres. |
| `hashtags` | Its hashtags, without `#`. |
| `domain` | Links to domain hubs, or empty. |
| `description` | One plain sentence on what it is: the platform's own words, or Claude's where those say nothing. |
| `tagged` | The day it was tagged; empty while it waits. |
| `online` | `true` while the original is still up. |
| `thumbnail` | The card's picture on an Instagram or X page not migrated yet; `cover` elsewhere. |

## Sections
Its notes are source pages ([[Source.class]]), outside the sections trial.

## Formulas
What the type's Base and the trackers and explorers that list it compute. Each expression lives in its Base; this says what it gives.

Its own Base, the explorer, and the Bases of its kinds of media:

| Formula | Base | Gives |
|---|---|---|
| `vid` | [[Meta/Bases/YouTube.base\|YouTube]] | The 11-character video id: `source_id`, else `video_id`, else the id read out of `source` |
| `thumbnail` | [[Meta/Bases/YouTube.base\|YouTube]] | `cover`, else `image_local`, else YouTube's own thumbnail for `vid` |
| `channel` | [[Meta/Bases/YouTube.base\|YouTube]] | `source_author_name`, else a clipped note's `author` |
| `address` | [[Meta/Bases/YouTube.base\|YouTube]] | `source_url`, else a clipped note's `source` |
| `platform` | [[Meta/Bases/Media.base\|Media]], [[Media.explorer.base\|Media.explorer]] | `source_platform`, else `source` on an X or Instagram page not migrated yet |
| `by` | [[Meta/Bases/Media.base\|Media]], [[Media.explorer.base\|Media.explorer]] | `source_author_name`, else `source_author` |
| `picture` | [[Meta/Bases/Media.base\|Media]], [[Media.explorer.base\|Media.explorer]] | `cover`, else `thumbnail`, else YouTube's own thumbnail |

[[Meta/Bases/Instagram Saves.base|Instagram Saves]] and [[Meta/Bases/X Bookmarks.base|X Bookmarks]] compute only `picture`: `cover`, else `thumbnail`. [[Meta/Bases/Pinterest Saves.base|Pinterest Saves]] computes none.

> [!example]- Expressions, read from the Bases
> ```dataviewjs
> await dv.view("Meta/Classes/scripts/formula-expressions")
> ```

> [!question] Open
> - Media local and ref, from [[Vault Media]]: whether a media object also records where its local copy lives (`V:\Media\…`), beside `source_url` and `thumbnail`.
> - YouTube clip pages use the Web Clipper's names (`title`, `source` as the URL, `author`), so a YouTube child class needs them mapped first.
> - No existing page carries `fileClass:` yet. Binding the ASSMedia pages means changing what ASSMedia writes, not the pages by hand.

## Every media object
![[Media.base]]

Fileclass ignores this text. How classes and templates derive each other: [[Classes and Templates]].
