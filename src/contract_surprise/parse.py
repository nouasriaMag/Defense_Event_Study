"""Turn saved announcement pages into one CSV row per award paragraph."""
import csv
import gzip
import re
from pathlib import Path

from bs4 import BeautifulSoup

AWARD = re.compile(
    r"\b(?:is|are|was|were|has|have|will|being)\b[\w\s,]{0,40}?\bawarded\b"
    r"|\bawarded\b|\bwill (?:each )?(?:share|compete)\b|\b(?:has|have) been added\b|\b(?:is|are|was|were) (?:being )?issued\b", re.I)
MONEY = re.compile(r"\$\s?(\d[\d,]*(?:\.\d+)?)(?:\s*(million|billion))?", re.I)
SUFFIX = re.compile(
    r"^(?:inc|llc|l\.l\.c|corp|corporation|co|company|lp|l\.p|llp|ltd|limited|incorporated|pc|plc|jv)\.?\*?$",
    re.I)
NOTICE = re.compile(r"^\W*(correction|update|editor|note|clarification)\w*\b", re.I)
SENTENCE_END = re.compile(r"(?<!\bInc)(?<!\bCorp)(?<!\bCo)(?<!\bNo)(?<!U\.S)\.\s+[A-Z]")
FIELDS = ["date", "article_id", "para", "agency", "company", "place", "n_companies", "value", "own_values",
          "is_modification", "is_shared", "is_notice", "text"]


def paragraphs(page):
    body = BeautifulSoup(page, "lxml").select_one("div.body")
    if body is None:
        return []
    texts = (re.sub(r"\s+", " ", p.get_text(" ")).strip() for p in body.find_all("p"))
    return [t for t in texts if t]


def is_heading(text):
    return len(text) < 80 and "$" not in text and text == text.upper()


def first_sentence(text):
    m = SENTENCE_END.search(text)
    return text[:m.start() + 1] if m else text


def split_name(chunk):
    """'Acme, Inc., Reston, Virginia (N00-1)' -> ('Acme, Inc.', 'Reston, Virginia')"""
    chunk = re.sub(r"\([^)]*\)|\*", "", chunk)
    chunk = re.sub(r"^\s*(?:and\s+)?", "", chunk).strip(" ,;*")
    parts = [p.strip() for p in chunk.split(",")]
    n = 1
    while n < len(parts) and SUFFIX.match(parts[n]):
        n += 1
    return ", ".join(parts[:n]).strip(" *"), ", ".join(p for p in parts[n:] if p)


def parse_value(after_verb):
    """First dollar amount in the award sentence. None if missing or a running total."""
    sentence = first_sentence(after_verb)
    m = MONEY.search(sentence)
    if not m or re.search(r"cumulative|total (?:contract )?value|from\s*$", sentence[:m.start()], re.I):
        return None
    scale = {"million": 1e6, "billion": 1e9}.get((m[2] or "").lower(), 1)
    return round(float(m[1].replace(",", "")) * scale)


def own_value(chunk):
    """Amount given for one awardee inside its brackets, else ''."""
    m = re.search(r"\([^)]*\$\s?(\d[\d,]*)[^)]*\)", chunk)
    return m[1].replace(",", "") if m else ""


def parse_award(text):
    """Return a dict, or None if the paragraph has no award wording."""
    notice = bool(NOTICE.match(text))
    m = AWARD.search(text)
    if not m:
        return None
    lead = NOTICE.sub("", text[:m.start()]).lstrip(" :")
    chunks = [c for c in lead.split(";") if split_name(c)[0]]
    names = [split_name(c) for c in chunks]
    if not names:
        return None
    after = text[m.end():]
    return {
        "company": " | ".join(n[0] for n in names),
        "place": " | ".join(n[1] for n in names),
        "n_companies": len(names),
        "value": parse_value(after),
        "own_values": " | ".join(own_value(c) for c in chunks),
        "is_modification": bool(re.search(r"\bmodif", first_sentence(after), re.I)),
        "is_shared": len(names) > 1 or bool(re.search(r"joint venture", text, re.I)),
        "is_notice": notice,
        "text": text,
    }


def parse_page(page):
    """Return (rows, rejected paragraphs)."""
    agency, rows, rejected = "", [], []
    for i, text in enumerate(paragraphs(page)):
        if is_heading(text):
            agency = text.strip(" *:")
            continue
        row = parse_award(text)
        if row is None:
            rejected.append((i, text))
        else:
            rows.append({"para": i, "agency": agency, **row})
    return rows, rejected


def main():
    index = list(csv.DictReader(open("data/index.csv")))
    rows, rejected, no_page = [], [], []
    for item in index:
        path = Path("data/raw") / f"{item['article_id']}.html.gz"
        if not path.exists():
            no_page.append(("not downloaded", item["date"], item["article_id"], "", ""))
            continue
        found, bad = parse_page(gzip.decompress(path.read_bytes()))
        key = {"date": item["date"], "article_id": item["article_id"]}
        rows += [{**key, **r} for r in found]
        rejected += [("no award wording", item["date"], item["article_id"], i, t) for i, t in bad]
        if not found:
            no_page.append(("no awards found", item["date"], item["article_id"], "", ""))
    with open("data/contracts.csv", "w", newline="") as f:
        w = csv.DictWriter(f, FIELDS)
        w.writeheader()
        w.writerows(rows)
    with open("data/logs/parse_dropped.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["reason", "date", "article_id", "para", "text"])
        w.writerows(no_page + rejected)
    missing = sum(r["value"] is None for r in rows)
    print(f"{len(index)} pages indexed, {len(no_page)} missing or empty")
    print(f"{len(rows)} awards, {missing} without a clear value, {len(rejected)} paragraphs rejected")


if __name__ == "__main__":
    main()
