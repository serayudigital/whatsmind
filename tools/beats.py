#!/usr/bin/env python3
"""Check a WhatsApp sequence: welcome flow, Status sequence,
service flow or ritual run-of-show.

Input: one step per line, optionally prefixed with a time or day
("09:00 open", "Thu stock update"). Checks: a named opening, a
first action early, questions given a place, a close with a
summary or next step, and no step so vague nobody owns it.

Usage:
    python3 tools/beats.py sequence.txt
    python3 tools/beats.py sequence.txt --json
"""
import argparse
import json
import re
import sys

OPEN = ("open", "welcome", "start", "promise", "introduce",
        "greeting", "hook")
ACTION = ("reply", "tap", "choose", "pick", "order", "book",
          "ask", "share", "join", "save")
QUESTION = ("question", "q&a", "ask", "poll", "vote")
CLOSE = ("close", "summary", "recap", "thank", "next", "hours",
         "results")
VAGUE = ("stuff", "things", "etc", "misc", "general chat", "content")


def check(lines):
    low_lines = [l.lower() for l in lines]
    joined = "\n".join(low_lines)
    issues, strengths = [], []
    if any(any(o in l for o in OPEN) for l in low_lines[:2]):
        strengths.append("opens with a named welcome or promise")
    else:
        issues.append("no opening step in the first two lines")
    early = "\n".join(low_lines[:3])
    if any(a in early for a in ACTION):
        strengths.append("first action arrives early")
    else:
        issues.append("no first action in the first three steps; "
                      "newcomers need one early")
    if any(q in joined for q in QUESTION):
        strengths.append("questions have a named place")
    else:
        issues.append("no question or poll step; participation "
                      "has nowhere to go")
    if any(any(c in l for c in CLOSE) for l in low_lines[-2:]):
        strengths.append("closes with summary, hours or next step")
    else:
        issues.append("no close in the last two steps; add a summary, "
                      "hours or next step")
    for l, low in zip(lines, low_lines):
        if any(v in low for v in VAGUE):
            issues.append("vague step nobody owns: %s" % l)
    if len(lines) < 3:
        issues.append("sequence has fewer than three steps")
    score = max(0, 100 - len(issues) * 18)
    return {"score": score, "steps": len(lines),
            "strengths": strengths, "issues": issues}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file", help="sequence file, or - for stdin")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    text = sys.stdin.read() if args.file == "-" else \
        open(args.file, encoding="utf-8").read()
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    if not lines:
        print("No input.", file=sys.stderr)
        return 2
    r = check(lines)
    if args.json:
        print(json.dumps(r, indent=2))
    else:
        print("Sequence score: %d (%d steps)" % (r["score"], r["steps"]))
        for s in r["strengths"]:
            print("OK: %s" % s)
        for i in r["issues"]:
            print("FIX: %s" % i)
    return 0


if __name__ == "__main__":
    sys.exit(main())
