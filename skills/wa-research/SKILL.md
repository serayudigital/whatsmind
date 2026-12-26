---
name: wa-research
description: Learn what customers need from material you collect yourself: repeated chat questions, catalog taps, Status replies and exit reasons. Use before building templates, collections or offers.
---

# wa-research

Your chat history already contains the research: the same five
questions, the price asked forty times, the reply that never came.
This skill turns what the team collects by hand, with consent,
into decisions - without scraping anyone's private conversation.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/competitors.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `wa-core` instead of writing around the gap.

## Inputs

- Repeated questions from your own inbox, counted by hand
- Status replies, catalog enquiries and channel reactions you noted
- Reasons people gave for not buying, blocking or leaving, when known
- The decision this research must inform, named in one sentence

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Count before quoting: tally repeated questions for two weeks; memory overweights the loudest customer.
2. Separate what people ask from what they do: price questions beside catalog taps tell different stories.
3. Note the exact words customers use; those words become catalog names, quick replies and first lines.
4. Record exit and block reasons only when customers stated them. Never invent a motive to fill a table.
5. Rank candidate topics with tools/trend_analyzer.py from your own counts, then decide with the weakest factor named.

## Output

Return the WhatsMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Counted question table with customer wording preserved
- The decision the evidence supports, and what it rules out
- Gaps named honestly: what you still do not know

## Example

Two weeks of tallies show 'how long to make' asked more
than price. The catalog descriptions gain lead times, the greeting
gains the answer, and the planned discount broadcast is dropped:
the friction was uncertainty, not cost.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Reading private chats of customers for research they never agreed to
- One angry message treated as a trend
- Asking leading questions in a poll, then believing the result
- Research with no decision attached, filed and forgotten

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
tools/trend_analyzer.py
tools/swipe.py
intelligence/trends/trend-signals.json
shared/brand-memory/audience.md
```
