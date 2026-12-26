---
name: wa-status
description: Plan WhatsApp Status as a 24-hour shop window: a short sequence with one job, seen by contacts who saved your number. Use for daily proof of life, restocks and reminders that should not interrupt anyone.
---

# wa-status

Status is the gentlest surface on WhatsApp: nobody is notified,
contacts who saved your number wander past, and everything expires
in a day. That makes it perfect for proof of life and useless for
anything that must be found later. This skill plans sequences, not
random photos with text on top.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `wa-core` instead of writing around the gap.

## Inputs

- The one job of this sequence: restock, reminder, proof, or invitation
- Who actually sees it: contacts who saved the number, roughly how many from your own counts
- The reply you want, and who answers those replies in hours
- What must not expire: anything permanent belongs in catalog or channel

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Give the sequence one job and three to five frames: hook, proof, detail, invitation. More frames, fewer finishers.
2. First frame carries the news in words readable at thumbnail size; faces and hands beat stock polish.
3. Put the reply path in the last frame: 'Reply here and we will hold one until closing.'
4. Time it to when your contacts actually look, from your own view counts, and keep a rhythm they can learn.
5. Check the sequence with tools/beats.py and score the caption text with tools/content_scorer.py --type status.

## Output

Return the WhatsMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Frame-by-frame sequence with caption text ready to use
- Posting window and who answers the replies
- What was deliberately kept off Status and where it lives instead

## Example

Frame one: 'Baskets back, twelve pieces.' Frame two: hands
packing one. Frame three: price and sizes. Frame four: 'Reply
BASKET and we hold yours until 17:00.' Posted when the shop opens,
answered by the person on shift.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Posting the price list only on Status, then wondering why nobody can find it
- Ten frames of catalogue screenshots nobody taps through
- Text so small it only reads on the phone that made it
- Status as the only announcement for a closure or delay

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
tools/beats.py
tools/content_scorer.py
tools/caption_linter.py --caption
shared/brand-memory/visual-guidelines.md
```
