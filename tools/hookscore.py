#!/usr/bin/env python3
"""Rank first lines for WhatsApp messages, broadcasts and updates.

The first line is read in the chat list preview before anywhere
else. Lines are scored on promise clarity, concreteness, keyword
fit and length, and classified into the families in
shared/knowledge/hooks.json. Clickbait and shouting are penalised,
never rewarded. Scores estimate quality against written criteria;
they do not predict replies or orders.

Usage:
    python3 tools/hookscore.py openers.txt --keywords "baskets thursday"
    python3 tools/hookscore.py openers.txt --json
"""
import argparse
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOOKS = os.path.join(REPO, "shared", "knowledge", "hooks.json")
CLICKBAIT = ("you won't believe", "you wont believe", "this one trick",
             "mind blown", "shocking", "secret they", "wait for it",
             "huge announcement", "big things coming", "don't miss out",
             "grab yours now")
GREETING = ("dear valued customer", "hello everyone", "hi all",
            "hey guys", "good morning all", "dear customers",
            "welcome back")
CONCRETE = re.compile(r"\b(monday|tuesday|wednesday|thursday|friday|"
                      r"saturday|sunday|tomorrow|tonight|today|stock|"
                      r"catalog|order|pickup|delivery|hours|shelf|"
                      r"restock|closed|open)\b|\d")


def families():
    try:
        with open(HOOKS, encoding="utf-8") as f:
            return json.load(f)["families"]
    except (OSError, ValueError, KeyError):
        return []


def score_line(line, keywords, fams):
    low = line.lower()
    words = re.findall(r"[A-Za-z']+", line)
    score = 50.0
    reasons = []
    if 4 <= len(words) <= 14:
        score += 15
        reasons.append("preview length")
    elif len(words) > 20:
        score -= 15
        reasons.append("too long for a preview")
    hits = sum(1 for k in keywords if k and k in low)
    if hits:
        score += min(20, hits * 10)
        reasons.append("keyword in line")
    if CONCRETE.search(low):
        score += 15
        reasons.append("concrete detail")
    if "?" in line:
        score += 5
        reasons.append("question")
    fam = "plain"
    for f in fams:
        if any(m in low for m in f["markers"]):
            fam = f["name"]
            score += 5
            reasons.append("family: " + fam)
            break
    if any(c in low for c in CLICKBAIT):
        score -= 40
        reasons.append("clickbait")
    if any(g in low for g in GREETING):
        score -= 20
        reasons.append("greeting first, promise later")
    if re.search(r"\b[A-Z]{4,}\b", line):
        score -= 10
        reasons.append("shouting")
    if line.count("!") >= 2:
        score -= 10
        reasons.append("exclamation pile-up")
    return max(0, min(100, round(score))), fam, reasons


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file", help="openers file, one per line, or - for stdin")
    ap.add_argument("--keywords", default="")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    text = sys.stdin.read() if args.file == "-" else \
        open(args.file, encoding="utf-8").read()
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    if not lines:
        print("No input.", file=sys.stderr)
        return 2
    keywords = [k.strip().lower() for k in
                re.split(r"[,\s]+", args.keywords) if k.strip()]
    fams = families()
    ranked = []
    for line in lines:
        s, fam, reasons = score_line(line, keywords, fams)
        ranked.append({"line": line, "score": s, "family": fam,
                       "reasons": reasons})
    ranked.sort(key=lambda r: -r["score"])
    if args.json:
        print(json.dumps({"ranked": ranked,
                          "note": "Scores estimate quality against "
                                  "written criteria, not replies."},
                         indent=2))
    else:
        for r in ranked:
            print("%3d  [%s] %s" % (r["score"], r["family"], r["line"]))
            print("     %s" % ", ".join(r["reasons"]))
        print("Weakest first line to fix: %s" % ranked[-1]["line"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
