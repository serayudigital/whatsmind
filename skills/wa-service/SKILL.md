---
name: wa-service
description: Design customer service on WhatsApp: stated hours, first-reply promise, triage, handoffs and closing the loop. Use when chats wait too long or every answer depends on one person.
---

# wa-service

On WhatsApp, service speed is read as character. A fast honest
'we open at nine, your question is first in line' beats silence
followed by a perfect answer. This skill designs the promise, the
triage behind it, and the handoff so no customer repeats
themselves to a second human.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `wa-core` instead of writing around the gap.

## Inputs

- Real staffed hours and who is on chat in each block
- The questions that arrive most, counted, with the answers that work
- What must never be promised: times, refunds, stock you cannot verify
- Escalation truth: who can approve money back, and how fast

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Publish hours everywhere the number appears: profile, greeting, away message, catalog footer.
2. Set a first-reply promise the worst day keeps, and an away message that says when the answer comes.
3. Triage by urgency, not arrival: safety and payment problems first, price questions with catalog links, praise last but answered.
4. Write handoff notes inside the chat labels so the next human reads context, not a cold thread.
5. Close every service chat with a summary and the next step owned by name: who does what by when.
6. Check the service flow sequence with tools/beats.py; score away and greeting text with tools/content_scorer.py --type template.

## Output

Return the WhatsMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Hours, first-reply promise and away/greeting text
- Triage order with quick replies for the top questions
- Handoff and escalation rules with named owners

## Example

Away message: 'The shop is closed; we reply from 09:00 in
the order chats arrived. If this is about a payment problem, write
PAYMENT first and it jumps the queue.' Morning triage follows that
order exactly.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- A 24/7 promise staffed by one tired owner
- Customers repeating order numbers to three different people
- Closing chats without saying what happens next
- Answering fast with guesses about stock or refunds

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
shared/brand-memory/voice.md
shared/guidelines/writing-rules.md
```
