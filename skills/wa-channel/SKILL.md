---
name: wa-channel
description: Run a WhatsApp Channel as a one-way noticeboard people choose to follow: promise, rhythm, update shape and honest growth. Use when announcements belong in public, not in private chats.
---

# wa-channel

A Channel is the one WhatsApp surface built for broadcasting:
followers opt in by following, updates sit outside the chat list,
and nobody's private inbox pays for your announcement. That makes
it the honest home for news - and a quiet room that punishes
irregular, chatty posting with unfollows you will never see
explained.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `wa-core` instead of writing around the gap.

## Inputs

- What followers reliably get, and what belongs in chat instead
- The rhythm you can keep on your worst week, not your best
- How people find the channel: profile link, Status, shop, packaging
- Follower count and update history from your own counts, if any

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write the promise in one sentence a follower would repeat: what lands here, how often, and what never does.
2. Set the rhythm to the hours you actually have. A kept weekly update beats a daily burst then silence.
3. Shape each update for the Updates tab: first line carries the news, media earns its place, one link or catalog tap at most.
4. Keep service and selling in their rooms: questions go to chat, orders to the catalog, the channel announces.
5. Grow by invitation where trust already exists - profile, Status, receipts - never by adding people.
6. Score updates with tools/content_scorer.py --type channel and lint before posting. Fix the weakest component, then re-run.

## Output

Return the WhatsMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Channel promise, rhythm and update template
- The next three updates drafted to the template
- Where the follow invitation lives, surface by surface

## Example

Promise: 'One stock and story update every Thursday; orders
and questions stay in chat.' Thursday update opens with the news,
one photo, and the catalog link. Nothing else that week.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Treating the channel as a second chat and posting every thought
- Announcing in the channel what followers needed in private, like order problems
- Buying followers or begging in groups; empty reach reads as spam
- Going silent for a month, then returning with a sale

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
intelligence/retention/retention-patterns.json
shared/guidelines/platform-facts.md      surfaces, consent, safety
```
