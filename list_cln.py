import re
import csv
import config

terms = config.broad_init_terms
OUTPUT_CSV = "keyphrases.csv"

RULE_506_PATTERN = re.compile(r"506\([bc]\)", re.IGNORECASE)
REMOVE_QUOTES_ASTERISKS = re.compile(r'["\'*]')
REMOVE_OTHER_PUNCTUATION = re.compile(r"[^a-zA-Z0-9\s()]")
MULTISPACE = re.compile(r"\s+")


def normalize_term(term: str) -> str:
    term = term.strip()
    term = REMOVE_QUOTES_ASTERISKS.sub(" ", term)
    term = REMOVE_OTHER_PUNCTUATION.sub(" ", term)

    # remove stray parentheses except 506(b)/(c)
    term = re.sub(
        r"\((?![bc]\))|(?<!506)\([bc]\)",
        " ",
        term,
        flags=re.IGNORECASE
    )

    term = MULTISPACE.sub(" ", term).strip()
    return term


def cln_list():
    keyphrases = sorted({
        normalize_term(term)
        for term in terms
        if normalize_term(term)
    })

    with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["keyphrase"])
        for phrase in keyphrases:
            writer.writerow([phrase])

    print(keyphrases)
    print(f"Wrote {len(keyphrases)} unique keyphrases to {OUTPUT_CSV}")


if __name__ == "__main__":
    cln_list()
