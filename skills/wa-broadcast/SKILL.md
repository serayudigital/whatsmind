---
name: wa-broadcast
description: Plan broadcast list messages that only reach people who asked: opt-in audience, saved-number reality, frequency discipline and an exit in every send. Use before any message goes to more than a handful of contacts.
---

# wa-broadcast

A broadcast list is not a mailing list with better open rates. It
lands in the private chat list, it only reaches people who saved
your number, and every send is judged against the block button.
This skill treats consent, frequency and the exit line as the
message, not the fine print under it.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `wa-core` instead of writing around the gap.

## Inputs

- Who is on this list and exactly how each person opted in
- What they were promised when they opted in, and how often
- The one update worth interrupting their chat list for
- When the last broadcast went out, and what it earned: replies, blocks, orders from your own counts

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Audit the audience first: anyone who did not opt in, or who never saved your number, does not belong in the send. Say so plainly.
2. Check the promise: if opt-in promised weekly stock updates, a daily flash sale breaks it however good the discount is.
3. Write one update with the news in the first line, because the chat list preview is where the block decision happens.
4. Put the exit inside the message: how to stop these, in words a tired person understands at a glance.
5. State the send window inside your stated hours, and the frequency this send keeps or breaks.
6. Score with tools/content_scorer.py --type broadcast; it fails a broadcast with no consent line. Lint, fix the weakest component, re-run.

## Output

Return the WhatsMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Broadcast text ready to paste, exit line included
- Audience definition: who is in, who was removed and why
- Consent basis and frequency check, stated separately

## Example

'Stock update you asked for: the woven baskets are back in
the catalog.' One photo, one line on price from the catalog, then:
'Reply STOP and these updates end; your orders still reach us
here.' Sent inside shop hours, a week after the last one.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Buying or scraping numbers and calling the list an audience
- Broadcasting to everyone because segmenting felt like work
- Hiding the exit, then reading blocks as a mystery
- Sending at midnight because the discount expires at dawn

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
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, consent, safety
```
