---
name: wa-offer
description: Plan offers, promotions and sponsored messages on WhatsApp honestly: who consented, what it costs, what stays free, disclosure inside the message. Use before any discount goes to a list or channel.
---

# wa-offer

An offer on WhatsApp spends the same trust as a service message
earns. Sent to the opted-in, priced honestly, with the exit
visible, it is a service. Blasted to everyone with a fake deadline,
it is how numbers get banned. This skill designs the first kind
and refuses the second.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `wa-core` instead of writing around the gap.

## Inputs

- The offer truth: price, limit, deadline, and why it exists
- Who consented to offers specifically, separate from service updates
- What stays free or full-price for everyone else
- Stock or capacity that caps the offer honestly

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Send offers only to the offer-consented segment; service opt-in is not a marketing licence.
2. State price, limit and deadline in the message, with the real reason: end of batch, slow Tuesday, anniversary.
3. Put disclosure inside the message for sponsored or affiliate offers, early enough to survive a forward.
4. Keep the free line whole: regular service, catalog and channel rhythm do not degrade to push the offer.
5. Cap by real capacity and say when it is gone; a sold-out offer still being blasted reads as bait.
6. Score with tools/content_scorer.py --type offer; undisclosed sponsored content fails the gate.

## Output

Return the WhatsMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Offer message ready to paste, disclosure and exit included
- Audience segment and its consent basis
- Capacity cap, deadline truth and sold-out message

## Example

'For the stock-news list: Thursday baskets are 10% off
until Saturday, twelve pieces, then back to catalog price. Reply
STOP for no more offers.' The discount, the cap and the exit share
one message.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Fake countdowns that reset every week
- Offers to the service list because it is bigger
- Sponsored products dressed as personal recommendations
- Prices in the message that the catalog contradicts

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
tools/caption_linter.py
shared/brand-memory/products.md
shared/brand-memory/prohibited-claims.md
```
