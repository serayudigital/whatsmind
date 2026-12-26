#!/usr/bin/env python3
"""Suggest human-voice rewrites for WhatsApp text.

Flags stock phrases from shared/knowledge/slop.json and offers a
plainer shape for each. It never invents facts, anecdotes or slang
to sound human, and it refuses to polish scam or spam drafts.
Suggestions are applied selectively by the operator; meaning and
facts must survive unchanged.

Usage:
    python3 tools/humanizer.py draft.txt
    python3 tools/humanizer.py draft.txt --json
"""
import argparse
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLOP = os.path.join(REPO, "shared", "knowledge", "slop.json")
REPLACEMENTS = {
    "dear valued customer": "use their name, or start with their context",
    "we are thrilled to announce": "say the change itself, first line",
    "exciting news": "name the news instead of rating it",
    "kindly be informed": "say it plainly",
    "please be advised": "say it plainly",
    "delve into": "look at",
    "unlock the power": "use",
    "game-changer": "say what actually changes",
    "game changer": "say what actually changes",
    "take it to the next level": "say the concrete next step",
    "at the end of the day": "cut it",
    "needless to say": "cut it, or say it plainly",
    "furthermore": "also, or a new sentence",
    "moreover": "also, or a new sentence",
    "it is important to note": "note:",
    "a wide range of": "name the actual range",
    "cutting-edge": "name the tool or method",
    "revolutionize": "change, with the change named",
    "seamless experience": "say what the customer actually does",
    "join our vibrant community": "say who is here and what happens weekly",
    "grab yours now": "state the real stock and let customers decide",
    "don't miss out": "state the date and let customers decide",
    "limited time only": "state the real deadline, if there is one",
    "act now": "state the one action and its real deadline",
    "guaranteed results": "remove; results are never guaranteed here",
    "secret formula": "remove; show the method or do not send",
    "one weird trick": "remove; show the method or do not send",
    "in today's fast-paced world": "cut it",
}
REFUSE = ("send me the code", "send the code", "double your money",
          "forward this to", "claim your prize", "seed phrase")


def load_phrases():
    try:
        with open(SLOP, encoding="utf-8") as f:
            return json.load(f)["phrases"]
    except (OSError, ValueError, KeyError):
        return []


def suggest(text):
    low = text.lower()
    if any(r in low for r in REFUSE):
        return {"refused": True,
                "reason": "scam or spam pattern; this tool does not "
                          "polish those drafts",
                "suggestions": []}
    out = []
    for p in load_phrases():
        if p in low:
            out.append({"phrase": p,
                        "suggestion": REPLACEMENTS.get(
                            p, "replace with the concrete detail "
                               "only this shop would include")})
    if "—" in text or "–" in text:
        out.append({"phrase": "em dash / en dash",
                    "suggestion": "use a plain hyphen -"})
    return {"refused": False, "suggestions": out}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file", help="draft file, or - for stdin")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    text = sys.stdin.read() if args.file == "-" else \
        open(args.file, encoding="utf-8").read()
    if not text.strip():
        print("No input.", file=sys.stderr)
        return 2
    r = suggest(text)
    if args.json:
        print(json.dumps(r, indent=2))
    elif r["refused"]:
        print("REFUSED: %s" % r["reason"])
    elif not r["suggestions"]:
        print("No stock phrases found. Read it aloud once anyway.")
    else:
        for s in r["suggestions"]:
            print("- %r -> %s" % (s["phrase"], s["suggestion"]))
        print("Apply selectively; facts must survive unchanged.")
    return 1 if r["refused"] else 0


if __name__ == "__main__":
    sys.exit(main())
