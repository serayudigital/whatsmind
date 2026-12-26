---
name: wa-community
description: Design WhatsApp Communities and groups with a job: announcement home, subgroup structure, welcome path and admin load. Use when one group chat has become noise, or a community is planned.
---

# wa-community

A WhatsApp group is a room where everyone's phone buzzes. A
Community gives that room a hallway: one announcement space and
subgroups with jobs. This skill designs the smallest structure
that holds real behaviour, because every extra group is another
room somebody must host at midnight.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `wa-core` instead of writing around the gap.

## Inputs

- What members actually talk about, counted from the current group
- Who hosts, in which hours, and who is backup
- What belongs in announcements versus discussion versus private chat
- Membership truth: who is in, who should not be, how people join

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Name the one job of the community in a sentence members would repeat; if it is 'everything', split or shrink.
2. Put announcements in the announcement group and discussion in subgroups by topic members already use.
3. Write the welcome path: description, pinned rules, first action a newcomer can take in a minute.
4. Set permissions deliberately: who can post where, who can add members, what only admins send.
5. Plan the admin rota and the quiet hours; a community that needs the owner awake is a liability.
6. Check the launch sequence with tools/beats.py and score the welcome text with tools/content_scorer.py --type message.

## Output

Return the WhatsMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Community structure: announcement home and subgroups with jobs
- Welcome path and rules text ready to pin
- Admin rota, permissions and quiet hours

## Example

A cooking community keeps announcements for class dates,
subgroups for recipes and market finds, and a strict rule: selling
lives in one subgroup on Fridays. New members introduce their city
and one dish they want to learn.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- One giant group for announcements, chat, selling and support
- Subgroups created for topics nobody has raised yet
- Invite links posted publicly with no approval step
- The owner as the only admin, host and referee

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
shared/guidelines/platform-facts.md      surfaces, consent, safety
```
