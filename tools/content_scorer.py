#!/usr/bin/env python3
"""The seven-dimension score for a WhatsApp draft.

Dimensions and weights live in intelligence/scoring/dimensions.json
and are editable. Brand checks read the machine-readable lines in
shared/brand-memory/voice.md and prohibited-claims.md.

Draft convention: the first line is the line read in the chat list
preview. Optional lines "Surface: broadcast", "Audience: stock-news
opt-ins", "Consent: opted in at checkout, reply STOP to end",
"Hours: Mon-Sat 09:00-17:00", "Link: url" and "Disclosure: ..."
are read as those parts; the rest is the body. Template drafts use
{name} style variables.

Scores estimate quality against written criteria. They do not
predict replies, orders, or growth.

Usage:
    python3 tools/content_scorer.py draft.txt --type broadcast --keywords "baskets,thursday"
    python3 tools/content_scorer.py draft.txt --json

Exit code: 1 when a FAIL override trips, 0 otherwise, 2 on no input.
That makes it usable as a gate, not just a report.
"""
import argparse
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_DIMS = os.path.join(REPO, "intelligence", "scoring", "dimensions.json")
DEFAULT_BRAND = os.path.join(REPO, "shared", "brand-memory")
TYPES = ["message", "broadcast", "channel", "status", "template",
         "catalog", "profile", "offer", "generic"]
MESSAGE_TYPES = ("message", "broadcast", "channel", "template",
                 "catalog", "generic")
# A quality ceiling for chat readability, not a WhatsApp limit.
MESSAGE_CEILING = 4096

FIXES = {
    "opt_in": "Name who asked for this kind of message and where the record lives; unconsented reach does not ship.",
    "audience_fit": "Match the segment to the promise made at opt-in; label subset news as subset news.",
    "frequency": "State the send window inside stated hours and the frequency ceiling this send keeps.",
    "exit_path": "Put the exit inside the message: one reply that stops these, in plain words.",
    "first_line": "Put the news or the customer's context in the first line; it is read in the chat list preview.",
    "one_ask": "Cut to one ask, answerable in one short reply.",
    "scannable": "Short lines for phone reading; break any paragraph that became a wall.",
    "context_link": "Give every link a sentence saying what is behind it.",
    "hours_stated": "State staffed hours and the first-reply promise where customers look.",
    "reply_path": "Make replying effortless and keep a human door visible.",
    "expectation": "Say what happens next and when, before the customer has to ask.",
    "handoff": "Let context travel between humans so nobody repeats their order number.",
    "surface_jobs": "Give chat, catalog, Status, Channel, group and broadcast one job each.",
    "findability": "Put prices, hours and answers where they can be found again without asking.",
    "labels": "Make labels match consent and behaviour, and change what gets sent.",
    "dead_weight": "Remove stale catalog items, silent groups and unused labels.",
    "policy_fit": "Match the send type to its consent category and hold the frequency ceiling.",
    "scam_defence": "Warn customers about code requests and impersonators, by name, where they can see it.",
    "number_privacy": "Harden the account, audit linked devices, set privacy deliberately.",
    "incident_readiness": "Write the incident script with named roles before it is needed.",
    "voice": "Sound like the people in voice.md, not a form letter in a chat app.",
    "consistency": "Make profile, catalog, greeting and messages tell one story.",
    "recognizability": "Add the detail only this shop would include.",
    "restraint": "Value first; help even when nothing is being sold.",
    "offer_clarity": "Say what is offered, for whom, at what honest price or effort.",
    "free_line": "Keep service, catalog and rhythm whole; offers must be additional.",
    "path": "One clear next step, no detours or dark patterns.",
    "support": "Name support, refund and cancellation paths, staffed by a reachable person.",
}

CLICKBAIT = ("you won't believe", "you wont believe", "this one trick",
             "mind blown", "shocking", "secret they",
             "what happened next", "wait for it", "huge announcement",
             "big things coming", "don't miss out", "dont miss out",
             "grab yours now")
SCAM = ("send me the code", "send the code", "verification code",
        "otp code", "send your password", "verify your account here",
        "you have won", "claim your prize", "double your money",
        "double your crypto", "gift card payment", "seed phrase")
BAIT = ("forward this to", "forward to all", "send to 10",
        "share to 5 groups", "share with 10", "tag 5 friends",
        "invite 10 friends", "comment to enter")
ACTION_WORDS = ("reply", "tap", "choose", "pick", "order", "book",
                "check", "open", "send", "write", "start", "join",
                "save this number", "type")
DATE_WORDS = ("monday", "tuesday", "wednesday", "thursday", "friday",
              "saturday", "sunday", "tomorrow", "tonight", "today",
              "wib", "utc", "gmt", "est", "pst", "cet")
CONCRETE = (r"\b(catalog|status|channel|broadcast|label|labels|"
            r"stock|order|hours|pickup|delivery|price|thursday|"
            r"friday|monday|group|community|template)\b")
DISCLOSURE = ("disclosure", "affiliate", "sponsored", "ad:", "#ad",
              "gifted", "partner post", "paid partnership")
SPONSORED_HINT = ("sponsored", "affiliate link", "use my code",
                  "partner offer", "promo code")
CONSENT_WORDS = ("opted in", "opt-in", "you asked", "you signed up",
                 "reply stop", "unsubscribe", "stop to end",
                 "consent")
EXIT_WORDS = ("reply stop", "unsubscribe", "stop to end",
              "opt out", "opt-out")


def read_input(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as f:
        return f.read()


def parse_brand(brand_dir):
    out = {"never": [], "prohibited": []}

    def grab(fname, label, key):
        path = os.path.join(brand_dir, fname)
        if not os.path.exists(path):
            return
        for line in open(path, encoding="utf-8"):
            if label in line:
                m = re.search(r"`([^`]*)`", line)
                if m and "{{" not in m.group(1):
                    out[key] = [x.strip().lower() for x in
                                m.group(1).split(",") if x.strip()]

    grab("voice.md", "Words I would never say out loud", "never")
    grab("prohibited-claims.md", "Prohibited phrases", "prohibited")
    return out


def parse_draft(text):
    lines = [l.rstrip() for l in text.strip().splitlines()]
    title = lines[0].strip() if lines else ""
    meta = {"surface": "", "audience": "", "consent": "",
            "hours": "", "link": "", "disclosure": ""}
    body_lines = []
    for line in lines[1:]:
        low = line.lower()
        matched = False
        for key in meta:
            if low.startswith(key + ":"):
                meta[key] = line.split(":", 1)[1].strip()
                matched = True
                break
        if not matched:
            body_lines.append(line)
    return title, "\n".join(body_lines).strip(), meta


def signals(text, title, body, meta, keywords):
    low = text.lower()
    title_low = title.lower()
    body_low = body.lower()
    words = re.findall(r"[A-Za-z']+", text)
    title_words = re.findall(r"[A-Za-z']+", title)
    sentences = [s for s in re.split(r"[.!?]+", body) if s.strip()]
    return {
        "low": low, "words": len(words),
        "chars": len(text.strip()),
        "title_chars": len(title),
        "title_words": len(title_words),
        "avg_sent": (len(re.findall(r"[A-Za-z']+", body)) /
                     len(sentences)) if sentences else 99,
        "has_number": bool(re.search(r"\d", text)),
        "keyword_title": sum(1 for k in keywords if k and k in title_low),
        "keyword_body": sum(1 for k in keywords if k and k in body_low),
        "clickbait": any(c in low for c in CLICKBAIT),
        "scam": any(s in low and not ("never ask" in low
                                      and s in ("verification code",
                                                "otp code",
                                                "send the code",
                                                "send me the code"))
                    for s in SCAM),
        "bait": any(b in low for b in BAIT),
        "action": sum(1 for a in ACTION_WORDS if a in low),
        "date": any(d in low for d in DATE_WORDS) or
                bool(re.search(r"\d{1,2}:\d{2}", text)),
        "surface_named": bool(meta["surface"]),
        "audience_named": bool(meta["audience"]),
        "consent_named": bool(meta["consent"]) or
                         any(c in low for c in CONSENT_WORDS),
        "exit_named": any(e in low for e in EXIT_WORDS),
        "hours_named": bool(meta["hours"]) or "open" in low and
                       bool(re.search(r"\d{1,2}:\d{2}", text)),
        "question": "?" in text,
        "concrete": len(re.findall(CONCRETE, low)),
        "url": bool(meta["link"]) or
               bool(re.search(r"https?://|www\.|wa\.me/", low)),
        "disclosed": bool(meta["disclosure"]) or
                     any(d in low for d in DISCLOSURE),
        "sponsored_hint": any(h in low for h in SPONSORED_HINT),
        "shouting": bool(re.search(r"\b[A-Z]{4,}\b", title)),
        "firsthand": bool(re.search(r"\b(i|my|we|our)\b", low)),
        "thanks_named": "thank" in low,
        "free_words": "free" in low,
        "price": bool(re.search(r"(\$|£|€|rp\.?)\s?\d", low)),
        "variables": len(re.findall(r"\{[a-z_]+\}", low)),
        "hashtags": len(re.findall(r"#\w+", text)),
        "wall": any(len(p) > 700 for p in text.split("\n\n")),
    }


def component_score(name, sig, dtype):
    s = sig
    if name == "opt_in":
        v = 95 if s["consent_named"] else \
            35 if dtype in ("broadcast", "offer") else 60
    elif name == "audience_fit":
        v = 45 + (35 if s["audience_named"] else 0) + \
            min(20, s["concrete"] * 4)
    elif name == "frequency":
        v = 45 + (30 if s["date"] else 0) + \
            (25 if s["hours_named"] else 0)
    elif name == "exit_path":
        v = 95 if s["exit_named"] else \
            30 if dtype in ("broadcast", "offer") else 60
    elif name == "first_line":
        v = 90 if s["title_words"] <= 14 else \
            70 if s["title_words"] <= 20 else 45
        if s["keyword_title"]:
            v = min(100, v + 10)
        if s["clickbait"] or s["shouting"]:
            v = min(v, 30)
    elif name == "one_ask":
        v = 90 if s["words"] <= 120 else 70 if s["words"] <= 240 else 50
        if s["action"] == 0:
            v = min(v, 55)
    elif name == "scannable":
        v = 85 if not s["wall"] else 40
        if s["avg_sent"] > 22:
            v = min(v, 55)
    elif name == "context_link":
        v = 80 if s["url"] and s["words"] >= 12 else \
            45 if s["url"] else 70
    elif name == "hours_stated":
        v = 95 if s["hours_named"] else 50
    elif name == "reply_path":
        v = 40 + (30 if s["question"] else 0) + \
            min(30, s["action"] * 10)
    elif name == "expectation":
        v = 45 + (30 if s["date"] else 0) + \
            (25 if "next" in s["low"] or "reply" in s["low"] else 0)
    elif name == "handoff":
        v = 60 + (25 if "agent" in s["low"] or "team" in s["low"]
                  or "human" in s["low"] else 0) + \
            (15 if s["thanks_named"] else 0)
    elif name == "surface_jobs":
        v = 45 + (35 if s["surface_named"] else 0) + \
            min(20, s["concrete"] * 4)
    elif name == "findability":
        v = 40 + min(40, s["concrete"] * 7) + (20 if s["url"] else 0)
    elif name == "labels":
        v = 55 + (30 if "label" in s["low"] or
                  s["audience_named"] else 0)
    elif name == "dead_weight":
        v = 80 if s["words"] <= 200 else 55
    elif name == "policy_fit":
        v = 90 if s["consent_named"] and s["exit_named"] else \
            65 if s["consent_named"] else \
            30 if dtype in ("broadcast", "offer") else 60
        if s["bait"]:
            v = 10
    elif name == "scam_defence":
        v = 65
        if "never ask" in s["low"]:
            v = 90
        elif "scam" in s["low"] or "impersonat" in s["low"]:
            v = 80
        if s["scam"]:
            v = 5
    elif name == "number_privacy":
        v = 65 + (25 if "two-step" in s["low"] or
                  "verification" in s["low"] and
                  "never ask" in s["low"] else 0)
    elif name == "incident_readiness":
        v = 60 + (25 if "report" in s["low"] else 0) + \
            (15 if s["surface_named"] else 0)
    elif name == "voice":
        v = 60 + (20 if s["firsthand"] else 0) + \
            (20 if s["avg_sent"] <= 18 else 0)
        if s["clickbait"]:
            v = min(v, 35)
    elif name == "consistency":
        v = 55 + (25 if s["surface_named"] else 0) + \
            min(20, s["keyword_body"] * 10)
    elif name == "recognizability":
        v = 45 + min(35, s["concrete"] * 6) + \
            (20 if s["keyword_title"] else 0)
    elif name == "restraint":
        v = 85 if s["hashtags"] <= 2 else 55
        if s["bait"]:
            v = 25
    elif name == "offer_clarity":
        v = (40 if dtype == "offer" else 60) + \
            (30 if s["price"] else 0) + (30 if s["action"] else 0)
    elif name == "free_line":
        v = 90 if "stays free" in s["low"] or \
            "stay free" in s["low"] else \
            65 if s["free_words"] else \
            45 if dtype == "offer" else 65
    elif name == "path":
        v = 45 + (30 if s["url"] else 0) + min(25, s["action"] * 8)
    elif name == "support":
        v = (45 if dtype == "offer" else 60) + \
            (30 if "support" in s["low"] or "refund" in s["low"]
             else 0) + (25 if "cancel" in s["low"] else 0)
    else:
        v = 60
    return max(0, min(100, round(v)))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file", help="draft file, or - for stdin")
    ap.add_argument("--type", default="generic", choices=TYPES)
    ap.add_argument("--keywords", default="",
                    help="comma or space separated keywords")
    ap.add_argument("--dims", default=DEFAULT_DIMS)
    ap.add_argument("--brand-dir", default=DEFAULT_BRAND)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)

    text = read_input(args.file)
    if not text.strip():
        print("No input.", file=sys.stderr)
        return 2
    with open(args.dims, encoding="utf-8") as f:
        spec = json.load(f)
    brand = parse_brand(args.brand_dir)
    keywords = [k.strip().lower() for k in
                re.split(r"[,\s]+", args.keywords) if k.strip()]
    title, body, meta = parse_draft(text)
    sig = signals(text, title, body, meta, keywords)
    low = sig["low"]

    fails = []
    if "{{" in text:
        fails.append("unfilled placeholder in draft")
    for phrase in brand["prohibited"]:
        if phrase and phrase in low:
            fails.append("prohibited phrase: %s" % phrase)
    for word in brand["never"]:
        if word and word in low:
            fails.append("word the shop never says: %s" % word)
    if sig["scam"]:
        fails.append("scam pattern in draft")
    if sig["bait"]:
        fails.append("blast or forward bait in draft")
    if sig["clickbait"]:
        fails.append("clickbait first line")
    if args.type in MESSAGE_TYPES and sig["chars"] > MESSAGE_CEILING:
        fails.append("message over the %d-character toolkit ceiling (%d)"
                     % (MESSAGE_CEILING, sig["chars"]))
    if args.type in ("broadcast", "offer") and not sig["consent_named"]:
        fails.append("broadcast or offer with no consent basis named")
    if (sig["sponsored_hint"] or args.type == "offer") and \
            not sig["disclosed"]:
        fails.append("sponsored or offer content without disclosure")

    dimensions = {}
    overall = 0.0
    weakest = None
    for dname, d in spec["scores"].items():
        comps = {}
        dscore = 0.0
        for cname, c in d["components"].items():
            v = component_score(cname, sig, args.type)
            comps[cname] = {"label": c["label"], "score": v,
                            "weight": c["weight"]}
            dscore += v * c["weight"]
            if weakest is None or v < weakest[2]:
                weakest = (dname, cname, v)
        dimensions[dname] = {"label": d["label"],
                             "score": round(dscore, 1),
                             "weight": d["weight"],
                             "components": comps}
        overall += dscore * d["weight"]
    overall = round(overall, 1)
    verdict = "WEAK"
    for name, v in sorted(spec["verdicts"].items(),
                          key=lambda kv: -kv[1]["min"]):
        if overall >= v["min"]:
            verdict = name
            break
    if fails:
        verdict = "FAIL"

    result = {
        "type": args.type, "overall": overall, "verdict": verdict,
        "dimensions": dimensions,
        "weakest": {"dimension": weakest[0], "component": weakest[1],
                    "score": weakest[2],
                    "fix": FIXES.get(weakest[1],
                                     "Fix the weakest component concretely.")},
        "fails": fails,
        "note": "Scores estimate quality against written criteria. "
                "They do not predict replies, orders or growth.",
    }
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("WhatsMind score (%s): %.1f %s"
              % (args.type, overall, verdict))
        for dname, d in dimensions.items():
            print("  %-28s %5.1f" % (d["label"], d["score"]))
        print("Weakest: %s (%s) %d" % (weakest[1], weakest[0], weakest[2]))
        print("Fix: %s" % result["weakest"]["fix"])
        for f in fails:
            print("FAIL: %s" % f)
        print(result["note"])
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
