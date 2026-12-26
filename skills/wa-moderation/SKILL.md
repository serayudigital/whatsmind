---
name: wa-moderation
description: Moderate WhatsApp groups like a host: rules that are enforced, spam and scam defence, warnings, removal and appeals. Use to set policy before the first incident, not during it.
---

# wa-moderation

Group moderation on WhatsApp is hospitality with a spine. Members
judge the room by what the admins tolerate, and scammers judge it
by how fast a fake admin gets removed. This skill writes the
ladder before anyone needs it, so enforcement is predictable
instead of personal.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `wa-core` instead of writing around the gap.

## Inputs

- The group's job and the behaviour that breaks it
- Admins, their hours and who can remove members
- Incidents so far: spam, scams, fights, selling in the wrong room
- What members were promised when they joined

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write five rules maximum, each observable: what counts, what happens, in words a new member understands.
2. Pin the rules with the scam warning named plainly: admins never ask for codes, passwords or payment by private message.
3. Set the ladder: reminder in group, private warning, removal, ban - and which offences skip steps, like scam links.
4. Prepare the incident script: remove, warn the group with the pattern named, report, and note it in the admin log.
5. Give removed members an appeal path to a named admin, and review appeals weekly, not in the heat of the thread.
6. Score the rules text with tools/content_scorer.py --type message; lint it for bait and scam patterns before pinning.

## Output

Return the WhatsMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Rules text ready to pin, scam warning included
- Enforcement ladder with skip-step offences named
- Incident script and appeal path with owners

## Example

Rule three: 'Selling lives in the Friday subgroup. First
post elsewhere gets a reminder, second a private warning, third
removal.' When a fake admin asks for a verification code, the
script runs: remove, warn by pattern, pin the reminder again.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Rules copied from another group that nobody enforces
- Public shaming instead of the ladder
- Admins arguing policy mid-incident
- No appeal path, so every removal becomes a feud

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
shared/guidelines/platform-facts.md      surfaces, consent, safety
```
