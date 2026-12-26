---
name: wa-template
description: Design message templates and quick replies that sound like the shop on its best day: variables with fallbacks, approval-ready wording and human escape hatches. Use for greetings, away messages, order updates and repeated answers.
---

# wa-template

Templates and quick replies are where a business either sounds like
itself at scale or sounds like a form letter with a logo. The
difference is variables that never render empty, wording that
survives approval, and a human door that is always visible. This
skill designs the set, not one message at a time.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `wa-core` instead of writing around the gap.

## Inputs

- The repeated moments: greeting, away, order confirmed, shipped, payment reminder, thank-you
- Which facts vary per customer and where they come from
- Whether you send from the Business app or the API, because template rules differ
- Your stated hours and the reply-time promise you can keep

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. List the moments first, then write one template per moment. A template doing two jobs does both badly.
2. Write variables as {name}, {order}, {date} with a fallback reading for each: the sentence must survive a missing value.
3. Keep marketing out of utility clothing: an order update that smuggles a discount invites rejection and blocks.
4. Add quick replies for the five questions customers actually ask, each ending with the human door: 'or type AGENT'.
5. Away and greeting messages state hours and what happens next; never promise a reply time nobody staffs.
6. Score each with tools/content_scorer.py --type template and lint. Fix the weakest component, then re-run.

## Output

Return the WhatsMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Template set with variables and fallbacks named
- Quick reply set mapped to the questions they answer
- Which surface each belongs to: app quick reply, greeting, away, or API template

## Example

Order shipped: 'Hi {name}, order {order} left the shop today
and arrives by {date}. Reply here if the address needs changing
before noon.' Fallback for a missing date: 'this week', never a
blank.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Variables that render as gaps when the data is missing
- A greeting that promises instant replies at 2 a.m.
- Quick replies so long they read as scripts, not answers
- No human escape hatch; the customer argues with a menu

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
shared/templates/content-brief.md
shared/guidelines/writing-rules.md
```
