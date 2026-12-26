#!/usr/bin/env python3
"""Lint a WhatsApp draft before it ships.

Checks the things customers actually trip on: caption length, a
first line that fits the chat list preview, hashtag walls (they do
nothing on WhatsApp), blast bait, scam patterns, undisclosed
sponsored content, a broadcast with no consent or exit line, and
walls of text. Errors fail the draft; warnings ask for a second
look.

Usage:
    python3 tools/caption_linter.py draft.txt --keywords "baskets thursday"
    python3 tools/caption_linter.py caption.txt --caption
    python3 tools/caption_linter.py broadcast.txt --broadcast
    python3 tools/caption_linter.py draft.txt --json

Exit code: 1 when an error is found, 0 otherwise, 2 on no input.
"""
import argparse
import json
import re
import sys

# A quality ceiling for chat readability, not a WhatsApp limit.
MESSAGE_CEILING = 4096
CAPTION_LIMIT = 1024
SCAM = ("send me the code", "send the code", "verification code",
        "otp code", "send your password", "verify your account here",
        "you have won", "claim your prize", "double your money",
        "double your crypto", "seed phrase")
BAIT = ("forward this to", "forward to all", "send to 10",
        "share to 5 groups", "share with 10", "tag 5 friends",
        "invite 10 friends", "comment to enter")
DISCLOSURE = ("disclosure", "affiliate", "sponsored", "ad:", "#ad",
              "gifted", "partner post", "paid partnership")
SPONSORED_HINT = ("sponsored", "affiliate link", "use my code",
                  "partner offer", "promo code")
CONSENT_WORDS = ("opted in", "opt-in", "you asked", "you signed up",
                 "reply stop", "unsubscribe", "stop to end", "consent")
EXIT_WORDS = ("reply stop", "unsubscribe", "stop to end",
              "opt out", "opt-out")


def lint(text, keywords, caption=False, broadcast=False):
    errors, warnings = [], []
    stripped = text.strip()
    low = stripped.lower()
    lines = [l for l in stripped.splitlines() if l.strip()]
    first = lines[0] if lines else ""
    limit = CAPTION_LIMIT if caption else MESSAGE_CEILING
    kind = "caption" if caption else "message"
    if len(stripped) > limit:
        errors.append("%s over %d characters (%d)"
                      % (kind, limit, len(stripped)))
    if "{{" in stripped:
        errors.append("unfilled placeholder in draft")
    for s in SCAM:
        if s in low and not ("never ask" in low and s in
                             ("verification code", "otp code",
                              "send the code", "send me the code")):
            errors.append("scam pattern: %s" % s)
    for b in BAIT:
        if b in low:
            errors.append("blast or forward bait: %s" % b)
    if any(h in low for h in SPONSORED_HINT) and \
            not any(d in low for d in DISCLOSURE):
        errors.append("sponsored or affiliate content without disclosure")
    if broadcast:
        if not any(c in low for c in CONSENT_WORDS):
            errors.append("broadcast with no consent basis named")
        if not any(e in low for e in EXIT_WORDS):
            errors.append("broadcast with no exit line")
    if len(first) > 110:
        warnings.append("first line is %d characters; the chat list "
                        "preview will cut the news" % len(first))
    if first.lower().startswith(("dear valued", "hello everyone",
                                  "hi all", "hey guys",
                                  "dear customers")):
        warnings.append("greeting first; lead with the news or their context")
    hashtags = re.findall(r"#\w+", stripped)
    if len(hashtags) > 2:
        warnings.append("hashtag wall (%d); hashtags do nothing on "
                        "WhatsApp" % len(hashtags))
    if keywords and not any(k in first.lower() for k in keywords):
        warnings.append("no keyword in the first line")
    paragraphs = [p for p in stripped.split("\n\n") if p.strip()]
    for p in paragraphs:
        if len(p) > 700:
            warnings.append("wall of text: a paragraph over 700 "
                            "characters; break it for the phone")
            break
    if re.search(r"https?://\S+", stripped) and len(lines) < 2:
        warnings.append("bare link with no sentence saying what is "
                        "behind it")
    if stripped.count("!") >= 4:
        warnings.append("exclamation pile-up (%d)" % stripped.count("!"))
    return errors, warnings


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file", help="draft file, or - for stdin")
    ap.add_argument("--keywords", default="")
    ap.add_argument("--caption", action="store_true",
                    help="lint as a media caption (1,024 limit)")
    ap.add_argument("--broadcast", action="store_true",
                    help="require a consent basis and an exit line")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    text = sys.stdin.read() if args.file == "-" else \
        open(args.file, encoding="utf-8").read()
    if not text.strip():
        print("No input.", file=sys.stderr)
        return 2
    keywords = [k.strip().lower() for k in
                re.split(r"[,\s]+", args.keywords) if k.strip()]
    errors, warnings = lint(text, keywords, args.caption, args.broadcast)
    ready = not errors
    if args.json:
        print(json.dumps({"ready": ready, "errors": errors,
                          "warnings": warnings}, indent=2))
    else:
        print("READY" if ready else "NOT READY")
        for e in errors:
            print("ERROR: %s" % e)
        for w in warnings:
            print("WARN: %s" % w)
        if ready and not warnings:
            print("No length, bait, consent, disclosure or preview "
                  "problems found.")
    return 0 if ready else 1


if __name__ == "__main__":
    sys.exit(main())
