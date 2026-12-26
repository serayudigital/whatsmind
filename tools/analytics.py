#!/usr/bin/env python3
"""Read your own WhatsApp history back as a decision.

Input: a TSV or CSV table filled in by hand from your own counts.
Columns recognised: date, surface, type, sent, read, replies,
blocks, orders, score (optional draft score). Output: read,
replies, orders and blocks per 1,000 sent by surface and by type,
medians, totals, whether higher draft scores paid off for you,
and small-sample warnings. No benchmark is built in, because none
is published for your shop.

Usage:
    python3 tools/analytics.py history.tsv
    python3 tools/analytics.py history.tsv --json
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
                        return None
            return None

        rows.append({
            "date": row.get("date", ""),
            "surface": row.get("surface") or "(no surface)",
            "type": row.get("type", "message"),
            "sent": num("sent", "audience", "recipients") or 0.0,
            "read": num("read", "views") or 0.0,
            "replies": num("replies") or 0.0,
            "blocks": num("blocks") or 0.0,
            "orders": num("orders") or 0.0,
            "score": num("score"),
        })
    return rows


def per_1000(row, key):
    if row["sent"] <= 0:
        return None
    return row[key] / row["sent"] * 1000


def summarise(rows, key):
    groups = {}
    for r in rows:
        groups.setdefault(r[key], []).append(r)
    out = {}
    for name, rs in groups.items():
        entry = {"sends": len(rs)}
        for metric in ("read", "replies", "orders", "blocks"):
            rates = [per_1000(r, metric) for r in rs]
            rates = [x for x in rates if x is not None]
            entry[metric + "_per_1000_median"] = \
                round(statistics.median(rates), 2) if rates else None
        entry["small_sample"] = len(rs) < 4
        out[name] = entry
    return out


def score_check(rows):
    scored = [r for r in rows if r["score"] is not None
              and per_1000(r, "replies") is not None]
    if len(scored) < 6:
        return {"sends": len(scored),
                "note": "Too few scored sends to judge whether "
                        "scoring helped; keep recording scores."}
    scored.sort(key=lambda r: r["score"])
    half = len(scored) // 2
    low = [per_1000(r, "replies") + per_1000(r, "orders")
           for r in scored[:half]]
    high = [per_1000(r, "replies") + per_1000(r, "orders")
            for r in scored[half:]]
    return {
        "sends": len(scored),
        "low_half_response_per_1000": round(statistics.median(low), 2),
        "high_half_response_per_1000": round(statistics.median(high), 2),
        "note": "Median replies plus orders per 1,000 sent, "
                "lower-scored half against higher-scored half, "
                "for your number only.",
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file", help="table file, or - for stdin")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    text = sys.stdin.read() if args.file == "-" else \
        open(args.file, encoding="utf-8").read()
    rows = read_rows(text)
    if not rows:
        print("No rows.", file=sys.stderr)
        return 2
    result = {
        "sends": len(rows),
        "by_surface": summarise(rows, "surface"),
        "by_type": summarise(rows, "type"),
        "sent": sum(r["sent"] for r in rows),
        "replies": sum(r["replies"] for r in rows),
        "orders": sum(r["orders"] for r in rows),
        "blocks": sum(r["blocks"] for r in rows),
        "score_check": score_check(rows),
        "note": "Compared to your own baseline only. No benchmark "
                "is built in, and small samples are named as small.",
    }
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("Sends read: %d   sent %.0f   replies %.0f   "
              "orders %.0f   blocks %.0f"
              % (result["sends"], result["sent"], result["replies"],
                 result["orders"], result["blocks"]))
        for label, groups in (("By type", result["by_type"]),
                              ("By surface", result["by_surface"])):
            print(label)
            for name, e in groups.items():
                print("  %-18s sends %2d  replies/1k %s  orders/1k %s  "
                      "blocks/1k %s%s"
                      % (name[:18], e["sends"],
                         e["replies_per_1000_median"],
                         e["orders_per_1000_median"],
                         e["blocks_per_1000_median"],
                         "  SMALL SAMPLE" if e["small_sample"] else ""))
        sc = result["score_check"]
        print("Score check: %s" % sc["note"])
        if "high_half_response_per_1000" in sc:
            print("  lower-scored half %.2f, higher-scored half %.2f "
                  "response per 1,000"
                  % (sc["low_half_response_per_1000"],
                     sc["high_half_response_per_1000"]))
        print(result["note"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
