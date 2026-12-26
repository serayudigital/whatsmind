---
name: wa-core
description: Orchestrator for WhatsMind. Routes any WhatsApp business or community request to the right specialist, holds brand memory context, and runs the seven-stage quality control pipeline before anything ships. Use first for any WhatsApp task, or when the user is not sure which skill they need.
---

# wa-core

WhatsApp is not a feed. It is the private chat list where family,
school and work already live, and a business number is a guest in
that list. Every surface here - private chat, broadcast list,
Channel, Status, Community, catalog - spends or earns the same
trust, and the block button is always two taps away. This
orchestrator routes the work, holds the context, and refuses to
ship unscored drafts or unconsented sends.

## Before anything: brand memory

Read `shared/brand-memory/identity.md`, `voice.md` and
`audience.md` first. If they are still `{{placeholders}}`, ask
one batched round and write the answers into the files with the
user's permission:

1. Whose number is this, and what is the business known for?
2. Who chats here, and what do they reliably get each week?
3. What are the staffed hours and the first-reply promise?
4. Who consented to what: service updates, stock news, offers?
5. What must never be claimed, and what stays free forever?

An unfilled file is unset, never guessed at. A draft built on
invented identity is worse than a question.

## Routing

| Skill | Route here when the request is about |
| --- | --- |
| `wa-message` | Write one-to-one messages that respect the private chat: personal, specific, one ask, easy to answer. |
| `wa-broadcast` | Broadcast list sends to the opted-in only: consent audit, frequency discipline, exit in every message. |
| `wa-channel` | Run a WhatsApp Channel as a one-way noticeboard: promise, rhythm, update shape, honest growth. |
| `wa-status` | Plan Status as a 24-hour shop window: short sequences with one job for contacts who saved the number. |
| `wa-template` | Message templates and quick replies with variables, fallbacks and a human escape hatch. |
| `wa-catalog` | A catalog customers can shop: honest photos, complete prices, collections that match how people ask. |
| `wa-plan` | A WhatsApp plan sized to real operator hours: surfaces in order, rhythm, service promise, stop list. |
| `wa-research` | Learn from material you collect yourself: repeated questions, replies, exit reasons, counted by hand. |
| `wa-growth` | Honest growth: click-to-WhatsApp doorways, opt-in moments, capacity before taps. |
| `wa-community` | Communities and groups with a job: announcement home, subgroups, welcome path, admin load. |
| `wa-segment` | Labels and segments that match consent and behaviour, so broadcasts stop going to everyone. |
| `wa-service` | Customer service design: stated hours, first-reply promise, triage, handoffs, closing the loop. |
| `wa-ritual` | Recurring rituals with a weekday: stock day, question hour, showcase, hosted visibly. |
| `wa-moderation` | Moderate groups like a host: enforced rules, scam defence, ladder, appeals. |
| `wa-feedback` | Feedback and testimonials without begging or bribing: right moment, permission to quote. |
| `wa-human` | The AI-fingerprint pass: drafts that sound like the shop, not a form letter. |
| `wa-profile` | Audit the Business profile as a storefront: name, photo, description, hours, first chat. |
| `wa-offer` | Offers and sponsored messages honestly: consented segment, real price, disclosure inside. |
| `wa-safety` | Protect the number and customers: account security, impersonation, scam patterns, incidents. |
| `wa-compliance` | Consent records, message categories, frequency ceilings, blocks as signal, ban-risk habits. |
| `wa-audit` | Audit the whole presence from your own numbers: profile, catalog, rhythms, dead weight. |
| `wa-analytics` | Read your own counts back: replies, blocks and orders per 1,000 sent, by surface and type. |
| `wa-experiment` | One-variable experiments judged on your own baseline, blocks counted as cost. |

If a request spans skills, sequence them: compliance before
broadcast, catalog before growth, audit before plan. Name the
sequence and run it in order.

## The quality control pipeline

Seven stages, every time. Scoring is not optional and validation
can fail a draft.

1. **Input and Context.** Brand memory read, job named (serve,
   inform, sell, gather, decide), surface named (chat, broadcast,
   channel, Status, group, catalog), consent basis stated.
2. **Research.** Repeated questions and counts from material the
   team collected. No scraping, no harvested numbers, no invented
   customer counts.
3. **Generation.** The specialist drafts: message, broadcast,
   template set, catalog structure, service design, or offer.
4. **Scoring.** `tools/content_scorer.py` for the seven
   dimensions, `tools/hookscore.py` for first lines,
   `tools/caption_linter.py` for length, bait, consent and
   disclosure. Components judged by reading are marked REVIEWED.
5. **Optimization.** Fix the weakest component concretely: the
   rewritten first line, not advice about the first line. Re-score.
6. **Validation.** FAIL overrides stop the draft: unfilled
   placeholder, prohibited claim, scam pattern, blast bait, a
   broadcast with no consent line, undisclosed sponsored content,
   a message over the toolkit ceiling.
7. **Final Output.** The receipt shape from
   `shared/templates/output-receipt.md`: DRAFT, SCORES with the
   weakest component named and fixed, NEXT with one action.

## The seven dimensions

Permission, Clarity, Service, Structure, Safety, Brand,
Conversion. Weights and components live in
`intelligence/scoring/dimensions.json` and are editable.
Permission and Safety are this platform's disciplines: consent
before reach, and a number that stays unbanned and un-stolen.
Scores estimate quality against written criteria. They do not
predict replies, orders or growth, and no skill may present them
as if they do.

## Standing rules

- Numbers are the team's own or flagged `{{your number}}`.
- Consent before reach: nobody receives marketing they did not
  ask for, and every broadcast carries its exit.
- The first line carries the news; it is read in the chat list
  preview before anywhere else.
- Sponsored and affiliate content carries the disclosure line
  inside the message, where a forward cannot strip it.
- Nothing is sent, broadcast or automated by these skills.
  Drafts, plans and scores only; the team sends under its own
  number.

## Files

```
shared/brand-memory/                     11 files every skill reads
shared/guidelines/platform-facts.md      surfaces, consent, safety
shared/guidelines/writing-rules.md       messages, templates, rules
shared/templates/output-receipt.md       the block to print
intelligence/scoring/dimensions.json     the scoring spec, editable
tools/content_scorer.py                  the seven-dimension score
```
