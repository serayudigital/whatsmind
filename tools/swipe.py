#!/usr/bin/env python3
"""Rank collected WhatsApp sends by response per 1,000 sent.

Input: a TSV or CSV table filled in by hand from your own counts.
Columns recognised: name (or title), group (or type), sent (or
audience), replies, orders, blocks. Response is replies plus
orders per 1,000 sent; blocks per 1,000 are shown as the cost
beside every winner. Rows under the minimum audience are listed
separately as small samples, never ranked as winners. Group
medians are shown so one loud send does not set the standard.

Usage:
    python3 tools/swipe.py captured.tsv
    python3 tools/swipe.py captured.tsv --min-sent 100 --json
"""
import argparse
import csv
import io
import json
import statistics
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

        def num(*names):
            for n in names:
                if row.get(n):
                    try:
                        return float(row[n].replace(",", ""))
                    except ValueError:
                        return 0.0
            return 0.0

        rows.append({
            "name": row.get("name") or row.get("title") or "(unnamed)",
            "group": row.get("group") or row.get("type") or "(no group)",
            "sent": num("sent", "audience", "recipients"),
            "replies": num("replies"),
            "orders": num("orders"),
            "blocks": num("blocks"),
        })
    return rows


def rate(row, key):
    if row["sent"] <= 0:
        return 0.0
    return round(row[key] / row["sent"] * 1000, 2)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file", help="table file, or - for stdin")
    ap.add_argument("--min-sent", type=float, default=100)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    text = sys.stdin.read() if args.file == "-" else \
        open(args.file, encoding="utf-8").read()
    rows = read_rows(text)
    if not rows:
        print("No rows.", file=sys.stderr)
        return 2
    for r in rows:
        r["replies_per_1000"] = rate(r, "replies")
        r["orders_per_1000"] = rate(r, "orders")
        r["blocks_per_1000"] = rate(r, "blocks")
        r["response_per_1000"] = round(
            r["replies_per_1000"] + r["orders_per_1000"], 2)
    ranked = sorted([r for r in rows if r["sent"] >= args.min_sent],
                    key=lambda r: -r["response_per_1000"])
    small = [r for r in rows if r["sent"] < args.min_sent]
    groups = {}
    for r in ranked:
        groups.setdefault(r["group"], []).append(r["response_per_1000"])
    medians = {g: round(statistics.median(v), 2)
               for g, v in groups.items() if v}
    result = {"ranked": ranked, "small_samples": small,
              "group_medians": medians,
              "note": "Rates compare your rows to each other. Blocks "
                      "are the cost beside every winner. Small "
                      "samples are listed, never ranked."}
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for r in ranked:
            print("%-28s %-14s resp/1k %6.2f  replies/1k %6.2f  "
                  "orders/1k %6.2f  blocks/1k %6.2f"
                  % (r["name"][:28], r["group"][:14],
                     r["response_per_1000"], r["replies_per_1000"],
                     r["orders_per_1000"], r["blocks_per_1000"]))
        for g, m in medians.items():
            print("Median %s: %.2f response per 1,000" % (g, m))
        for r in small:
            print("SMALL SAMPLE (not ranked): %s" % r["name"])
        print(result["note"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
