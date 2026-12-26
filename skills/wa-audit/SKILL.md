---
name: wa-audit
description: Audit the whole WhatsApp presence from your own numbers and eyes: profile, catalog, rhythms, consent, service load and dead weight. Use quarterly or when growth stalls.
---

# wa-audit

An audit is where the surfaces stop being separate habits and
become one presence with a trust balance. This skill walks the
whole estate - profile to labels - and returns a fix list ordered
by trust recovered per hour spent.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/products.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `wa-core` instead of writing around the gap.

## Inputs

- Surface inventory: profile, catalog, Status, channel, groups, lists, labels
- Your own counts: chats, replies, blocks, orders per surface
- Operator hours and where they actually went last month
- Customer complaints and repeated questions, tallied

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Walk as a stranger: profile, greeting, catalog, first reply. Note every contradiction between surfaces.
2. Walk as a regular: rhythm kept, consent respected, exits honoured, rituals alive or dead.
3. Read the counts per surface with tools/analytics.py; small samples named as small, blocks read as cost.
4. List dead weight: stale catalog items, silent groups, unused labels, rituals nobody attends.
5. Order fixes by trust per hour: consent and service first, cosmetics last. Assign owners and dates.
6. Score the audit summary with tools/content_scorer.py --type generic so the weakest dimension is named.

## Output

Return the WhatsMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Audit findings ordered by trust recovered per hour
- Dead weight list with merge, archive or remove decisions
- Fix list with owners and dates, foundation first

## Example

The audit finds catalog prices two months stale, a silent
group still linked from the profile, and blocks spiking after
Friday offers. Fixes run: catalog truth, unlink the group, offers
move to the consented segment only.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Auditing only the surfaces that are fun to look at
- Benchmarking against invented industry numbers
- A fix list with no owners, filed as insight
- Keeping dead surfaces because closing them feels like failure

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
tools/content_scorer.py
intelligence/performance/performance-model.json
```
