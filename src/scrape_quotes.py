"""Polite scraper for the Quotes to Scrape educational practice website."""
from pathlib import Path
import argparse
import json
import time

import pandas as pd
import requests
from bs4 import BeautifulSoup
from requests.exceptions import RequestException

ROOT = Path(__file__).resolve().parents[1]
BASE_URL = "https://quotes.toscrape.com/"
HEADERS = {"User-Agent": "EducationalPortfolioScraper/1.0 (learning project)"}


def parse_quotes(html: str, source_url: str) -> list[dict]:
    """Extract quote, author, tags and source URL from one HTML page."""
    soup = BeautifulSoup(html, "html.parser")
    records = []
    for card in soup.select("div.quote"):
        quote = card.select_one("span.text")
        author = card.select_one("small.author")
        if quote is None or author is None:
            continue
        tags = [tag.get_text(strip=True) for tag in card.select("a.tag")]
        records.append({
            "quote": quote.get_text(" ", strip=True),
            "author": author.get_text(" ", strip=True),
            "tags": "|".join(tags),
            "source_page": source_url,
        })
    return records


def scrape(max_pages: int = 5, delay: float = 1.0, session=None) -> list[dict]:
    """Collect records over at most max_pages, with a delay between requests."""
    if max_pages < 1:
        raise ValueError("max_pages must be at least 1")
    if delay < 0:
        raise ValueError("delay cannot be negative")

    client = session or requests.Session()
    client.headers.update(HEADERS)
    url = BASE_URL
    records = []

    for page_index in range(max_pages):
        try:
            response = client.get(url, timeout=15)
            response.raise_for_status()
        except RequestException as exc:
            print(f"Stopping after request error: {exc}")
            break

        page_records = parse_quotes(response.text, url)
        if not page_records:
            print(f"No quote cards found at {url}; stopping.")
            break
        records.extend(page_records)

        soup = BeautifulSoup(response.text, "html.parser")
        next_link = soup.select_one("li.next a")
        if not next_link or page_index == max_pages - 1:
            break
        next_url = next_link.get("href")
        if not next_url:
            break
        url = requests.compat.urljoin(url, next_url)
        if delay:
            time.sleep(delay)

    return records


def export_records(records: list[dict], output_dir: Path) -> tuple[Path, Path]:
    """Deduplicate records and export CSV and JSON."""
    if not records:
        raise ValueError("No records to export")
    output_dir.mkdir(parents=True, exist_ok=True)
    frame = pd.DataFrame(records).drop_duplicates(subset=["quote", "author"])
    csv_path = output_dir / "quotes.csv"
    json_path = output_dir / "quotes.json"
    frame.to_csv(csv_path, index=False, encoding="utf-8")
    json_path.write_text(
        json.dumps(frame.to_dict(orient="records"), ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return csv_path, json_path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pages", type=int, default=5, help="Maximum pages to request")
    parser.add_argument("--delay", type=float, default=1.0, help="Delay between requests in seconds")
    args = parser.parse_args()
    if args.pages < 1:
        parser.error("--pages must be at least 1")
    if args.delay < 0:
        parser.error("--delay cannot be negative")

    records = scrape(args.pages, args.delay)
    if not records:
        raise SystemExit("No records collected. Check connectivity and the target site's current markup.")
    csv_path, json_path = export_records(records, ROOT / "outputs")
    unique_count = len(pd.read_csv(csv_path))
    print(f"Exported {unique_count} unique quotes to {csv_path} and {json_path}")


if __name__ == "__main__":
    main()
