import csv
import re
import pandas as pd
from typing import List

INPUT_CSV = "local.csv"

MULTISPACE = re.compile(r"\s+")


# ---------- FORMATTER ----------
def prep_format(term: str) -> str:
    """
    Normalizes spacing and strips junk without
    destroying parentheses or boolean structure.
    """
    term = term.strip()
    term = MULTISPACE.sub(" ", term)
    return term


# ---------- CSV READER ----------
def read_phrases_from_csv(path: str) -> List[str]:
    if not isinstance(path, (str, bytes)):
        raise TypeError(f"Expected file path string, got {type(path)}")

    phrases = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader, None)  # skip header
        for row in reader:
            if row and row[0].strip():
                phrases.append(row[0].strip())

    return phrases


# ---------- YOUR WILDCARD LOGIC ----------
def wildcard_permutations(phrases: List[str]) -> List[str]:
    results = []

    for phrase in phrases:
        phrase = phrase.strip()
        if not phrase:
            continue

        base = prep_format(phrase)

        base_patterns = [
            f"{base}",
            f"* {base}",
            f"{base} *",
            f"* {base} *",
        ]

        for pattern in base_patterns:
            results.append(f"\"{pattern}\"")

    return results


# ---------- MAIN ENTRY ----------
def aster_exp(input_csv: str = INPUT_CSV) -> List[str]:
    phrases = read_phrases_from_csv(input_csv)
    expanded = wildcard_permutations(phrases)

    # dedupe + stable order
    expanded = sorted(set(expanded))

    print(f"Wildcard-expanded {len(phrases)} → {len(expanded)} queries")
    expanded = pd.DataFrame(expanded)
    expanded.to_csv("expanded.csv")
    return expanded


# ---------- CLI ----------
if __name__ == "__main__":
    queries = aster_exp()
    for q in queries:
        print(q)
