---
name: wa-experiment
description: Design one-variable WhatsApp experiments judged on your own baseline: send time, first line, segment, offer shape. Use when the team argues from taste.
---

# wa-experiment

Most WhatsApp arguments - morning or evening, photo or text,
Thursday or Friday - are one honest experiment away from ending.
This skill designs the smallest test that can actually answer,
with blocks counted as a cost, not a footnote.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `wa-core` instead of writing around the gap.

## Inputs

- The argument, stated as two options and one metric
- Baseline counts for that surface and type, from your history
- Audience size and how it can be split without breaking consent
- What result would change behaviour, agreed before sending

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Change one variable: time, first line, media, segment or offer shape. Everything else stays boringly identical.
2. Split comparable audiences or alternate comparable weeks; never test on the whole list at once.
3. Count replies, orders and blocks per 1,000 sent for both arms with tools/analytics.py.
4. Respect the sample: if counts are too small to separate, say so and run longer instead of declaring a winner.
5. Write the decision and the next question; an experiment that changes nothing was entertainment.

## Output

Return the WhatsMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Experiment design: variable, arms, metric, decision rule
- Counts per 1,000 for both arms, blocks included
- Decision taken and the next question it opens

## Example

Stock news alternates 09:00 and 19:00 for four Thursdays.
Replies per 1,000 favour morning, blocks equal. The rhythm moves,
the argument ends, and the next test is photo versus text.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Changing time, copy and segment in the same send
- Declaring a winner from three replies
- Testing on customers who never consented to the surface
- Ignoring blocks because the winning arm sold more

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
tools/analytics.py
tools/hookscore.py
intelligence/performance/performance-model.json
```
