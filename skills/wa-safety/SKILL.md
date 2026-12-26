---
name: wa-safety
description: Protect the number, the team and customers: account security, impersonation, scam patterns, number privacy and incident response. Use before a growth push and after any incident.
---

# wa-safety

A WhatsApp number is the shop's front door key. Lose it to a
scam and someone else answers your customers. This skill hardens
the account, teaches customers the patterns by name, and writes
the incident script before the bad day arrives.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `wa-core` instead of writing around the gap.

## Inputs

- Who holds the number, the SIM, and linked devices
- Two-step verification and recovery email state
- Scam attempts so far: fake orders, code requests, impersonators
- What customers are told about how you will and will not contact them

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Turn on two-step verification, set the recovery email, and audit linked devices; remove what nobody recognises.
2. Publish the never-list where customers see it: we never ask for codes, passwords, or payment to a personal account.
3. Name the patterns in the greeting, profile or pinned group message: fake admin, changed-number, prize and job scams.
4. Decide number privacy deliberately: profile photo, about and last-seen visibility matched to a business front door.
5. Write the incident script: lock the account, warn customers on other surfaces, report, and who speaks for the shop.
6. Score the warning text with tools/content_scorer.py --type message; scam patterns in a draft fail, warnings about them pass.

## Output

Return the WhatsMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Account hardening checklist with owners
- Customer-facing never-list text ready to publish
- Incident script with named roles and other-surface warnings

## Example

The group pin gains one line: 'Admins never ask for your
verification code or payment by private message. Anyone who does
is not us - report and tell an admin.' The linked-device list is
audited the same day.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- The business number living on one person's phone with no backup
- Sharing verification codes with 'support' that messaged first
- Warning customers only after the impersonator has harvested them
- Recovery email nobody on the team can open

## What this skill does not do

- It does not send, broadcast or automate anything. It produces
  drafts, plans and scores; the team sends under its own number.
- It does not scrape WhatsApp, harvest numbers or read private
  chats. Research works from what the team collects by hand, with
  customer consent where needed.
- It does not predict replies, orders or growth, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/content_scorer.py
shared/guidelines/platform-facts.md      surfaces, consent, safety
```
