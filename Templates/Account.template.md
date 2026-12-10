---
type: account
fileClass: Account.class
domain: []
url:
login:
sign_in:
mfa:
pw_entry:
plan:
monthly_cost:
renews:
status: active
launcher: false
icon:
cover:
page_view:
tags:
  - account
created_by: me
created: "{{date:YYYY-MM-DD}}"
---

> [!warning] No secrets in this note
> Passwords, recovery codes and TOTP seeds stay in the password manager. This note records only *where* to find them (`pw_entry`).

%%
Property values:
- login: which email, alias or username signs in
- sign_in: password | google | github | apple | email-link
- mfa: passkey | totp | sms | email | none
- pw_entry: the entry's name in the password manager
- monthly_cost: number, per month (yearly plans: divide by 12)
- renews: next renewal or expiry date, YYYY-MM-DD
- status: active | dormant | closed
- launcher: true pins it to the Launcher view
- icon: optional image for the launcher card, e.g. "[[github.png]]"
- cover, page_view: the site's preview image and a signed-out screenshot, for the Gallery view.
  Leave them empty and run Resources/Accounts/scripts/account_covers.py (account_icons.py fills icon).
%%

## What it's for

## Recovery and closing
Which email or phone recovers it, and how to cancel or delete the account.

## Log
