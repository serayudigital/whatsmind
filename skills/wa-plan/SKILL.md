---
name: wa-plan
description: Build a WhatsApp plan sized to real operator hours: surfaces in the right order, rhythm, service promise and offers. Use quarterly, or when activity feels busy but customers still wait.
---

# wa-plan

Most WhatsApp chaos is a sequencing problem: broadcasts before
consent, a channel before a rhythm, a catalog nobody maintains.
This skill orders the surfaces by the trust they spend and the
hours they eat, then writes a plan the smallest week can keep.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/products.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `wa-core` instead of writing around the gap.

## Inputs

- Operator hours per week, honestly, including who answers chat
- Current surfaces: profile, catalog, Status, channel, groups, broadcast lists
- Where customers actually arrive from today, in your own counts
- The one outcome this quarter: replies, orders, repeat buyers, calmer inbox

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Audit the foundation first: profile, hours, catalog truth, greeting and away messages. Fix before growth.
2. Assign each surface one job: chat serves, catalog sells, Status proves, channel announces, broadcast reminds the opted-in.
3. Set rhythms the worst week survives: Status days, channel day, broadcast ceiling, service hours.
4. Sequence growth after service: click-to-WhatsApp and invitations only when replies are answered inside the promise.
5. Write the stop list: surfaces and habits deliberately not run this quarter, with the reason.
6. Check the sequence with tools/beats.py; score the plan text with tools/content_scorer.py --type generic.

## Output

Return the WhatsMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Quarter plan: surfaces, jobs, rhythms, owners
- The order of work, foundation before growth
- Stop list with reasons, so scope stays honest

## Example

Weeks one and two: catalog truth and away message. Week
three: Status rhythm starts. Channel launches in week five, once
Thursday updates have somewhere to come from. Broadcast stays
paused until opt-in is rebuilt.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Launching every surface in the same week with one pair of hands
- Growth spend while unanswered chats pile up
- A plan that assumes the owner never sleeps or falls ill
- No stop list, so everything is a priority and nothing ships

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
shared/templates/content-brief.md
intelligence/performance/performance-model.json
```
