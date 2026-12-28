"""Scrape quote text, authors, and tags from the Quotes to Scrape practice site."""
from pathlib import Path
import argparse, json, time
import requests
import pandas as pd
from bs4 import BeautifulSoup
from requests.exceptions import RequestException

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://quotes.toscrape.com/"
HEADERS = {"User-Agent": "EducationalPortfolioScraper/1.0 (learning project)"}

def scrape(max_pages: int, delay: float = 1.0):
    session = requests.Session()
    session.headers.update(HEADERS)
    url = BASE
    records = []
    for page in range(max_pages):
        try:
            response = session.get(url, timeout=15)
            response.raise_for_status()
        except RequestException as exc:
            print(f"Stopping after request error: {exc}")
            break
        soup = BeautifulSoup(response.text, "html.parser")
        cards = soup.select("div.quote")
        if not cards:
            print(f"No quote cards found at {url}; stopping.")
            break
        for card in cards:
            quote = card.select_one("span.text")
            author = card.select_one("small.author")
            tags = [tag.get_text(strip=True) for tag in card.select("a.tag")]
            if quote and author:
                records.append({
                    "quote": quote.get_text(strip=True),
                    "author": author.get_text(strip=True),
                    "tags": "|".join(tags),
                    "source_page": url
                })
        next_link = soup.select_one("li.next a")
        if not next_link:
            break
        url = requests.compat.urljoin(url, next_link.get("href", ""))
        time.sleep(max(delay, 0.5))

    return records

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pages", type=int, default=5)
    parser.add_argument("--delay", type=float, default=1.0)
    args = parser.parse_args()
    if args.pages < 1:
        parser.error("--pages must be at least 1")
    records = scrape(args.pages, args.delay)
    if not records:
        raise SystemExit("No records collected. Check connectivity or the target site's current markup.")
    df = pd.DataFrame(records).drop_duplicates(subset=["quote", "author"])
    out = ROOT / "outputs"
    out.mkdir(exist_ok=True)
    df.to_csv(out / "quotes.csv", index=False, encoding="utf-8")
    (out / "quotes.json").write_text(json.dumps(df.to_dict(orient="records"), ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Collected {len(df)} unique quotes. Files saved to {out}")

if __name__ == "__main__":
    main()
