import pandas as pd
from itertools import product
from typing import List

INPUT_CSV = "keyphrases.csv"   # input CSV for base phrases
ALUM_CSV = "alum.csv"          # input CSV for group terms

COLUMN_NAME = "keyphrase"     # column in keyphrases.csv
ALUM_NAME = "group"           # column in alum.csv


def read_column(csv_path: str, column: str) -> List[str]:
    df = pd.read_csv(csv_path)
    return (
        df[column]
        .dropna()
        .astype(str)
        .str.strip()
        .tolist()
    )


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


def expand_alum():
    keyphrases = read_column(INPUT_CSV, COLUMN_NAME)
    groups = read_column(ALUM_CSV, ALUM_NAME)

    expanded_queries = expand_keyphrases(keyphrases)

    final_queries = []
    for group in groups:
        for query in expanded_queries:
            final_queries.append(f"{group} AND {query}")

    df_out = pd.DataFrame({"query": final_queries})
    df_out.to_csv("key_alum.csv", index=False)

    for q in final_queries:
        print(q)

    print(f"\nTotal queries generated: {len(final_queries)}")


if __name__ == "__main__":
    expand_alum()
