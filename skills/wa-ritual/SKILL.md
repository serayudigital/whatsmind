---
name: wa-ritual
description: Design recurring WhatsApp rituals customers build habits around: weekly stock day, question hour, member showcase. Use when contact only happens when you want to sell something.
---

# wa-ritual

A ritual is a promise with a weekday. On WhatsApp it might be
Thursday stock news in the channel, Friday question hour in the
group, or a monthly repair clinic by chat. Rituals work because
customers learn when to look - and because the team must show up
whether or not there is something to sell.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/audience.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `wa-core` instead of writing around the gap.

## Inputs

- The surface: channel, group, Status, or broadcast to the opted-in
- The cadence the worst week survives, and who hosts it
- What members get even when nothing is for sale
- How participation is invited and credited

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Pick one ritual and one surface. Two new rituals at once means neither becomes a habit.
2. Name it so customers can ask for it by name, and fix the day and hour in every surface description.
3. Design the shape: opening line, the useful middle, member spotlight, close with next week's date.
4. Host visibly: the host replies, credits contributors by name with permission, and closes the loop next time.
5. Review after four runs with your own counts: replies, questions, quiet weeks. Kill or move it honestly if it is dead.
6. Check the ritual sequence with tools/beats.py; score the announcement with tools/content_scorer.py --type channel.

## Output

Return the WhatsMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Ritual design: name, surface, cadence, host, shape
- First four runs outlined with member invitations
- Review date and the counts that decide its future

## Example

'Thursday Shelf': the channel posts what arrived, what is
almost gone, and one customer's finished piece with permission.
Four Thursdays later the counts say replies cluster on the
showcase, so it moves to the top.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- A ritual that is only a weekly sale with a nicer name
- Cadence set by enthusiasm, abandoned by the third week
- Members featured without permission
- Never reviewing, so a dead ritual haunts the calendar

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
intelligence/retention/retention-patterns.json
```
