---
name: wa-catalog
description: Build a WhatsApp catalog customers can actually shop: honest photos, complete prices, collections that match how people ask. Use when the catalog exists but orders still start with 'price please'.
---

# wa-catalog

The catalog is your shop shelf inside the chat. When it is complete,
the conversation starts at 'I want this one'; when it is stale,
every chat starts with price questions and ends with suspicion.
This skill treats the catalog as inventory truth, not a gallery.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `wa-core` instead of writing around the gap.

## Inputs

- The real product list with prices, variants and stock truth
- Photos you own, showing the actual item at phone size
- How customers ask: by use, by size, by budget, by occasion
- Delivery, payment and return facts the catalog must not contradict

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Cut the catalog to what you can actually fulfil this week. A smaller true shelf outsells a large stale one.
2. Name items the way customers ask for them, with the variant in the name, not buried in the description.
3. Every item carries price, what is included, and the one limit buyers always ask about: size, lead time, minimum order.
4. Group into collections that mirror questions, not your warehouse: 'under Rp100k', 'ready today', 'made to order'.
5. Write descriptions that answer the next chat question before it is asked, and end with how ordering works.
6. Score item text with tools/content_scorer.py --type catalog. Fix the weakest component, then re-run.

## Output

Return the WhatsMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Catalog structure: collections and the items in each
- Item names, prices and descriptions ready to enter
- The stale items removed and the restock truth for each

## Example

Collection 'Ready today' holds six items with real photos
and prices. The made-to-order basket says '7 days, half payment to
start' in its description, so the chat starts informed instead of
surprised.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Prices hidden to force a chat; customers read it as a trap
- Supplier photos of a product you do not quite sell
- Sold-out items left listed for months
- Descriptions copied from a marketplace listing, links and all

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
shared/brand-memory/products.md
shared/brand-memory/visual-guidelines.md
```
