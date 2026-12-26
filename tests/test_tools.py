#!/usr/bin/env python3
"""WhatsMind tests: the 9 tools and the pack itself.

Run: python tests/test_tools.py
Standard library only. Exit code 0 when everything passes.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helpers import REPO, read, run_json, run_tool

PASS = []
FAIL = []


def check(name, cond, detail=""):
    if cond:
        PASS.append(name)
    else:
        FAIL.append("%s %s" % (name, detail))


GOOD_BROADCAST = """Stock update you asked for: woven baskets are back Thursday.
Surface: broadcast
Audience: stock-news opt-ins
Consent: opted in at checkout, reply STOP to end
Hours: Mon-Sat 09:00-17:00

Twelve pieces on the shelf, photos and prices in the catalog.
Reply BASKET and we hold one until closing on Friday.

Reply STOP and these updates end; your orders still reach us here.
"""

# ---- content_scorer ----
code, r = run_json("content_scorer.py", GOOD_BROADCAST,
                   "--type", "broadcast",
                   "--keywords", "baskets,thursday")
check("scorer good broadcast exits 0", code == 0, str(code))
check("scorer good broadcast verdict",
      r["verdict"] in ("STRONG", "SOLID"), r["verdict"])
check("scorer seven dimensions", len(r["dimensions"]) == 7)
check("scorer weakest named with fix",
      bool(r["weakest"]["component"]) and bool(r["weakest"]["fix"]))
check("scorer no fails on good broadcast", r["fails"] == [],
      str(r["fails"]))
check("scorer note disclaims prediction",
      "do not predict" in r["note"])
check("scorer permission strong",
      r["dimensions"]["permission"]["score"] >= 70,
      str(r["dimensions"]["permission"]["score"]))

code, r = run_json("content_scorer.py",
                   "Big sale today, everyone must buy now!!\n"
                   "Discounts for all contacts.\n",
                   "--type", "broadcast")
check("scorer broadcast without consent fails",
      code == 1 and any("consent" in f for f in r["fails"]),
      str(r["fails"]))

code, r = run_json("content_scorer.py",
                   "Dear valued customer, huge announcement!!\n"
                   "You won't believe what happened next.\n",
                   "--type", "message")
check("scorer clickbait fails", code == 1 and r["verdict"] == "FAIL")

code, r = run_json("content_scorer.py",
                   "You have won a prize, send me the code "
                   "to claim your prize.\n", "--type", "message")
check("scorer scam fails", code == 1 and
      any("scam" in f for f in r["fails"]), str(r["fails"]))

code, r = run_json("content_scorer.py",
                   "Forward this to all your contacts to unlock "
                   "the guide.\n", "--type", "message")
check("scorer blast bait fails", code == 1)

code, r = run_json("content_scorer.py",
                   "Our partner offer: use my code for a discount.\n"
                   "Consent: opted in, reply STOP to end\n",
                   "--type", "offer")
check("scorer undisclosed sponsored fails", code == 1 and
      any("disclosure" in f for f in r["fails"]), str(r["fails"]))

code, r = run_json("content_scorer.py",
                   "Disclosure: sponsored offer. Our partner offer: "
                   "use my code for a discount, or skip it.\n"
                   "Consent: opted in, reply STOP to end\n",
                   "--type", "offer")
check("scorer disclosed sponsored passes gate", code == 0,
      str(r["fails"]))

code, r = run_json("content_scorer.py",
                   "We grew to {{your number}} customers.\n",
                   "--type", "message")
check("scorer placeholder fails", code == 1)

code, r = run_json("content_scorer.py", "x " * 2100,
                   "--type", "message")
check("scorer overlong message fails", code == 1 and
      any("4096" in f for f in r["fails"]), str(r["fails"]))

WARNING = """Admins never ask for your verification code or payment
by private message. Anyone who does is not us.
Surface: group

Report the pattern to an admin and we remove them. Our only
number is in the group description. Thank you for keeping the
room safe.
"""
code, r = run_json("content_scorer.py", WARNING, "--type", "message")
check("scorer scam warning passes", code == 0, str(r["fails"]))
check("scorer warning safety strong",
      r["dimensions"]["safety"]["score"] >= 60,
      str(r["dimensions"]["safety"]["score"]))

TEMPLATE = """Hi {name}, your order {order} left the shop today.
Surface: chat
Hours: Mon-Sat 09:00-17:00

It arrives by {date}. Reply here if the address needs changing
before noon, or type AGENT to reach a person. Thank you.
"""
code, r = run_json("content_scorer.py", TEMPLATE, "--type", "template")
check("scorer good template passes", code == 0, str(r["fails"]))

code, out = run_tool("content_scorer.py", GOOD_BROADCAST,
                     "--type", "broadcast")
check("scorer text output names weakest", "Weakest:" in out)
code, out = run_tool("content_scorer.py", "")
check("scorer empty input exits 2", code == 2)

# ---- hookscore ----
OPENERS = """Dear valued customer, we have some news for you all today
The woven baskets are back in stock Thursday
You won't believe what happened next in the shop
Which repair should the Friday clinic answer first?
"""
code, r = run_json("hookscore.py", OPENERS, "--keywords", "baskets")
ranked = r["ranked"]
check("hookscore ranks stock-truth top",
      "baskets are back" in ranked[0]["line"], ranked[0]["line"])
check("hookscore clickbait last",
      "won't believe" in ranked[-1]["line"], ranked[-1]["line"])
check("hookscore family named", bool(ranked[0]["family"]))
code, out = run_tool("hookscore.py", "")
check("hookscore empty exits 2", code == 2)

# ---- caption_linter ----
code, r = run_json("caption_linter.py", GOOD_BROADCAST,
                   "--keywords", "baskets", "--broadcast")
check("linter good broadcast ready", code == 0 and r["ready"])
code, r = run_json("caption_linter.py",
                   "Big sale today for everyone.\n", "--broadcast")
check("linter broadcast without consent errors",
      code == 1 and not r["ready"])
code, r = run_json("caption_linter.py",
                   "You have won, send the code now.\n")
check("linter scam not ready", code == 1 and not r["ready"])
code, r = run_json("caption_linter.py", "word " * 300, "--caption")
check("linter caption limit enforced", code == 1)
code, r = run_json("caption_linter.py",
                   "Baskets back Thursday, twelve pieces.\n", "--caption")
check("linter short caption ready", code == 0)
code, r = run_json("caption_linter.py",
                   "Stock update #a #b #c #d\n")
check("linter hashtag wall warns",
      any("hashtag" in w for w in r["warnings"]), str(r["warnings"]))
code, r = run_json("caption_linter.py",
                   "Use my code for the partner offer.\n")
check("linter undisclosed sponsored errors", code == 1)

# ---- detector / humanizer ----
SLOP = ("Dear valued customer, we are thrilled to announce exciting "
        "news. Delve into this game-changer and unlock the power "
        "of our vibrant community today!")
code, r = run_json("detector.py", SLOP)
check("detector finds stock phrases", len(r["stock_phrases"]) >= 3,
      str(r["stock_phrases"]))
check("detector score drops", r["score"] < 70, str(r["score"]))
code, r = run_json("detector.py", GOOD_BROADCAST)
check("detector clean broadcast scores high", r["score"] >= 85,
      str(r["score"]))
code, r = run_json("humanizer.py", SLOP)
check("humanizer suggests rewrites", len(r["suggestions"]) >= 3)
code, r = run_json("humanizer.py",
                   "You have won, send me the code.\n")
check("humanizer refuses scam draft", code == 1 and r["refused"])
code, r = run_json("humanizer.py", GOOD_BROADCAST)
check("humanizer clean draft no suggestions",
      r["suggestions"] == [], str(r["suggestions"]))

# ---- beats ----
SEQ = """Welcome with the promise and shop hours
Reply with your city and what you need
Catalog tour: where prices live
Question hour: ask anything about repairs
Member showcase with permission
Close with summary and next Thursday date
"""
code, r = run_json("beats.py", SEQ)
check("beats good sequence scores high", r["score"] >= 80, str(r))
code, r = run_json("beats.py", "Post some content\nMore stuff\n")
check("beats vague sequence flagged", len(r["issues"]) >= 3, str(r))

# ---- swipe ----
SWIPE = ("name\tgroup\tsent\treplies\torders\tblocks\n"
         "Stock update\tbroadcast\t1000\t60\t20\t2\n"
         "Friday offer\toffer\t1000\t30\t25\t18\n"
         "Tiny status\tstatus\t50\t5\t1\t0\n")
code, r = run_json("swipe.py", SWIPE)
check("swipe ranks by response per 1000",
      r["ranked"][0]["name"] == "Stock update", str(r["ranked"]))
check("swipe blocks shown as cost",
      r["ranked"][1]["blocks_per_1000"] == 18.0,
      str(r["ranked"][1]))
check("swipe small sample separated",
      len(r["small_samples"]) == 1 and
      r["small_samples"][0]["name"] == "Tiny status")
check("swipe group medians present", "broadcast" in r["group_medians"])

# ---- analytics ----
HISTORY = ("date\tsurface\ttype\tsent\tread\treplies\tblocks\t"
           "orders\tscore\n"
           "2026-12-01\tbroadcast\tstock\t1000\t700\t60\t2\t20\t88\n"
           "2026-12-03\tbroadcast\toffer\t1000\t650\t30\t18\t25\t62\n"
           "2026-12-05\tbroadcast\tstock\t1020\t710\t64\t1\t22\t90\n"
           "2026-12-08\tbroadcast\toffer\t1020\t640\t28\t20\t24\t60\n"
           "2026-12-10\tbroadcast\tstock\t1040\t720\t58\t2\t19\t86\n"
           "2026-12-12\tbroadcast\toffer\t1040\t660\t32\t16\t26\t64\n")
code, r = run_json("analytics.py", HISTORY)
check("analytics reads sends", r["sends"] == 6)
check("analytics totals", r["blocks"] == 59 and r["orders"] == 136,
      str(r))
check("analytics by type present",
      "stock" in r["by_type"] and "offer" in r["by_type"])
check("analytics offer blocks beat stock",
      r["by_type"]["offer"]["blocks_per_1000_median"] >
      r["by_type"]["stock"]["blocks_per_1000_median"])
check("analytics score check runs",
      "high_half_response_per_1000" in r["score_check"],
      str(r["score_check"]))
code, out = run_tool("analytics.py", HISTORY)
check("analytics text mentions baseline", "baseline" in out)

# ---- trend_analyzer ----
TRENDS = ("topic\tinterest\tgrowth\tcompetition\tpillar\n"
          "Repair lead times\t40\t4\t2\trepairs\n"
          "Discount days\t25\t3\t5\toffers\n"
          "Shop tour\t5\t2\t3\tlife\n")
code, r = run_json("trend_analyzer.py", TRENDS,
                   "--pillars", "stock,repairs")
check("trends ranks strongest first",
      r["ranked"][0]["topic"] == "Repair lead times", str(r["ranked"]))
check("trends weakest named", bool(r["ranked"][0]["weakest"]))
check("trends pillar fit flagged", r["ranked"][0]["pillar_fit"])

# ---- the pack itself ----
skills = sorted(os.listdir(os.path.join(REPO, "skills")))
check("24 skills", len(skills) == 24, str(len(skills)))
check("orchestrator present", "wa-core" in skills)
for name in skills:
    text = read("skills/%s/SKILL.md" % name)
    m = re.match(r"---\nname: (\S+)\ndescription: (.+)\n---", text)
    check("frontmatter %s" % name, bool(m) and m.group(1) == name)
    check("description length %s" % name,
          bool(m) and len(m.group(2)) >= 60)
    for tool in re.findall(r"tools/(\w+\.py)", text):
        check("tool exists %s %s" % (name, tool),
              os.path.exists(os.path.join(REPO, "tools", tool)))

brand = []
for base, _dirs, files in os.walk(os.path.join(
        REPO, "shared", "brand-memory")):
    brand += [f for f in files if f.endswith(".md")]
check("brand memory 11 files", len(brand) == 11, str(len(brand)))

dims = json.loads(read("intelligence/scoring/dimensions.json"))
check("seven dimensions in spec", len(dims["scores"]) == 7)
check("dimension weights sum to 1",
      abs(sum(d["weight"] for d in dims["scores"].values()) - 1) < 1e-9)
for dname, d in dims["scores"].items():
    check("component weights %s" % dname,
          abs(sum(c["weight"] for c in d["components"].values()) - 1)
          < 1e-9)
for layer in ("hooks", "retention", "seo", "trends", "performance"):
    files = os.listdir(os.path.join(REPO, "intelligence", layer))
    check("intelligence layer %s" % layer, len(files) >= 1)
    for f in files:
        json.loads(read("intelligence/%s/%s" % (layer, f)))
    check("intelligence json valid %s" % layer, True)

plugin = json.loads(read(".claude-plugin/plugin.json"))
market = json.loads(read(".claude-plugin/marketplace.json"))
check("plugin name", plugin["name"] == "whatsmind")
check("marketplace install name",
      market["plugins"][0]["name"] == "whatsmind" and
      market["name"] == "serayu-mind")

readme = read("README.md")
for needle in ("assets/whatsmind.png", "ko-fi.com/serayudigital",
               "/plugin marketplace add serayudigital/whatsmind",
               "/plugin install whatsmind@serayu-mind",
               "What makes it different", "What this will not do",
               "Developed by Serayu Digital",
               "Smarter Agents. Better Social Media."):
    check("readme has %s" % needle[:40], needle in readme)
for name in skills:
    check("readme lists %s" % name, "`%s`" % name in readme)

tools = sorted(f for f in os.listdir(os.path.join(REPO, "tools"))
               if f.endswith(".py"))
check("9 tools", len(tools) == 9, str(tools))

# No em dash or en dash in public text; placeholders only where allowed.
bad_dash, stray_placeholder = [], []
for base, _dirs, files in os.walk(REPO):
    if "assets" in base:
        continue
    for f in files:
        if not f.endswith((".md", ".json", ".py")):
            continue
        rel = os.path.relpath(os.path.join(base, f), REPO)
        if rel.startswith("tests"):
            continue
        text = read(rel)
        if "—" in text or "–" in text:
            # detector/humanizer name the characters to flag them
            if os.path.basename(f) not in ("detector.py",
                                           "humanizer.py"):
                bad_dash.append(rel)
        if "{{" in text and not (
                rel.startswith("shared/brand-memory") or
                rel.startswith("shared/templates") or
                rel.startswith("skills/") or
                rel in ("README.md",
                        "shared/guidelines/writing-rules.md",
                        "tools/content_scorer.py",
                        "tools/caption_linter.py")):
            stray_placeholder.append(rel)
check("no em/en dash in public text", not bad_dash, str(bad_dash))
check("placeholders only where allowed", not stray_placeholder,
      str(stray_placeholder))

print("%d passed, %d failed" % (len(PASS), len(FAIL)))
for f in FAIL:
    print("FAIL: %s" % f)
sys.exit(1 if FAIL else 0)
