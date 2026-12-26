<p align="center">
  <img src="assets/whatsmind.png" alt="WhatsMind - WhatsApp intelligence &amp; agent skills" width="100%">
</p>

# WhatsMind

**WhatsApp intelligence & agent skills.**

A WhatsApp toolkit that scores what it produces. Not a generator
that hands you a broadcast - a set of skills that hand you a
draft, the scores that say where it is weak, and the one thing
to fix next. Built for the number that lives in the private chat
list, between family and work, where consent is the whole game:
broadcasts only to people who asked, a catalog that tells the
truth, service hours that are kept, and blocks read as the cost
they are.

Built by [Serayu Digital](https://serayudigital.com/).

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/serayudigital)

---

## What makes it different

3 things, and they are the reason this exists rather than another
prompt collection.

### Brand Memory

11 files in `shared/brand-memory/` hold whose number this is, who
chats here, what the hours promise, who consented to what, what
stays free, what may never be claimed, and what your best and
worst sends looked like.

Every skill reads them. The result is that no skill ever asks
"whose shop is this?" twice, and a service reply, a broadcast and
a channel update sound like the same people. Prices and consent
live in one place, so an offer is never stated from memory.

### The Intelligence Layer

Work is scored on **7 independent dimensions** - Permission,
Clarity, Service, Structure, Safety, Brand, Conversion - each
broken into weighted components. Permission and Safety are this
platform's disciplines: consent before reach, and a number that
stays unbanned and un-stolen. A broadcast with no consent basis,
a scam pattern, or undisclosed sponsored content fails validation
outright; it is not averaged away.

Every score comes with the weakest component named, a concrete
fix for it, and a revised version of that one component. Not a
total number and a shrug.

The criteria live in `intelligence/scoring/dimensions.json` and
you can edit them. The score is only as good as the criteria
behind it.

Around that sit 5 more specs, one per layer -
`intelligence/hooks/`, `intelligence/retention/`,
`intelligence/seo/`, `intelligence/trends/` and
`intelligence/performance/`. Each one holds the reasoning for a
decision a skill has to make: what a first line must carry in the
chat list preview, why customers keep a number unmuted, how a
profile earns the save, which signals a team can observe by hand,
and how to read send numbers without inventing benchmarks.

### It reads your own numbers back

3 tools take the tables you fill in by hand and give them back as
a decision. `analytics.py` reads your history - surface, type,
sent, read, replies, blocks, orders - and answers which sends
earn replies, which earn blocks, and whether higher draft scores
actually paid off **for you**. `swipe.py` ranks collected sends
by response per 1,000 sent, with blocks shown as the cost beside
every winner and small samples named as small.
`trend_analyzer.py` ranks the topics customers keep asking about
against interest, growth, competition and pillar fit.

None has a benchmark in it, because there is no published
benchmark for a healthy number in your niche. They compare your
rows to each other and tell you when the sample is too small to
conclude anything.

### The Quality Control Pipeline

7 stages, every time: Input & Context, Research, Generation,
Scoring, Optimization, Validation, Final Output.

The stages with a tool behind them use the tool. The scoring
stage is not optional and the validation stage can fail a draft -
including a broadcast with no consent line, a scam pattern, or
undisclosed sponsored content.

---

## Install

```bash
/plugin marketplace add serayudigital/whatsmind
/plugin install whatsmind@serayu-mind
```

Or clone and point Claude Code at it:

```bash
git clone https://github.com/serayudigital/whatsmind
```

Then set up your brand memory - ten minutes, and it is the
difference between drafts you send and drafts you rewrite:

```
shared/brand-memory/identity.md
shared/brand-memory/voice.md
shared/brand-memory/audience.md
shared/brand-memory/positioning.md
shared/brand-memory/products.md
shared/brand-memory/competitors.md
shared/brand-memory/content-pillars.md
shared/brand-memory/visual-guidelines.md
shared/brand-memory/prohibited-claims.md
shared/brand-memory/examples/best-content.md
shared/brand-memory/examples/rejected-content.md
```

Every field is a `{{placeholder}}` until you fill it. An unfilled
file is treated as unset rather than guessed at.

---

## The skills

24 skills: one orchestrator, 23 specialists.

### The orchestrator

| Skill | What it does |
| --- | --- |
| `wa-core` | Routes any request to the right specialist, holds the shared context, runs the QC pipeline |

### Content

| Skill | What it does |
| --- | --- |
| `wa-message` | Write one-to-one WhatsApp messages that respect the private chat: personal, specific, one ask, and easy to answer. Use for replies, follow-ups, order updates and any message sent to a named person. |
| `wa-broadcast` | Plan broadcast list messages that only reach people who asked: opt-in audience, saved-number reality, frequency discipline and an exit in every send. Use before any message goes to more than a handful of contacts. |
| `wa-channel` | Run a WhatsApp Channel as a one-way noticeboard people choose to follow: promise, rhythm, update shape and honest growth. Use when announcements belong in public, not in private chats. |
| `wa-status` | Plan WhatsApp Status as a 24-hour shop window: a short sequence with one job, seen by contacts who saved your number. Use for daily proof of life, restocks and reminders that should not interrupt anyone. |
| `wa-template` | Design message templates and quick replies that sound like the shop on its best day: variables with fallbacks, approval-ready wording and human escape hatches. Use for greetings, away messages, order updates and repeated answers. |
| `wa-catalog` | Build a WhatsApp catalog customers can actually shop: honest photos, complete prices, collections that match how people ask. Use when the catalog exists but orders still start with 'price please'. |

### Strategy and research

| Skill | What it does |
| --- | --- |
| `wa-plan` | Build a WhatsApp plan sized to real operator hours: surfaces in the right order, rhythm, service promise and offers. Use quarterly, or when activity feels busy but customers still wait. |
| `wa-research` | Learn what customers need from material you collect yourself: repeated chat questions, catalog taps, Status replies and exit reasons. Use before building templates, collections or offers. |
| `wa-growth` | Grow the WhatsApp audience honestly: click-to-WhatsApp invitations, opt-in moments and being findable where customers already are. Use when service is answered inside its promise and the house is ready for guests. |
| `wa-community` | Design WhatsApp Communities and groups with a job: announcement home, subgroup structure, welcome path and admin load. Use when one group chat has become noise, or a community is planned. |
| `wa-segment` | Organise chats with labels and segments that match consent and behaviour: who asked for what, who bought, who needs care. Use when every broadcast goes to everyone because the inbox has no memory. |

### Engagement

| Skill | What it does |
| --- | --- |
| `wa-service` | Design customer service on WhatsApp: stated hours, first-reply promise, triage, handoffs and closing the loop. Use when chats wait too long or every answer depends on one person. |
| `wa-ritual` | Design recurring WhatsApp rituals customers build habits around: weekly stock day, question hour, member showcase. Use when contact only happens when you want to sell something. |
| `wa-moderation` | Moderate WhatsApp groups like a host: rules that are enforced, spam and scam defence, warnings, removal and appeals. Use to set policy before the first incident, not during it. |
| `wa-feedback` | Ask for feedback, reviews and testimonials on WhatsApp without begging or bribing: right moment, easy shape, permission to quote. Use after a good outcome, not after every transaction. |

### Brand and optimization

| Skill | What it does |
| --- | --- |
| `wa-human` | The AI-fingerprint pass for WhatsApp text: messages, templates and announcements written like a person customers recognise. Use on any draft that sounds like a form letter in a chat app. |
| `wa-profile` | Audit the WhatsApp Business profile as a storefront: name, photo, description, hours, catalog link and the first chat a stranger gets. Use before a growth push or when chats start with basic questions. |
| `wa-offer` | Plan offers, promotions and sponsored messages on WhatsApp honestly: who consented, what it costs, what stays free, disclosure inside the message. Use before any discount goes to a list or channel. |
| `wa-safety` | Protect the number, the team and customers: account security, impersonation, scam patterns, number privacy and incident response. Use before a growth push and after any incident. |
| `wa-compliance` | Stay inside WhatsApp policy and the law of consent: opt-in records, message categories, frequency, blocks as signal, and ban-risk habits to stop. Use before scaling sends or after a warning. |
| `wa-audit` | Audit the whole WhatsApp presence from your own numbers and eyes: profile, catalog, rhythms, consent, service load and dead weight. Use quarterly or when growth stalls. |
| `wa-analytics` | Read your own WhatsApp counts back as decisions: sent, read, replies, blocks and orders per surface and type. Use monthly or after a campaign, with numbers you counted yourself. |
| `wa-experiment` | Design one-variable WhatsApp experiments judged on your own baseline: send time, first line, segment, offer shape. Use when the team argues from taste. |

---

## The tools

All local, all Python, no network, no API key. They run on your
machine and the data never leaves it. 9 Python tools:

```bash
# the seven-dimension score
python3 tools/content_scorer.py draft.txt --type broadcast --keywords "baskets,thursday"

# first lines, ranked for the chat list preview
python3 tools/hookscore.py openers.txt --keywords "baskets thursday"

# the draft checks: length, bait, consent, disclosure, preview
python3 tools/caption_linter.py draft.txt --keywords "baskets thursday"
python3 tools/caption_linter.py caption.txt --caption
python3 tools/caption_linter.py broadcast.txt --broadcast

# the AI-fingerprint pass
python3 tools/humanizer.py draft.txt
python3 tools/detector.py draft.txt

# welcome flow, Status sequence and service flow checks
python3 tools/beats.py sequence.txt

# collected sends, ranked per 1,000 sent with blocks as cost
python3 tools/swipe.py captured.tsv

# your own history, read back
python3 tools/analytics.py history.tsv

# the topics customers ask about, ranked
python3 tools/trend_analyzer.py trends.tsv --pillars "stock,repairs"
```

`content_scorer.py` exits non-zero when a draft trips a FAIL
override - an unfilled placeholder, a prohibited claim, a scam
pattern, blast bait, a clickbait first line, a broadcast with no
consent basis, or sponsored content without disclosure. That
makes it usable as a gate, not just a report.

---

## Tests

```bash
python tests/test_tools.py
```

Tests over the 9 tools and the pack itself: every tool runs,
every skill's frontmatter parses, every `tools/` path a skill
names exists, every `intelligence/` layer has a spec, and the
FAIL overrides actually fail. No dependencies beyond the
standard library.

---

## What this will not do

Being straight about the edges matters more than the feature list.

- **It does not predict performance.** Every score estimates
  quality against written criteria. The tools are checklists with
  weights: they are good at killing unconsented broadcasts and
  vague templates, and they cannot tell you which of two good
  rituals wins. Nothing that reads text can, because that is
  decided by customers and the shops they trust.
- **It does not fabricate.** No invented customer counts,
  replies, prices or credentials under your name. Not even as a
  placeholder that looks plausible. If a number is needed and
  you did not supply it, the draft ships with `{{your number}}`
  in it and a flag.
- **It does not scrape WhatsApp.** No scraping, no harvested
  numbers, no access to private chats. The research skills work
  from questions, counts and notes you collect yourself, with
  customer consent where needed.
- **It does not send or automate.** It produces drafts, plans
  and scores. You send under your own number, through the
  official app or provider.
- **It does not blast.** No bought lists, no forward chains, no
  marketing to people who never asked. Growth here means the
  right customers saving the number and staying.
- **It does not promise a result.** It measures, and it tells you
  what it measured.

---

## Repository layout

```
serayudigital/whatsmind/
├── .claude-plugin/
│   ├── plugin.json
│   └── marketplace.json
├── assets/                      images used by this README
├── skills/                      23 specialists + wa-core as the orchestrator
│   ├── wa-core/                 the orchestrator
│   ├── wa-message/  wa-broadcast/ wa-channel/  wa-status/
│   ├── wa-template/ wa-catalog/   wa-service/  wa-segment/
│   ├── wa-audit/    wa-analytics/ wa-safety/   wa-profile/
│   └── ...                      one folder per skill, each with SKILL.md
├── shared/
│   ├── brand-memory/            11 files every skill reads
│   ├── guidelines/              platform facts and writing rules
│   ├── knowledge/               first lines, profile rubric, slop lexicon
│   ├── templates/               brief, first-line bank, output receipt
│   └── state/                   runtime output, not versioned
├── intelligence/
│   ├── scoring/                 the seven dimensions, editable
│   ├── hooks/  retention/  seo/
│   └── trends/  performance/    one spec per layer
├── tools/                       9 local Python tools
└── tests/                       standard library only
```

---

## License

MIT. See [LICENSE](LICENSE).

---

Developed by Serayu Digital

Smarter Agents. Better Social Media.
