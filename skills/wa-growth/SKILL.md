---
name: wa-growth
description: Grow the WhatsApp audience honestly: click-to-WhatsApp invitations, opt-in moments and being findable where customers already are. Use when service is answered inside its promise and the house is ready for guests.
---

# wa-growth

WhatsApp growth is an invitation problem, not a reach problem.
People arrive from a tap - an ad, a profile, a receipt, a friend -
and stay if the first chat answers fast and honestly. This skill
designs those doorways and the opt-in moment inside them, and
refuses every shortcut that ends in blocks or a banned number.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `wa-core` instead of writing around the gap.

## Inputs

- Where customers already meet you: shop, socials, packaging, marketplace, word of mouth
- The first-chat promise: what a new contact gets and how fast, in hours
- Reply capacity: who answers a surge, and what breaks first
- Current arrival counts per doorway, from your own tally

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Fix the first chat before buying taps: greeting, hours, catalog and one clear next step.
2. Design each doorway with its own pre-filled opening message, so you know which door they used and they never face a blank box.
3. Write click-to-WhatsApp ad copy that promises exactly what the chat delivers; a baited first message poisons the thread.
4. Build the opt-in moment into service: after a good outcome, invite them to save the number and choose updates, with the frequency stated.
5. Cap growth to reply capacity. A queue of unanswered first chats is anti-marketing with a receipt.
6. Score invitation text with tools/content_scorer.py --type message; rank doorways later with tools/analytics.py from your counts.

## Output

Return the WhatsMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Doorway map: surface, invitation text, pre-filled opener
- Opt-in script with frequency and exit stated
- Capacity ceiling and what pauses when it is hit

## Example

The receipt carries: 'Save this number for order updates
and Thursday stock news. Reply STOP anytime.' The Instagram bio
link opens chat pre-filled with 'Hi, I saw the baskets on
Instagram' - the doorway names itself.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Ads that promise a discount the chat then negotiates away
- Adding contacts to broadcast lists they never joined
- Growth while first replies take a day
- Incentives for saving the number that attract prize hunters, not buyers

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
tools/analytics.py
intelligence/trends/trend-signals.json
shared/guidelines/platform-facts.md      surfaces, consent, safety
```
