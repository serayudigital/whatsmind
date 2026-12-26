#!/usr/bin/env python3
"""Detect AI fingerprints in WhatsApp text.

Reads the stock-phrase lexicon in shared/knowledge/slop.json and
checks structural tells: symmetrical lists, uniform sentence
length, hollow enthusiasm. The output is a list of passages to
rewrite in the shop's own voice, not a verdict on authorship.

Usage:
    python3 tools/detector.py draft.txt
    python3 tools/detector.py draft.txt --json
"""
import argparse
import json
import os
import re
import statistics
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLOP = os.path.join(REPO, "shared", "knowledge", "slop.json")


def load_phrases():
    try:
        with open(SLOP, encoding="utf-8") as f:
            return json.load(f)["phrases"]
    except (OSError, ValueError, KeyError):
        return []


def detect(text):
    low = text.lower()
    hits = [p for p in load_phrases() if p in low]
    sentences = [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]
    lengths = [len(re.findall(r"[A-Za-z']+", s)) for s in sentences]
    tells = []
    if len(lengths) >= 5 and statistics.pstdev(lengths) < 2.5:
        tells.append("uniform sentence length; vary it the way the "
                     "shop actually writes")
    bullets = [l for l in text.splitlines()
               if l.strip().startswith(("- ", "* "))]
    if len(bullets) >= 4:
        blens = [len(l.split()) for l in bullets]
        if max(blens) - min(blens) <= 2:
            tells.append("symmetrical list; break the pattern or "
                         "cut items that exist for balance")
    if text.count("!") >= 3:
        tells.append("hollow enthusiasm: %d exclamation marks"
                     % text.count("!"))
    if "—" in text or "–" in text:
        tells.append("em dash or en dash; house style is a plain hyphen")
    score = max(0, 100 - len(hits) * 15 - len(tells) * 10)
    return {"score": score, "stock_phrases": hits, "tells": tells,
            "sentences": len(sentences)}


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
    r = detect(text)
    if args.json:
        print(json.dumps(r, indent=2))
    else:
        print("Human-voice score: %d" % r["score"])
        for p in r["stock_phrases"]:
            print("STOCK: %s" % p)
        for t in r["tells"]:
            print("TELL: %s" % t)
        if not r["stock_phrases"] and not r["tells"]:
            print("No stock phrases or structural tells found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
