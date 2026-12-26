---
name: wa-human
description: The AI-fingerprint pass for WhatsApp text: messages, templates and announcements written like a person customers recognise. Use on any draft that sounds like a form letter in a chat app.
---

# wa-human

Customers can smell a template that was written by a committee -
or a model - in one line. This skill strips the stock phrases,
restores the shop's actual words, and keeps every fact intact.
It never invents slang, anecdotes or warmth the team does not
have.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/voice.md`
- `shared/brand-memory/identity.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `wa-core` instead of writing around the gap.

## Inputs

- The draft, with the facts that must survive unchanged
- Two or three real messages that sound like the shop
- Words the shop never says, from voice.md

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Run tools/detector.py for stock phrases and structural tells, then read the draft aloud once.
2. Replace corporate filler with the concrete detail only this shop would include: the day, the shelf, the name.
3. Vary sentence length the way chat actually reads: short lines, one idea each, formatting only where it scans.
4. Check every fact survived: prices, dates, hours and promises identical to the source draft.
5. Run tools/humanizer.py for remaining suggestions and apply them selectively, never wholesale.

## Output

Return the WhatsMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Rewritten draft with facts unchanged
- Stock phrases removed, listed with their replacements
- Detector score before and after

## Example

'Dear valued customer, we are thrilled to announce our
exciting new arrivals' becomes 'The baskets are back - twelve
pieces on the shelf, photos in the catalog.' Same news, a person
said it.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Adding fake slang or emojis the team would never send
- Polishing a scam or spam draft into a better one; the tools refuse
- Changing a price or date while 'just rewording'
- Making every message quirky; plain is a voice too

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
tools/detector.py
tools/humanizer.py
shared/knowledge/slop.json
shared/brand-memory/voice.md
```
