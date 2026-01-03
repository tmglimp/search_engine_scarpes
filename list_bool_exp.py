import pandas as pd
from itertools import product
from typing import List

INPUT_CSV = "keyphrases.csv"   # input CSV
COLUMN_NAME = "keyphrase"     # header column containing phrases


def read_keyphrases(csv_path: str) -> List[str]:
    df = pd.read_csv(csv_path)

    # Drop NaNs, strip whitespace
    phrases = (
        df[COLUMN_NAME]
        .dropna()
        .astype(str)
        .str.strip()
        .tolist()
    )

    return phrases


def tokenize_phrase(phrase: str) -> List[List[str]]:
    tokens = phrase.split()
    return [tokens[:i] for i in range(1, len(tokens) + 1)]


def boolean_expand_row(tokens: List[str]) -> List[str]:
    if len(tokens) == 1:
        return [tokens[0]]

    operators = ["AND", "OR"]
    results = []

    for ops in product(operators, repeat=len(tokens) - 1):
        expr = tokens[0]
        for op, token in zip(ops, tokens[1:]):
            expr = f"{expr} {op} {token}"
        results.append(expr)

    return results


def expand_keyphrases(phrases: List[str]) -> List[str]:
    expanded = []

    for phrase in phrases:
        for token_row in tokenize_phrase(phrase):
            expanded.extend(boolean_expand_row(token_row))

    # Deduplicate while preserving order
    seen = set()
    output = []
    for q in expanded:
        if q not in seen:
            seen.add(q)
            output.append(q)

    return output


def bool_expand():
    keyphrases = read_keyphrases(INPUT_CSV)
    expanded_queries = expand_keyphrases(keyphrases)

    df_out = pd.DataFrame({"query": expanded_queries})
    df_out.to_csv("key.csv", index=False)

    for q in expanded_queries:
        print(q)

    print(f"\nTotal Boolean-expanded queries: {len(expanded_queries)}")


if __name__ == "__main__":
    bool_expand()
