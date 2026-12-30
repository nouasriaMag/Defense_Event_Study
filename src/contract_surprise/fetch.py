"""Download archived pages slowly. Safe to stop and restart."""
import csv
import gzip
import random
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

from .index import UA

RAW = Path("data/raw")
DELAY = 2.7
MAX_FAILS_IN_A_ROW = 5


def log(article_id, message):
    with open("data/logs/fetch.log", "a") as f:
        f.write(f"{datetime.now(timezone.utc):%F %T} {article_id} {message}\n")


def fetch(session, row):
    """Try up to 4 times, waiting longer each time. Return the page or None."""
    url = f"https://web.archive.org/web/{row['timestamp']}id_/{row['url']}"
    for wait in (60, 120, 300, 0):
        try:
            r = session.get(url, headers=UA, timeout=60)
            if r.status_code == 200:
                return r.content
            problem = f"HTTP {r.status_code}"
            if r.status_code in (401, 403):
                raise SystemExit(f"Refused with {problem}: stopping")
            if r.status_code == 404:
                log(row["article_id"], problem)
                return None
        except requests.RequestException as e:
            problem = type(e).__name__
        log(row["article_id"], problem)
        time.sleep(wait)
    return None


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    rows = list(csv.DictReader(open("data/index.csv")))
    random.Random(0).shuffle(rows)
    todo = [r for r in rows if not (RAW / f"{r['article_id']}.html.gz").exists()]
    print(f"{len(todo)} of {len(rows)} pages to download", flush=True)
    session, fails = requests.Session(), 0
    for row in todo:
        page = fetch(session, row)
        if page is None:
            fails += 1
            if fails >= MAX_FAILS_IN_A_ROW:
                raise SystemExit("Too many failures in a row: stopping")
        else:
            fails = 0
            path = RAW / f"{row['article_id']}.html.gz"
            tmp = path.with_suffix(".tmp")
            tmp.write_bytes(gzip.compress(page))
            tmp.rename(path)
        time.sleep(DELAY)
    print("done", flush=True)


if __name__ == "__main__":
    main()
