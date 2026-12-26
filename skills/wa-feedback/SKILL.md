---
name: wa-feedback
description: Ask for feedback, reviews and testimonials on WhatsApp without begging or bribing: right moment, easy shape, permission to quote. Use after a good outcome, not after every transaction.
---

# wa-feedback

The best testimonial moment is right after the problem disappears.
WhatsApp makes asking easy and abusing it easier: a customer who
feels harvested stops replying. This skill designs the ask, the
permission, and the public use so praise stays believable.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `wa-core` instead of writing around the gap.

## Inputs

- The outcome moment: delivered, repaired, solved, first success
- Where praise would live: Status, channel, catalog, website
- What you may never offer in exchange for a review
- How complaints are handled when feedback is negative

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Ask at the outcome, once, with an easy shape: 'What did it help with?' beats 'please rate us five stars'.
2. Separate feedback from marketing consent: a kind reply is not permission to publish; ask that explicitly.
3. Quote exactly, with name and context as agreed. Edited praise is advertising wearing a costume.
4. Route negative feedback to service first, in private, with the fix owned by name before any public reply.
5. Close the loop: tell customers what changed because they spoke, in the channel or Status, credited with permission.
6. Score the ask with tools/content_scorer.py --type message; check it carries no bait or incentive.

## Output

Return the WhatsMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Feedback ask text for the outcome moment
- Permission script for quoting, with exact-quote rule
- Negative feedback path into service, with owner

## Example

After delivery: 'Glad it arrived. What will you use it for
first?' If the answer glows: 'May we share that sentence on
Thursday Shelf with your first name? Exactly as written.' A no
ends it, warmly.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Discounts for five-star reviews
- Publishing chat screenshots without permission
- Asking after every order until customers mute you
- Treating complaints as reputation threats instead of service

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
shared/brand-memory/prohibited-claims.md
shared/guidelines/writing-rules.md
```
