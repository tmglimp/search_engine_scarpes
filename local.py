# local.py
import pandas as pd
import config


def exp_biz(df: pd.DataFrame) -> pd.DataFrame:
    biz = config.business_niche_modifier

    rows = []
    for base in df["query"]:
        for modifier in biz:
            rows.append(f"{modifier} {base}")

    return pd.DataFrame(rows, columns=["query"])


def exp_local(df: pd.DataFrame) -> pd.DataFrame:
    locs = config.locations

    rows = []
    for base in df["query"]:
        for loc in locs:
            rows.append(f"{loc} {base} ")

    return pd.DataFrame(rows, columns=["query"])

def expand_all_local():
    base = pd.read_csv("key.csv")  # must have column named 'query'
    local_expanded = pd.DataFrame()
    biz_expanded = exp_biz(base)
    print(biz_expanded)
    local_expanded = biz_expanded

    local_expanded.to_csv("local.csv", index=False)
    return local_expanded


if __name__ == "__main__":
    expand_all_local()
