---
name: wa-profile
description: Audit the WhatsApp Business profile as a storefront: name, photo, description, hours, catalog link and the first chat a stranger gets. Use before a growth push or when chats start with basic questions.
---

# wa-profile

The profile is the shop sign, the opening hours and the first
impression in one screen. Strangers decide from it whether this
number is a real business or a risk. This skill audits that screen
the way a cautious customer reads it, top to bottom.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `wa-core` instead of writing around the gap.

## Inputs

- Current profile: name, photo, description, category, hours, address or service area
- What a stranger must understand in ten seconds
- The greeting message and catalog state behind the profile
- Trust proof you can honestly show: years, location, reviews elsewhere

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Read the name as a stranger: business name first, no keyword stuffing, matches the sign and the invoice.
2. Check the photo at chat-list size: recognisable logo or face, not a flyer shrunk to a dot.
3. Write the description as promise plus boundary: who it serves, what lands weekly, hours, who should use email instead.
4. Align hours, catalog and greeting so the profile never promises what the chat contradicts.
5. Judge against shared/knowledge/profile_rubric.json, marked REVIEWED, and score the description with tools/content_scorer.py --type profile.

## Output

Return the WhatsMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Profile audit against the rubric, weakest item first
- Rewritten name, description and hours ready to enter
- The first-chat path a stranger walks, step by step

## Example

Description becomes: 'Woven baskets and repairs, made in
the shop. Open Mon-Sat 09:00-17:00. Catalog has today's shelf;
replies inside shop hours.' The photo becomes the shopfront sign,
readable at thumbnail size.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Keyword-stuffed names that read as spam
- Hours in the profile that the away message contradicts
- A personal photo on a business number, or the reverse
- Description promising 24/7 replies nobody staffs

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
shared/knowledge/profile_rubric.json
shared/brand-memory/visual-guidelines.md
```
