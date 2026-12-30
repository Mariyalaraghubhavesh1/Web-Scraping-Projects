# Web Scraping Projects — Quotes to Scrape

[![Python project checks](https://github.com/Mariyalaraghubhavesh1/Web-Scraping-Projects/actions/workflows/python-checks.yml/badge.svg)](https://github.com/Mariyalaraghubhavesh1/Web-Scraping-Projects/actions/workflows/python-checks.yml) · [Scraper source](src/scrape_quotes.py) · [Notebook](notebooks/01_web_scraping.ipynb) · [Tests](tests/test_scraper.py) · [Interview Q&A](docs/INTERVIEW_QA.md) · [MIT License](LICENSE)

A reproducible Python web-scraping portfolio project that extracts quote text, author names, and tags from [Quotes to Scrape](https://quotes.toscrape.com/), an educational practice website. The workflow demonstrates HTTP requests, HTML parsing, pagination, data cleaning, and CSV/JSON export.

**Author:** Mariyala Raghubhavesh  
**Focus:** Python · Web Scraping · Data Collection · Data Cleaning

## Project objectives

- Retrieve structured content from a public practice website.
- Parse HTML using CSS selectors with BeautifulSoup.
- Follow pagination with a configurable page limit.
- Handle request errors and missing page content.
- Deduplicate records and export reusable datasets.
- Validate parsing and export behavior with offline unit tests.

## Technology stack

Python 3.10+, Requests, BeautifulSoup4, pandas, unittest, and GitHub Actions.

## Repository structure

```text
Web-Scraping-Projects/
├── .github/workflows/python-checks.yml
├── docs/INTERVIEW_QA.md
├── notebooks/01_web_scraping.ipynb
├── screenshots/README.md
├── src/scrape_quotes.py
├── tests/test_scraper.py
├── LICENSE
├── README.md
└── requirements.txt
```

## Run locally

```bash
git clone https://github.com/Mariyalaraghubhavesh1/Web-Scraping-Projects.git
cd Web-Scraping-Projects
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/scrape_quotes.py --pages 5 --delay 1.0
```

The command creates `outputs/quotes.csv` and `outputs/quotes.json`. Keep page limits modest and avoid rapid repeated requests.

## Automated tests

```bash
python -m unittest discover -s tests -v
```

GitHub Actions runs source compilation, offline unit tests, and notebook JSON validation on pushes and pull requests.

## Notebook

Open [the notebook in Google Colab](https://colab.research.google.com/github/Mariyalaraghubhavesh1/Web-Scraping-Projects/blob/main/notebooks/01_web_scraping.ipynb).

## Responsible use and limitations

This example targets a designated scraping practice site. Review terms and robots guidance before scraping other sites. Do not bypass authentication, CAPTCHAs, access controls, or rate limits, and do not collect personal or sensitive information. The parser relies on the site's HTML structure, which may change.

**Validation note:** Automated tests use local sample HTML and do not claim a successful live scrape or fabricated dataset statistics. Live output is produced only when the command is run with network access.

## Screenshots

See [screenshot capture instructions](screenshots/README.md). Capture actual output from a live run; do not substitute mock data.

## Portfolio overview

Explore the Data Science projects in the [central project index](https://github.com/Mariyalaraghubhavesh1/Exploratory-Data-Analysis/blob/main/PORTFOLIO.md).

## License

Distributed under the [MIT License](LICENSE).
