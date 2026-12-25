---
type: class
tags:
  - class
created_by: claude
icon: key-round
version: "2.0"
baseFile: Meta/Bases/Account.base
base: "[[Meta/Bases/Account.base]]"
template: "[[Meta/Templates/Account.template.md]]"
newNotes:
  - name: Account
    folder: Inbox
    template: Meta/Templates/Account.template.md
fieldsOrder:
  - domain
  - url
  - login
  - sign_in
  - mfa
  - pw_entry
  - plan
  - monthly_cost
  - renews
  - status
  - launcher
  - icon
  - cover
  - page_view
fields:
  - name: domain
    id: e9b5br
    type: MultiFile
    options: {}
    path: ""
  - name: url
    id: vswy92
    type: Input
    options: {}
    path: ""
  - name: login
    id: mtgvow
    type: Input
    options: {}
    path: ""
  - name: sign_in
    id: 0w7gh8
    type: Input
    options: {}
    path: ""
  - name: mfa
    id: 5pi3q5
    type: Input
    options: {}
    path: ""
  - name: pw_entry
    id: x21j9d
    type: Input
    options: {}
    path: ""
  - name: plan
    id: cjkxix
    type: Input
    options: {}
    path: ""
  - name: monthly_cost
    id: iw7u78
    type: Number
    options: {}
    path: ""
  - name: renews
    id: kv3ghe
    type: Date
    options: {}
    path: ""
  - name: status
    id: 90w2wp
    type: Input
    options: {}
    path: ""
  - name: launcher
    id: p31avs
    type: Boolean
    options: {}
    path: ""
  - name: icon
    id: 6vda5i
    type: File
    options: {}
    path: ""
  - name: cover
    id: b5ukfn
    type: File
    options: {}
    path: ""
  - name: page_view
    id: gdvcpe
    type: File
    options: {}
    path: ""
---

# Account.class

An account note: one account with a service: where and how to sign in, what it costs, when it renews, and the pictures its card shows. Its template is [[Account.template|Account]], and [[Account Wizard.template|Account Wizard]] fills one in step by step.

## Guide
### When to Make One
- **One note per account with a service.** A new one starts in `Inbox/`.

### Writing One
- **No secrets in the note.** They stay in the password manager, and `pw_entry` names the entry that holds them.

## Fields
| Field | Holds |
|---|---|
| `login` | Which email, alias or username signs in |
| `sign_in` | How it signs in: `password`, `google`, `github`, `apple` or `email-link` |
| `mfa` | The second factor: `passkey`, `totp`, `sms`, `email` or `none` |
| `pw_entry` | The entry's name in the password manager |
| `monthly_cost` | The cost per month; for a yearly plan, divide by 12 |
| `renews` | The next renewal or expiry date |
| `status` | `active`, `dormant` or `closed` |
| `launcher` | `true` pins it to the Launcher view |
| `icon` | An image for the launcher card, such as `[[github.png]]` |
| `cover`, `page_view` | The site's preview image and a signed-out screenshot, for the Gallery view |

## Sections
The `##` headings every note of this type has, in this order, and what each holds. What they hold is specified here; the template carries the headings and, at most, hints in comments.

| Section | Holds |
|---|---|
| *(top)* | The "No secrets in this note" warning: passwords, recovery codes and TOTP seeds stay in the password manager, and `pw_entry` says where |
| `## What it's for` | What I use the account for |
| `## Recovery and closing` | Which email or phone recovers it, and how to cancel or delete the account |
| `## Log` | Dated entries. Claude may append here, and never rewrites the sections above |

## Formulas
What the type's Base and the trackers and explorers that list it compute. Each expression lives in its Base; this says what it gives.

| Formula | Base | Gives |
|---|---|---|
| `status_icon` | [[Meta/Bases/Account.base\|Account]] | An icon for `status`: 🟢 active, 💤 dormant, ⛔ closed, ❔ anything else |
| `mfa_icon` | [[Meta/Bases/Account.base\|Account]] | How strong the second factor is: ✅ passkey or TOTP, ⚠️ SMS or email, ❌ another method, ❔ none recorded |
| `days_left` | [[Meta/Bases/Account.base\|Account]] | Days until `renews`; empty without a renewal date |
| `gallery_image` | [[Meta/Bases/Account.base\|Account]] | The Gallery card's picture: `page_view`, else `cover`, else `icon` |
| `favicon_image` | [[Meta/Bases/Account.base\|Account]] | `favicon` shown as an image, for the table's first column |
| `missing` | [[Meta/Bases/Account.base\|Account]] | Which of login, sign-in, 2FA and password entry are still empty, joined with ` · ` |

> [!example]- Expressions, read from the Bases
> ```dataviewjs
> await dv.view("Meta/Classes/scripts/formula-expressions")
> ```

## Every account
![[Account.base]]

Fileclass ignores this text. How classes, templates and Bases fit together: [[Classes and Templates]].
