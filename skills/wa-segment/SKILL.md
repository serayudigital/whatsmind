---
name: wa-segment
description: Organise chats with labels and segments that match consent and behaviour: who asked for what, who bought, who needs care. Use when every broadcast goes to everyone because the inbox has no memory.
---

# wa-segment

Labels are the inbox's memory. Used well, they are how a small
team remembers who opted into stock news, who is waiting on a
repair, and who asked never to be marketed to. Used badly, they
are coloured stickers on chaos. This skill designs the smallest
label set that changes what you send.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/products.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `wa-core` instead of writing around the gap.

## Inputs

- The distinctions that change a message: consent type, buyer stage, service state
- Current labels, if any, and which ones nobody uses
- Who applies labels, when in the chat, and who cleans them up
- Broadcast lists in use and how each maps to consent

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Keep only labels that change an action: a different message, a different frequency, or a human follow-up.
2. Separate consent labels from behaviour labels; 'bought once' is not permission to broadcast.
3. Write the labelling moment into the workflow: after opt-in, after payment, after a complaint opens.
4. Map each broadcast list to one consent label and audit the overlap; anyone in a list without the label leaves.
5. Schedule a monthly label cleanup: stale service labels closed, dead segments merged, counts recorded.
6. Score segment definitions with tools/content_scorer.py --type generic; the weakest component is usually the exit path.

## Output

Return the WhatsMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Label set with the action each label triggers
- Broadcast list to consent label map, audited
- Labelling workflow and monthly cleanup owner

## Example

Five labels survive: stock-news opt-in, waiting-repair,
paid-awaiting-ship, wholesale, do-not-market. The Thursday
broadcast goes only to the first; the last label overrides every
list, every time.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- A label for every mood, applied by nobody
- Treating a purchase as marketing consent
- Segments built from scraped or bought contact lists
- No do-not-market label, so opt-outs live in someone's memory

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
shared/brand-memory/audience.md
shared/guidelines/platform-facts.md      surfaces, consent, safety
```
