import config
import pandas as pd
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from urlscraperrr import run_append
from list_cln import cln_list
from list_aster_exp import aster_exp
from list_bool_exp import bool_expand
from list_bool_exp_alum import expand_alum
from local import expand_all_local
from gpt_verification import url_verification

OUTPUT_DIR = Path("thread_outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

THREADS = 32

# ---------- TERM GENERATION ----------
def flesh_terms():
    cln_list()
    bool_expand()
    expand_all_local()
    return aster_exp()

# ---------- PIPELINE STAGES ----------
def ret_urls_chunk(terms, thread_id):
    rows = []
    for term in terms:
        df = run_append(query=term, results=100)
        rows.append(df)

    if not rows:
        return pd.DataFrame()

    df_all = pd.concat(rows, ignore_index=True)
    out = OUTPUT_DIR / f"search_results_{thread_id}.csv"
    df_all.to_csv(out, index=False)
    return df_all

def url_verify_chunk(df, thread_id):
    urls = df["url"].dropna().unique().tolist()
    valid = url_verification(urls)

    out = OUTPUT_DIR / f"verified_{thread_id}.csv"
    pd.DataFrame(valid).to_csv(out, index=False)
    return valid

def pull_emails_chunk(valid_list, thread_id):
    from pymail import email_retrieval
    emails = email_retrieval(valid_list)
    out = OUTPUT_DIR / f"emails_{thread_id}.csv"
    pd.DataFrame(emails).to_csv(out, index=False)
    return emails


# ---------- THREAD WORKER ----------
def pipeline_worker(terms, thread_id):
    print(f"[Thread {thread_id}] starting with {len(terms)} terms")
    df_urls = ret_urls_chunk(terms, thread_id)
    if df_urls.empty:
        return []

    valid = url_verify_chunk(df_urls, thread_id)
    if not valid:
        return []

    emails = pull_emails_chunk(valid, thread_id)
    print(f"[Thread {thread_id}] finished ({len(emails)} emails)")
    return emails

# ---------- UTIL ----------
def split_into_chunks(lst, n):
    return [lst[i::n] for i in range(n)]

# ---------- MAIN ----------
if __name__ == "__main__":
    flesh_terms()

    term_df = pd.read_csv("expanded.csv")
    terms = term_df["0"].dropna().tolist()

    chunks = split_into_chunks(terms, THREADS)

    all_emails = []

    with ThreadPoolExecutor(max_workers=THREADS) as executor:
        futures = {
            executor.submit(pipeline_worker, chunk, i): i
            for i, chunk in enumerate(chunks)
        }

        for future in as_completed(futures):
            result = future.result()
            if result:
                all_emails.extend(result)

    # Final aggregation
    final_df = pd.DataFrame(all_emails)
    final_df.to_csv("emails_all.csv", index=False)

    print(f"\nDONE — total emails: {len(final_df)}")
