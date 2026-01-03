import pandas as pd
from pymailscraper import EmailScraper
from pathlib import Path

INPUT_CSV = Path("search_results.csv")
OUTPUT_EMAILS = Path("email_list.csv")
SCRAPER_TMP = Path("_pymailscraper_internal_ignore.csv")

BLOCKED_SUBSTRINGS = ["familyoffice.com","facebook.com","webmd.com","pymnts.com", "cfachicago.org",
    "fiercehealthcare.com","merchmanuals.com","lung.org","hopkinsmedicine.org",
    "health.harvard.edu","twitter.com","x.com","youtube.com","wikipedia.org",
    "instagram.com","reddit.com","jpmorgan.com","feedspot.com","jw.org",
    "a2zstartup.com","investopedia.com","dubaiangelinvestors.me","invstor.com","investor.com",
    "usaangelinvestors.com","investors-trust.com","clevelandclinic.org",
    "medium.com","startups.com","entrepreneur.com","nerdwallet.com","wix.com","justia.com","reddit.com",
    "indeed.com","forbes.com","wallstreetmojo.com","feedough.com","gs.com","dnb.com","uillinois.edu","sec.gov",
    "citi.com","citibank.com","bankofamerica.com","chase.com","investing.com","usbank.com","cnbc.com","indiatimes.com",
    "investors.com","thebalancemoney.com","play.google.com","google.com","support.google.com","algotrading101.com",
    "wellsfargo.com","ubs.com","academia.edu","usnews.com","financialpost.com",""
    "nasdaq.com","tracxn.com","eqvista.com","news.google.com", "apple.com", "vanguard.com",
    "support.google.com","dictionary.cambridge.org","merriam-webster.com", "comply.com"
    "cornell.edu","bing.com","raymondjames.com","fidelity.com","blogmaverick.com","moneyforums.com","harborfreight.com",
    "axial.net","corient.com","iqeq.com","vistra.com","gulfnews.com","adviserinfo.sec.gov","carta.com","medlineplus.org",
    "nbcchicago.com","financestrategists.com","scam-detector.com","youtube.com",''""
    "morgan-stanley.com","morganstanley.com","familyofficehub.io",'fortune.com'
    "familyoffices.com","productmarketfit.tech", "fool.com","framexec.com",
    "@fuelwebmarketing.com","goldminemedia.co.uk", "bussinessteup.com","my-domain.com",
    "@2x.png", "@2x.webp","@2x.jpg", "@2x.jpeg", ".png",".pdf",".webp",".jpeg",".jpg","@domain.com",
    "cmegroup.com", "cmegroup", ".gov", "privacy@","bankrate.com","ag.state.nv.us","ag.nv.gov",
    "brittanica.com","irs.gov","sentry.wixpress.com", "scotiabank.com", "bmo.com", "barclays.com", "baml.com",
    "futurenet.com", "deverda.gov","deverda.org", "pnc.com", "xhamster.com","jpmorgancom,",'bing.com',""
    "smallbusinesscoach.org","investmentnews.ocm","finra.org","adviserinfo.sec.gov","apple.com","vanguard.com","goatfundedtrader.com",
    "robinhood.com","wikipedia.org","bankrate.com","schwab.com","expertise.com","am-bank.bank","fool.com","skadden.com","youtube.com",
    "folk.app","behance.net","mystaffhq.com","collinsdictionary.com","dictionary.com","vocabulary.com","smartasset.com","wallstreetoasis.com",
    "thenest.com","tiktok.com","clutch.co","ecomswap.io","inven.ai","mayoclinic.org","resurgentindia.com","cambridge.org","reddit.com","collegeconfidential.com",
    "sna.edu.vn","weforum.org","answers.com","usnews.com","insurancebusinessmag.com","interactivebrokers.com",
    "answers.com","gurufocus.com","zhihu.com","styleforum.net","wellsfargoadvisors.com","morganstanleypwm.com",
    "ibkr.com","springer.com","geo.hu-berlin.de","njtech.edu.cn","pku.edu.cn","st.econ.tu.ac.th","econ.tu.ac.th",
    "fep.up.pt","iimk.ac.in","uib.es","nd.edu","keg.lu.se","mail.ru","nidi.nl","sentry.io","DigitalRecommendationsService.prod.NAAmazon",
    "ConfigurableRecsService.prod.NAECP","hayes-it.com","getsquire.com","familyoffices.com","e-c.agency",
    "cafedelabourse.com","meltwater.com","scoop.it","item.Email","sentry.wixpress.com","sentry-next.wixpress.com",
    "sentry.io","sentry.io","wu.ac.at","hawaii.edu","yonsei.ac.kr","swjtu.edu.cn","163.com","iimk.ac.in",
    "ces.uc.pt","fep.up.pt","econ.tu.ac.th","torontomu.ca","pepperdine.edu","geo.hu-berlin.de","springer.com",
    "clemson.edu","g.clemson.edu","msstate.edu","fiu.edu","wofford.edu","montclair.edu","springernature.com",
    "BE.gb","company.com","nokia.com","MyCapital.com","bank.com"
]

BLOCKED_EXTS = ["o.wo","a.cM","FhJ.aS","1Q.ZJ","BE.gb", "G.hNf","Wv.Zv","u.Hvn","l.Od","B.HDR","c.On",
                ".gif","2x.gif","2x.png","Xyd.Nq","3rank.com","smartroom.com","investingintheweb.com","3x.png",
                ".png", ".jpg", ".jpeg", ".webp", ".gov", ".pdf","@domain.com","my-domain.com",".email","2x.png","3x.png",
                "wixpress.com","essec.edu","antidox.fr","x.png","2x-2.png","2x-1.png","3x.svg","2x.svg","1x.svg",".svg"
                "2x-rgb.svg","domain.com","4x.png",""
    ]


def email_retrieval():

    if not INPUT_CSV.exists():
        raise FileNotFoundError("search_results.csv not found")

    # Read URLs
    urls = pd.read_csv(INPUT_CSV)
    print("urls as", urls)
    urls = urls[urls["url"].notna()]
    urls = urls[urls["url"].apply(lambda x: isinstance(x, str))]
    urls = urls[urls["url"].str.startswith(("http://", "https://"))]

    # Drop blocked domains
    for blocked in BLOCKED_SUBSTRINGS:
        urls = urls.drop(
            urls[urls["url"].str.contains(blocked, case=False, na=False)].index
        )

    # Drop blocked extensions
    for blocked in BLOCKED_EXTS:
        urls = urls.drop(
            urls[urls["url"].str.endswith(blocked)].index
        )

    urls = urls.drop_duplicates(subset="url")
    print("cln urls as", urls)
    print(f"[INFO] Crawling {len(urls)} URLs")

    if not OUTPUT_EMAILS.exists():
        pd.DataFrame(columns=["url", "email"]).to_csv(OUTPUT_EMAILS, index=False)

    scraper = EmailScraper(
        output_file=str(SCRAPER_TMP),
        max_depth=500,
        max_pages=100,
        throttle=0.00001,
        auto_throttle=True)

    for i, url in urls["url"].items():
        try:
            print(f"[{i}] Crawling → {url}")

            if SCRAPER_TMP.exists():
                SCRAPER_TMP.unlink()

            scraper.run([url])

            if not SCRAPER_TMP.exists():
                print(f"[{i}] No output file created")
                continue

            scraped = pd.read_csv(SCRAPER_TMP)

            if scraped.empty:
                print(f"[{i}] No emails found")
                continue

            scraped.columns = [c.lower() for c in scraped.columns]

            if "email" not in scraped.columns:
                print(f"[{i}] No email column returned")
                continue

            result = pd.DataFrame({
                "url": url,
                "email": scraped["email"].dropna().unique()
            })

            print(f"[{i}] Emails found:")
            for e in result["email"]:
                print(f"    - {e}")

            # Append (never overwrite)
            result.to_csv(
                OUTPUT_EMAILS,
                mode="a",
                header=False,
                index=False
            )

            print(f"[{i}] Saved {len(result)} emails\n")

        except Exception as e:
            print(f"[{i}] ERROR → {url} | {e}")
            continue

    print("[DONE] Scraping complete")

if __name__ == "__main__":
    email_retrieval()
