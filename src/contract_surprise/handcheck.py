"""Write 30 random matched rows beside their original text, for checking by hand.

Usage: python -m contract_surprise.handcheck [round]   (each round gives 30 new rows)
"""
import sys

import pandas as pd

FIELDS = ["ticker", "company", "place", "agency", "value", "own_value", "ceiling_value", "awarded_date",
          "is_modification", "is_existing_contract", "is_ceiling", "not_to_exceed", "is_shared", "is_notice", "stale_revenue"]


def sample(df, round_number):
    """Rows 1-30 of a fixed shuffle for round 1, rows 31-60 for round 2, and so on."""
    first = df.sample(30, random_state=0)
    if round_number == 1:
        return first
    rest = df.drop(first.index).sample(frac=1, random_state=1)
    return rest.iloc[30 * (round_number - 2):30 * (round_number - 1)]


def main():
    round_number = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    df = pd.read_csv("data/matched.csv", dtype=str, keep_default_na=False)
    index = pd.read_csv("data/index.csv", dtype=str).set_index("article_id")
    out = [f"# Hand-check, round {round_number}: 30 random rows", ""]
    for i, r in enumerate(sample(df, round_number).sort_values("date").to_dict("records"), 1):
        item = index.loc[r["article_id"]]
        out += [f"## {i}. {r['date']} {r['ticker']}", ""]
        out += [f"- **{f}:** {r[f] or '(blank)'}" for f in FIELDS]
        out += [f"- **page:** https://web.archive.org/web/{item.timestamp}/{item.url}",
                "", f"> {r['text']}", ""]
    path = "data/handcheck.md" if round_number == 1 else f"data/handcheck_{round_number}.md"
    with open(path, "w") as f:
        f.write("\n".join(out))
    print("wrote", path)


if __name__ == "__main__":
    main()
