#!/usr/bin/env python3
"""Copy each theatre's "Timeline so far" from the CSI dashboard into an edition.

The dashboard (csidashboard.pages.dev) keeps a dated timeline for each theatre in
watchlist.json. This writes it into the edition's CONFLICTS list as `timeline`
(shown under Conflicts Monitored → Latest development) and sets `latest` to a
plain-text copy, which the Monthly Insights app's text fallback reads.

Run it on every new biweekly edition, then copy the edition to index.html:

    python3 tools/sync-dashboard-timelines.py 11-24-nov-2026.html

Conflicts the dashboard does not track keep their written `latest`. Use
--json FILE to read a saved copy of watchlist.json instead of fetching it.
"""
import argparse
import json
import re
import sys
import urllib.request

WATCHLIST_URL = "https://withoutequal31.github.io/ConflictStudiesDashboard/watchlist.json"

# dashboard item id -> brief conflict code
CODE = {
    "RU_UA": "RUS-UKR", "IL_GZ": "ISR-PAL", "IL_US_IR": "US-ISR-IRN", "IL_LB": "ISR-LBN",
    "TH_KH": "THA-KHM", "US_VE": "US-VEN", "SCS": "SCS", "TW": "TWN", "CN_JP": "CHN-JPN",
    "IN_PK": "IND-PAK", "MM": "MMR", "ME_SPILL": "ME-SPILL",
    "RU_EU": "RUS-EUR", "KR": "KOR", "SD": "SDN",
}
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def fmt_date(d):
    y, m, day = d.split("-")
    return f"{int(day)} {MONTHS[int(m) - 1]} {y}"


def load_watchlist(path):
    if path:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    with urllib.request.urlopen(WATCHLIST_URL, timeout=60) as r:
        return json.load(r)


def conflict_span(page, code):
    """Start/end of one `{ code: 'X', ... }` entry in the CONFLICTS list."""
    start = page.index("{ code: '" + code + "'")
    end = page.find("\n    { code: '", start + 5)
    if end == -1:
        end = page.index("\n  ];", start)
    return start, end


def sync(page, watchlist):
    report = []
    seen = set()
    for item in watchlist["items"]:
        code = CODE.get(item["id"])
        if not code:
            report.append(f"skipped dashboard item {item['id']} ({item.get('name')}): no brief code mapped")
            continue
        if "{ code: '" + code + "'" not in page:
            report.append(f"skipped {code}: not in this edition's CONFLICTS list")
            continue
        entries = sorted((e for e in item.get("timeline") or [] if e.get("date") and e.get("text")),
                         key=lambda e: e["date"])
        if not entries:
            report.append(f"skipped {code}: dashboard has no timeline yet")
            continue
        rows = [[e["date"], e["text"], e.get("url", ""), 1 if e.get("unverified") else 0] for e in entries]
        latest = " · ".join(f"{fmt_date(e['date'])}: {e['text']}" + (" (unverified)" if e.get("unverified") else "")
                            for e in entries)
        start, end = conflict_span(page, code)
        block = page[start:end]
        # drop any earlier timeline and the write-up's sources (each entry carries its own)
        block = re.sub(r",\n\s+timeline: \[\[.*?\]\](?=\s*\}|,\n)", "", block, flags=re.S)
        block = re.sub(r",\n\s+src: \[\[.*?\]\](?=\s*\}|,\n)", "", block, flags=re.S)
        new, n = re.subn(r'latest: "(?:[^"\\]|\\.)*"',
                         lambda m: "latest: " + json.dumps(latest, ensure_ascii=False) +
                                   ",\n      timeline: " + json.dumps(rows, ensure_ascii=False),
                         block, count=1)
        if n != 1:
            raise SystemExit(f"{code}: no `latest` field found to replace")
        page = page[:start] + new + page[end:]
        seen.add(code)
        report.append(f"{code}: {len(rows)} entries, {rows[0][0]} to {rows[-1][0]}"
                      + (f", {sum(r[3] for r in rows)} unverified" if any(r[3] for r in rows) else ""))
    others = [c for c in re.findall(r"\{ code: '([A-Z-]+)'", page) if c not in seen]
    if others:
        report.append("kept written latest (not on the dashboard): " + ", ".join(others))
    return page, report


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("edition", help="edition page to update, e.g. 11-24-nov-2026.html")
    ap.add_argument("--json", help="read watchlist.json from this file instead of the dashboard")
    args = ap.parse_args()
    watchlist = load_watchlist(args.json)
    with open(args.edition, encoding="utf-8") as f:
        page = f.read()
    if "c.timeline" not in page:
        sys.exit(f"{args.edition} has no timeline renderer; build it from an edition that has one "
                 "(11-24-nov-2026.html or later).")
    page, report = sync(page, watchlist)
    with open(args.edition, "w", encoding="utf-8") as f:
        f.write(page)
    print(f"dashboard review date: {watchlist.get('meta', {}).get('reviewDate', '?')}")
    print("\n".join(report))


if __name__ == "__main__":
    main()
