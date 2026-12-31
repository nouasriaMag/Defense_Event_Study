"""Write 30 random matched rows beside their original text, for checking by hand."""
import pandas as pd

FIELDS = ["ticker", "company", "place", "agency", "value", "own_value",
          "is_modification", "is_ceiling", "is_shared", "is_notice", "stale_revenue"]


def main():
    df = pd.read_csv("data/matched.csv", dtype=str, keep_default_na=False)
    index = pd.read_csv("data/index.csv", dtype=str).set_index("article_id")
    out = ["# Hand-check: 30 random rows", ""]
    for i, r in enumerate(df.sample(30, random_state=0).sort_values("date").to_dict("records"), 1):
        item = index.loc[r["article_id"]]
        out += [f"## {i}. {r['date']} {r['ticker']}", ""]
        out += [f"- **{f}:** {r[f] or '(blank)'}" for f in FIELDS]
        out += [f"- **page:** https://web.archive.org/web/{item.timestamp}/{item.url}",
                "", f"> {r['text']}", ""]
    with open("data/handcheck.md", "w") as f:
        f.write("\n".join(out))
    print("wrote data/handcheck.md")


if __name__ == "__main__":
    main()
