from ddgs import DDGS
import bingscraper as bs
import pandas as pd
import base64
import urllib.parse
import io
import contextlib
import re


def scr_ddg(query: str, num_results: int) -> pd.DataFrame:
    with DDGS() as ddgs:
        results = ddgs.text(query=query, max_results=num_results)

    urls = [r.get("href") for r in results if r.get("href")]

    return pd.DataFrame(
        [{"url": u, "search_term": query, "source": "duckduckgo"} for u in urls]
    )


def decode_bing_url(url: str) -> str | None:
    if "bing.com/ck/a" not in url:
        return url

    parsed = urllib.parse.urlparse(url)
    qs = urllib.parse.parse_qs(parsed.query)

    if "u" not in qs:
        return None

    try:
        encoded = qs["u"][0]
        decoded = base64.urlsafe_b64decode(encoded + "===").decode("utf-8")
        return decoded
    except Exception:
        return None


def scr_bng(query: str, num_results: int) -> pd.DataFrame:
    buffer = io.StringIO()

    with contextlib.redirect_stdout(buffer):
        bs.scrape(query).text()

    output = buffer.getvalue()
    raw_urls = re.findall(r"https?://[^\s]+", output)

    clean_urls = []
    for u in raw_urls:
        decoded = decode_bing_url(u)
        if decoded and not decoded.startswith("https://www.bing.com"):
            clean_urls.append(decoded)

    clean_urls = list(dict.fromkeys(clean_urls))[:num_results]

    return pd.DataFrame(
        [{"url": u, "search_term": query, "source": "bing"} for u in clean_urls]
    )


def run_append(query, results: int) -> pd.DataFrame:
    g = pd.DataFrame(columns=["url", "search_term", "source"])

    # normalize query → iterable[str]
    if query is None:
        return g

    if isinstance(query, str):
        queries = [query]

    elif isinstance(query, (list, tuple, set)):
        queries = [q for q in query if isinstance(q, str) and q.strip()]

    else:
        # coerce anything else (int, float, numpy scalar, etc.)
        q = str(query).strip()
        queries = [q] if q else []

    for each in queries:ddgs
        print(each)
        try:
            a = scr_ddg(query=each, num_results=results)
            #b = scr_bng(query=each, num_results=results)
            g = pd.concat([g, a], ignore_index=True)
        except Exception as e:
            print(f"[SKIP] {each} → {e}")

    return g


if __name__ == "__main__":
    query = "private equity firm"
    results = 50

    df = run_append(query, results)
    print(df)
