"""Offline tests for parsing and exporting; no network access is required."""
import json
import tempfile
import unittest
from pathlib import Path
from src.scrape_quotes import export_records, parse_quotes, scrape

SAMPLE_HTML = """<html><body>
<div class="quote"><span class="text">“Learning is a treasure.”</span><small class="author">A. Example</small><a class="tag">learning</a><a class="tag">life</a></div>
<div class="quote"><span class="text">“A second quote.”</span><small class="author">B. Example</small></div>
</body></html>"""

class FakeResponse:
    text = SAMPLE_HTML
    def raise_for_status(self):
        return None

class FakeSession:
    def __init__(self):
        self.headers = {}
        self.calls = []
    def get(self, url, timeout):
        self.calls.append((url, timeout))
        return FakeResponse()

class ScraperTests(unittest.TestCase):
    def test_parse_extracts_fields(self):
        records = parse_quotes(SAMPLE_HTML, "https://example.test/page")
        self.assertEqual(len(records), 2)
        self.assertEqual(records[0]["author"], "A. Example")
        self.assertEqual(records[0]["tags"], "learning|life")
        self.assertEqual(records[0]["source_page"], "https://example.test/page")

    def test_scrape_obeys_page_limit(self):
        session = FakeSession()
        self.assertEqual(len(scrape(max_pages=1, delay=0, session=session)), 2)
        self.assertEqual(len(session.calls), 1)

    def test_export_deduplicates_and_writes_files(self):
        records = parse_quotes(SAMPLE_HTML, "https://example.test")
        records.append(records[0].copy())
        with tempfile.TemporaryDirectory() as directory:
            csv_path, json_path = export_records(records, Path(directory))
            self.assertTrue(csv_path.exists())
            self.assertEqual(len(json.loads(json_path.read_text(encoding="utf-8"))), 2)

    def test_invalid_page_limit(self):
        with self.assertRaises(ValueError):
            scrape(max_pages=0, delay=0, session=FakeSession())

if __name__ == "__main__":
    unittest.main()
