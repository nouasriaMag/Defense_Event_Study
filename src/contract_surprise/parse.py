"""Turn saved announcement pages into one CSV row per award paragraph."""
import csv
import gzip
import os
import re
from concurrent.futures import ProcessPoolExecutor
from datetime import date
from pathlib import Path

from bs4 import BeautifulSoup

AWARD = re.compile(
    r"\b(?:is|are|was|were|has|have|will|being)\b[\w\s,]{0,40}?\bawarded\b"
    r"|\bawarded\b|\bwas award an?\b|\bis the successful offeror\b|\bwill (?:each )?(?:share|compete)\b|\b(?:has|have) been added\b|\b(?:is|are|was|were) (?:being )?issued\b", re.I)
# A stray space around the first comma is accepted ("$7, 099,974"); "$12,523,37" is not a number.
NUMBER = r"\$\s?(\d{1,3}\s?,\s?\d{3}(?:,\d{3})*(?:\.\d+)?|\d+(?:\.\d+)?)(?!,?\d)"
MONEY = re.compile(NUMBER + r"(?:\s*(million|billion))?", re.I)
MODIFICATION = re.compile(r"\bmodifications?\b|\bbeing modified\b|\bceiling increase\b", re.I)
CEILING = re.compile(r"\bceiling\b|\bmaximum\b|\bumbrella\b", re.I)
OPEN_ENDED = re.compile(r"indefinite.delivery", re.I)
NOT_TO_EXCEED = re.compile(r"\bnot.to.exceed\b", re.I)
# "in order to", "each order" and "task order contract" do not describe an order being placed.
EXISTING = re.compile(
    r"\bpreviously.(?:awarded|issued|announced|existing|competed)\b|\bexisting\b[^.]{0,60}\b(?:contract|agreement)\b"
    r"|\b(?:under|against)\b(?:\s[^\s.;]+){0,8}?\s(?:contract|agreement)\b"
    r"|(?<!\bin )(?<!\beach )(?<!\bitem )\border\b(?!.dependent)(?! contract)(?! to (?:provide|support|ensure)\b)"
    r"|\bexercis\w+\b[^.]{0,40}\boption|\bdefinitiz\w+(?! line item)\b", re.I)
THIS_ORDER = re.compile(r"\bThis (?:delivery |task )?order\b|\bThis \w+ exercises\b")
THIS_MODIFICATION = re.compile(r"\bThis (?:contract )?modification\b")
STATED_CEILING = re.compile(
    r"\b(?:ceiling|maximum)(?: (?:dollar|contract|ordering|program|potential))?(?: (?:value|amount|ceiling))?"
    r"(?: for [^$.]{0,60})?(?: of| is|:)?(?: up to| approximately)? " + MONEY.pattern, re.I)
MONTHS = "jan feb mar apr may jun jul aug sep oct nov dec".split()
AWARDED_ON = re.compile(
    r"(?:\(|\.\)? |activity |\) |\bcontracts? (?:was |were )?)awarded(?: on)? "
    r"((?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*)\.? (\d{1,2})[,.] (\d{4})", re.I)
ORDER = re.compile(r"\b(?:delivery|task) order\b", re.I)
MIN_PLAUSIBLE = 1_000_000  # announcements start at millions, so smaller amounts are typos
# "The value of this contract modification is $500,615,405"
STATED = re.compile(
    r"\b(?:value|amount) of (?:this|the) (?:contract |delivery |task )?"
    r"(?:modification|action|order|award|contract action) is " + MONEY.pattern, re.I)
# W91CRB-24-D-0011, also without dashes, with stray spaces or other dash characters. The letter is the
# type: D = open-ended contract, F = order, C = ordinary contract. Old orders add a number at the end.
DASH = r"[\s\-\u2010-\u2015\u2212]{0,3}"
CONTRACT = re.compile(rf"\b([A-Z][A-Z0-9]{{5}}){DASH}(\d{{2}}){DASH}([A-Z]){DASH}([A-Z0-9]{{4}})"
                      rf"(?:[\-\u2010-\u2015\u2212/]([A-Z0-9]{{4}}))?\b")
# Numbers with a typo or a digit as type (W9124P-19-9-0001), kept as printed.
ODD_CONTRACT = re.compile(r"\b[A-Z][A-Z0-9]{0,6}-?(?=[A-Z0-9\-]*\d)[A-Z0-9]{1,6}-[A-Z0-9\-]{4,12}\b")
SOLICITATION = set("BQRST")
FUNDED_BY_ORDER = re.compile(r"\bfund\w*\b[^.]{0,60}\bdetermined with each (?:\w+ ){0,2}order\b", re.I)
GOVERNMENT_SHARE = re.compile(
    r"\bgovernment(?:'s|\u2019s)? (?:cost.)?(?:share|funding)(?: (?:for|of) the (?:agreement|contract))?"
    r"(?: is| of)? " + MONEY.pattern, re.I)
OTHER_SHARE = re.compile(r"\bcost.shar|\bcontractor(?:'s|\u2019s)? share\b", re.I)
SUFFIX = re.compile(
    r"^(?:inc|llc|l\.l\.c|corp|corporation|co|company|lp|l\.p|llp|ltd|limited|incorporated|pc|plc|jv)\.?\*?$",
    re.I)
NOTICE = re.compile(r"^\W*(correction|update|editor|note|clarification)\w*\b", re.I)
SENTENCE_END = re.compile(r"(?<!\bInc)(?<!\bCorp)(?<!\bCo)(?<!\bNo)(?<!U\.S)\.\s+[A-Z]")
FIELDS = ["date", "article_id", "para", "agency", "company", "place", "n_companies", "value", "own_values",
          "ceiling_value", "contract_number", "awarded_date",
          "is_modification", "is_existing_contract", "is_ceiling", "not_to_exceed", "is_shared", "is_notice", "text"]


def clean(text):
    return re.sub(r"\s+", " ", text).strip()


def starts_award(line):
    m = AWARD.search(line)
    return bool(m and "," in line[:m.start()] and MONEY.search(line) and not line[0].islower())


def split_lines(lines):
    """Split a block holding several awards. Loose lines join a neighbour, so no text is lost."""
    lines = [t for t in map(clean, lines) if t]
    if sum(map(starts_award, lines)) < 2:
        headings = [t for t in lines if is_heading(t)]
        rest = [t for t in lines if not is_heading(t)]
        return headings + ([" ".join(rest)] if rest else [])
    out, pending = [], ""
    for line in lines:
        if is_heading(line):
            out.append(line)
        elif line.endswith((";", ",", "; and")):
            pending = f"{pending} {line}".strip()
        elif starts_award(line) or pending or not out or is_heading(out[-1]):
            out.append(f"{pending} {line}".strip())
            pending = ""
        else:
            out[-1] += " " + line
    return out + ([pending] if pending else [])


def paragraphs(page):
    body = BeautifulSoup(page, "lxml").select_one("div.body")
    if body is None:
        return []
    for br in body.find_all("br"):
        br.replace_with("\x00")
    blocks = [p.get_text(" ") for p in body.find_all("p")]
    if sum(map(len, blocks)) < 0.5 * len(body.get_text(" ")):
        for tag in body.find_all(["p", "div"]):
            tag.append("\x00")
        blocks = [body.get_text(" ")]
    return [t for block in blocks for t in split_lines(block.split("\x00"))]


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


def amount(match):
    scale = {"million": 1e6, "billion": 1e9}.get((match[2] or "").lower(), 1)
    value = round(float(re.sub(r"[,\s]", "", match[1])) * scale)
    return value if value == 0 or value >= MIN_PLAUSIBLE else None


def parse_value(after_verb, is_modification=False):
    """Dollar value of this action. None if it is missing or only a running total is given."""
    sentence = first_sentence(after_verb)
    m = MONEY.search(sentence)
    if m:
        before = sentence[:m.start()]
        total = re.search(r"cumulative|total (?:contract )?value|\bfrom\s*$", before, re.I)
        new_total = re.search(r"with a total value of\s*$", before, re.I) and not is_modification
        if not total or new_total:
            return amount(m)
    stated = STATED.search(after_verb)
    return amount(MONEY.search(stated[0])) if stated else None


def numbers(text):
    """Contract numbers in the text, written the standard way. Solicitation numbers are skipped."""
    found = [m.groups() for m in CONTRACT.finditer(text) if m[3] not in SOLICITATION]
    return ["-".join(p for p in parts if p) for parts in found]


def number_type(number):
    """'W91CRB-24-D-0011' -> 'D', 'W91CRB-14-D-0011-0003' -> 'F' (an order), '' if unknown."""
    m = CONTRACT.fullmatch(number)
    if not m:
        m = re.search(r"-\d{2}-([A-Z])-", number)
        return m[1] if m else ""
    return "F" if m[3] == "D" and m[5] else m[3]


def contract_number(text, chunk="", opens_contract=False):
    """The award's own number, else ''. For a modification this is the contract being modified.

    Looked for beside the company name, then after "contracting activity", then anywhere. If the closing
    brackets give an order and its parent, the award is the order, unless the text opens a new contract."""
    beside = numbers(chunk)
    if beside:
        return beside[0]
    end = text.lower().rfind("contracting activity")
    closing = numbers(text[end:]) if end >= 0 else []
    if closing:
        wanted = "D" if opens_contract else "F"
        return next((n for n in closing if number_type(n) == wanted), closing[0])
    odd = ODD_CONTRACT.findall(text[end:]) if end >= 0 else []
    odd = [n for n in odd if number_type(n) not in SOLICITATION]
    return (odd or numbers(text) or [""])[0]


def is_order_under_d(text, number):
    """True if the award is itself an order and the text names its D contract."""
    return number_type(number) == "F" and any(CONTRACT.fullmatch(n)[3] == "D" for n in numbers(text))


def government_share(after_verb, value):
    """For a cost-share award, only the government's part. Unchanged if the split is not stated."""
    m = GOVERNMENT_SHARE.search(after_verb)
    if value is None or not m or not OTHER_SHARE.search(after_verb):
        return value
    share = amount(MONEY.search(m[0]))
    return min(value, share) if share else value


def is_ceiling(sentence):
    """True if the amount is an upper limit for future orders, not an order itself.

    A modification or order under an older open-ended contract is a real award."""
    new_open_ended = (OPEN_ENDED.search(sentence) and not MODIFICATION.search(sentence)
                      and not ORDER.search(sentence))
    return bool(CEILING.search(sentence) or new_open_ended)


def is_existing_contract(text, sentence):
    """True for orders and actions under an earlier contract."""
    this_order = THIS_ORDER.search(text) and not OPEN_ENDED.search(sentence)
    return bool(EXISTING.search(sentence) or this_order)


def ceiling_value(after_verb, value):
    """The upper limit of a ceiling award: its headline amount, or a maximum stated in the text."""
    if value is not None:
        return value
    stated = STATED_CEILING.search(after_verb)
    return amount(MONEY.search(stated[0])) if stated else None


def awarded_date(text):
    """Award date when the text states one, as YYYY-MM-DD, else ''."""
    m = AWARDED_ON.search(text)
    if not m:
        return ""
    try:
        return date(int(m[3]), MONTHS.index(m[1][:3].lower()) + 1, int(m[2])).isoformat()
    except ValueError:
        return ""


def own_value(chunk):
    """Amount given for one awardee inside its brackets, else ''."""
    m = re.search(r"\([^)]*" + NUMBER + r"[^)]*\)", chunk)
    return re.sub(r"[,\s]", "", m[1]) if m else ""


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
    sentence = first_sentence(after)
    is_modification = bool(MODIFICATION.search(text[:m.start()] + sentence)
                           or THIS_MODIFICATION.search(text))
    value = parse_value(after, is_modification)
    if not is_modification:  # modifications give running totals, not their own split
        value = government_share(after, value)
    own_numbers = [contract_number(text, c, is_ceiling(sentence)) for c in chunks]
    order_under_d = all(is_order_under_d(text, n) for n in own_numbers)
    is_order = all(number_type(n) == "F" for n in own_numbers)  # even if the parent is not named
    existing = not is_modification and (is_existing_contract(text, sentence) or is_order)
    new_d = not is_modification and not existing and any(number_type(n) == "D" for n in own_numbers)
    ceiling = is_ceiling(sentence) or new_d or bool(FUNDED_BY_ORDER.search(text) and not order_under_d)
    return {
        "company": " | ".join(n[0] for n in names),
        "place": " | ".join(n[1] for n in names),
        "n_companies": len(names),
        "value": value,
        "ceiling_value": ceiling_value(after, value) if ceiling else None,
        "contract_number": " | ".join(own_numbers),
        "awarded_date": "" if notice else awarded_date(text),
        "own_values": " | ".join(own_value(c) for c in chunks),
        "is_modification": is_modification,
        "is_existing_contract": existing,
        "is_ceiling": ceiling,
        "not_to_exceed": bool(NOT_TO_EXCEED.search(sentence)),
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


def read_page(article_id):
    path = Path("data/raw") / f"{article_id}.html.gz"
    return parse_page(gzip.decompress(path.read_bytes())) if path.exists() else None


def main():
    index = list(csv.DictReader(open("data/index.csv")))
    rows, rejected, no_page = [], [], []
    with ProcessPoolExecutor(max_workers=max(1, (os.cpu_count() or 2) // 2)) as pool:
        pages = list(pool.map(read_page, [i["article_id"] for i in index], chunksize=50))
    for item, page in zip(index, pages):
        if page is None:
            no_page.append(("not downloaded", item["date"], item["article_id"], "", ""))
            continue
        found, bad = page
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
