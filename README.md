# Web Scraping — Quotes to Scrape

A beginner-friendly, polite web-scraping project that collects quote text, authors, and tags from the public practice website Quotes to Scrape and exports the results to CSV and JSON.

## Target
https://quotes.toscrape.com/ — a website explicitly intended for scraping practice.

## Features
- Uses requests with a descriptive User-Agent and timeout.
- Parses pages with BeautifulSoup.
- Follows pagination while respecting a configurable page limit.
- Handles HTTP and parsing errors.
- Removes duplicate records and exports CSV/JSON.

## Run
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/scrape_quotes.py --pages 5
```

Files are saved under `outputs/`. Use a small page limit, avoid repeated rapid requests, and review the target site's terms and robots guidance before scraping any other website.

## Structure
```
src/scrape_quotes.py
outputs/                 # generated CSV and JSON
requirements.txt
README.md
```

## Responsible scraping
This is a learning example for a designated practice site. Do not use it to bypass authentication, CAPTCHAs, access controls, or rate limits, and do not collect personal or sensitive information.

## Notebook and interview preparation
- **Jupyter notebook:** `notebooks/01_web_scraping.ipynb`
- **Interview / viva questions:** `docs/INTERVIEW_QA.md`
