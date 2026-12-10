---
type: class
tags:
  - class
created_by: claude
icon: key-round
version: "2.0"
baseFile: Meta/Bases/Account.base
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

The fields of an account with a service: where and how to sign in, what it costs, when it renews, and the pictures its card shows. Secrets stay in the password manager; `pw_entry` names the entry that holds them. Its template is [[Account.template|Account]], and [[Account Wizard.template|Account Wizard]] fills one in step by step. New accounts start in `Inbox/`.

## Every account
![[Account.base]]

Fileclass ignores this text. How classes, templates and Bases fit together: [[Classes and Templates]].
