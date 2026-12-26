---
name: wa-message
description: Write one-to-one WhatsApp messages that respect the private chat: personal, specific, one ask, and easy to answer. Use for replies, follow-ups, order updates and any message sent to a named person.
---

# wa-message

A WhatsApp chat sits between family photos and the school group.
That is why it works, and why a blast dressed as a personal message
burns trust faster here than anywhere else. This skill writes for
one named person who can block you in two taps, and treats every
message as a withdrawal from an account that replies refill.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `wa-core` instead of writing around the gap.

## Inputs

- Who this person is and what they last asked or bought
- The one thing this message must achieve, in a sentence
- What you need back: a reply, a choice, a payment, or nothing
- When they will read it, and whether it can wait for hours

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Open with their context, not your announcement: their name, their order, their question, in the first line they see in the chat list.
2. One ask per message. Two asks become two messages or a short list they can answer in one reply.
3. Write the way the shop talks: short lines, plain words, formatting (*bold*, lists) only where it helps scanning on a phone.
4. Make replying effortless: a choice to tap or a question answerable in three words beats an open essay prompt.
5. Close with what happens next and when, including your hours if the answer will wait until morning.
6. Score with tools/content_scorer.py --type message and lint with tools/caption_linter.py. Fix the weakest component, then re-run.

## Output

Return the WhatsMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Message text ready to paste, first line carrying their context
- The one ask, named separately, with the easy reply shape
- Send window and what happens if they do not reply

## Example

'Hi Rina, your blue tote is packed and leaves with the courier
today.' Then the tracking note, then one ask: 'Reply 1 if the
address on the label is still right, 2 if it changed.' Nothing else
rides along.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Copy-pasting the broadcast text into a private chat and calling it personal
- A wall of text with the ask buried in the last line
- Chasing a non-reply three times in a day; silence is also an answer
- Voice notes for information the customer needs to search later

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
intelligence/hooks/hook-patterns.json
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, consent, safety
```
