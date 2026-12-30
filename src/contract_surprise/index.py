"""List archived Pentagon contract pages: one row per article, earliest capture."""
import csv
import re
import time
from datetime import date
from pathlib import Path

import requests

UA = {"User-Agent": "contract-surprise-research/0.1"}
CDX = "https://web.archive.org/cdx/search/cdx"
PREFIXES = [
    "war.gov/News/Contracts/Contract/Article/*",
    "defense.gov/News/Contracts/Contract/Article/*",
]
MONTHS = "jan feb mar apr may jun jul aug sep oct nov dec".split()
SLUG = re.compile(r"/Article/(\d+)/contracts?-for-([a-z]+)-(\d+)-(\d{4})", re.I)


def parse_line(line):
    """Return (article_id, date, timestamp, url), or None if the URL has no date."""
    timestamp, url = line.split(" ", 1)
    m = SLUG.search(url)
    if not m or m[2][:3].lower() not in MONTHS:
        return None
    try:
        day = date(int(m[4]), MONTHS.index(m[2][:3].lower()) + 1, int(m[3]))
    except ValueError:
        return None
    return int(m[1]), day, timestamp, url.strip()


def earliest_captures(lines):
    best, skipped = {}, []
    for line in lines:
        row = parse_line(line)
        if row is None:
            skipped.append(line)
        elif row[0] not in best or row[2] < best[row[0]][2]:
            best[row[0]] = row
    return sorted(best.values(), key=lambda r: (r[1], r[0])), skipped


def main():
    lines = []
    for prefix in PREFIXES:
        r = requests.get(CDX, headers=UA, timeout=120, params={
            "url": prefix, "fl": "timestamp,original", "collapse": "urlkey",
            "filter": ["statuscode:200", "mimetype:text/html"]})
        r.raise_for_status()
        lines += r.text.splitlines()
        time.sleep(5)
    rows, skipped = earliest_captures(lines)
    Path("data/logs").mkdir(parents=True, exist_ok=True)
    with open("data/index.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["article_id", "date", "timestamp", "url"])
        w.writerows(rows)
    Path("data/logs/index_skipped.txt").write_text("\n".join(skipped) + "\n")
    print(f"{len(rows)} articles, {len(skipped)} URLs without a usable date (logged)")


if __name__ == "__main__":
    main()
