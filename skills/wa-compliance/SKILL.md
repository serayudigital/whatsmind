---
name: wa-compliance
description: Stay inside WhatsApp policy and the law of consent: opt-in records, message categories, frequency, blocks as signal, and ban-risk habits to stop. Use before scaling sends or after a warning.
---

# wa-compliance

WhatsApp enforces consent with blocks, reports and bans, and it
does not send a detailed explanation. The teams that survive treat
policy as design material: opt-in recorded, categories respected,
frequency defended. This skill audits the habits that quietly
accumulate risk.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `wa-core` instead of writing around the gap.

## Inputs

- How opt-in is captured and recorded for each list and segment
- Send volumes and frequency per surface, from your own counts
- Block and report signals you can see, and when they spike
- Tools in use: official app, API provider, or anything unofficial

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Map every send type to its consent: service replies, utility updates, marketing offers. Unmapped sends stop.
2. Check the opt-in record: who, when, what was promised. A list without records is treated as no consent.
3. Read blocks as data: which send, which segment, what changed. Rising blocks cut frequency before any appeal.
4. Remove unofficial automation and number-harvesting tools from the workflow; short-term reach, long-term ban.
5. Write the frequency ceiling per segment and the person who can break it, with the reason recorded.
6. Score the riskiest current message with tools/content_scorer.py --type broadcast and fix what the gate flags.

## Output

Return the WhatsMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Consent map: send type, basis, record location
- Frequency ceilings per segment with owners
- Risk habits stopped, named plainly, with replacements

## Example

The audit finds the wholesale list was built from an old
event sheet with no opt-in record. Sends to it pause, a single
re-permission message goes to known buyers, and the list restarts
smaller and defensible.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Treating silence as consent because nobody complained yet
- Unofficial bulk-sender tools on the main business number
- Appealing a ban while the habit that caused it continues
- Marketing dressed as utility to dodge category rules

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
shared/guidelines/platform-facts.md      surfaces, consent, safety
```
