---
name: wa-analytics
description: Read your own WhatsApp counts back as decisions: sent, read, replies, blocks and orders per surface and type. Use monthly or after a campaign, with numbers you counted yourself.
---

# wa-analytics

WhatsApp gives businesses fewer dashboards than social platforms,
which is a gift: the numbers you count by hand are the ones that
matter. Replies and blocks per thousand sent, by surface and
type, read against your own baseline - never against a benchmark
nobody published for your shop.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `wa-core` instead of writing around the gap.

## Inputs

- History table you filled in: date, surface, type, sent, read, replies, blocks, orders
- Draft scores recorded at send time, if you kept them
- The decision this reading must inform

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Check the table before the conclusions: missing sends and changed definitions noted, small samples flagged.
2. Run tools/analytics.py for medians per 1,000 sent by surface and type, blocks included as cost.
3. Compare like with like: broadcast against broadcast, Status against Status, never a channel update against a private chat.
4. Read the score check honestly: did higher-scored drafts actually earn more replies for you?
5. Decide one change - frequency, segment, shape - and write what count would prove it wrong next month.

## Output

Return the WhatsMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Medians per 1,000 by surface and type, weakest named
- Block cost reading with the send that caused it
- One decision with the count that would reverse it

## Example

Broadcast medians show stock updates earning replies with
near-zero blocks, while Friday offers earn orders and a block
spike. The decision: offers move to the smaller consented segment,
stock news keeps the full list.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Comparing raw replies across lists of different sizes
- Hiding blocks because orders looked good
- Two sends treated as a trend
- Benchmarks copied from a blog about a different business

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
tools/analytics.py
tools/swipe.py
intelligence/performance/performance-model.json
```
