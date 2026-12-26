#!/usr/bin/env python3
"""Rank topics you collected yourself for WhatsApp planning.

Input: a TSV or CSV table of candidate topics with your own
observations. Columns recognised: topic (or name), interest
(distinct customers asking, Status replies, or your 1-5 rating),
growth (your 1-5 rating), competition (1-5, higher means more
crowded), pillar (optional). Topics matching your content pillars
score a fit bonus. Nothing is scraped; every number is yours.

Usage:
    python3 tools/trend_analyzer.py trends.tsv --pillars "stock,repairs"
    python3 tools/trend_analyzer.py trends.tsv --json
"""
import argparse
import csv
import io
import json
import sys


def read_rows(text):
    sample = text[:2048]
    dialect = csv.Sniffer().sniff(sample, delimiters="\t,;") \
        if any(c in sample for c in "\t,;") else csv.excel_tab
    reader = csv.DictReader(io.StringIO(text), dialect=dialect)
    rows = []
    for raw in reader:
        row = {(k or "").strip().lower(): (v or "").strip()
               for k, v in raw.items() if k}

        def num(*names, default=0.0):
            for n in names:
                if row.get(n):
                    try:
                        return float(row[n].replace(",", ""))
                    except ValueError:
                        return default
            return default

        rows.append({
            "topic": row.get("topic") or row.get("name") or "(unnamed)",
            "interest": num("interest", "asking", "replies"),
            "growth": num("growth", default=3.0),
            "competition": num("competition", default=3.0),
            "pillar": row.get("pillar", ""),
        })
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file", help="table file, or - for stdin")
    ap.add_argument("--pillars", default="")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    text = sys.stdin.read() if args.file == "-" else \
        open(args.file, encoding="utf-8").read()
    rows = read_rows(text)
    if not rows:
        print("No rows.", file=sys.stderr)
        return 2
    pillars = [p.strip().lower() for p in args.pillars.split(",")
               if p.strip()]
    max_interest = max((r["interest"] for r in rows), default=0) or 1
    for r in rows:
        interest_norm = r["interest"] / max_interest * 5
        fit = 1.0 if pillars and (r["pillar"].lower() in pillars or
                                  any(p in r["topic"].lower()
                                      for p in pillars)) else 0.0
        r["pillar_fit"] = bool(fit)
        r["score"] = round(interest_norm * 2 + r["growth"] * 1.5
                           + (5 - r["competition"]) * 1.0 + fit * 2, 2)
        weakest = min(
            [("interest", interest_norm), ("growth", r["growth"]),
             ("room to stand out", 5 - r["competition"]),
             ("pillar fit", 5 if fit else 1)],
            key=lambda kv: kv[1])
        r["weakest"] = weakest[0]
    ranked = sorted(rows, key=lambda r: -r["score"])
    result = {"ranked": ranked,
              "note": "Ranked from your own observations. Interest is "
                      "normalised to your strongest topic; this does "
                      "not predict replies or growth."}
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for r in ranked:
            print("%6.2f  %-32s weakest: %s%s"
                  % (r["score"], r["topic"][:32], r["weakest"],
                     "  [pillar fit]" if r["pillar_fit"] else ""))
        print(result["note"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
