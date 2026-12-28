# Interview and Viva Preparation — Web Scraping

## Project overview
This project collects publicly displayed quote text, author names, and tags from **Quotes to Scrape**, a website provided for scraping practice. It uses Python, Requests, BeautifulSoup, and pandas, then exports deduplicated records to CSV and JSON.

## Questions and answers

1. **What is web scraping?** It is the automated retrieval and extraction of information from web pages.
2. **Why did you choose Quotes to Scrape?** It is an educational practice website designed for learning scraping techniques.
3. **What does Requests do?** It sends HTTP requests and receives server responses.
4. **What is BeautifulSoup used for?** It parses HTML and lets the program select elements using CSS selectors.
5. **How are quote records identified?** Each quote card is selected with `div.quote`; quote text, author and tags are read from their corresponding elements.
6. **How does pagination work?** The scraper finds the `li.next a` link and resolves its relative URL with `urljoin`.
7. **Why use a timeout?** A timeout prevents a request from waiting indefinitely.
8. **Why include a delay?** It reduces request frequency and is more considerate to the target server.
9. **How are duplicates handled?** pandas removes duplicate rows based on the quote and author fields.
10. **Why export CSV and JSON?** CSV is convenient for spreadsheet analysis; JSON preserves structured records and is useful for other programs.
11. **How are errors handled?** Request exceptions stop the current scrape cleanly; missing quote cards also stop parsing.
12. **What tests are included?** Offline unit tests validate HTML parsing, page limits, export/deduplication and invalid arguments using sample HTML.
13. **What are the limitations?** The parser depends on the site's current HTML structure, and network availability can affect live scraping.
14. **How would you improve it?** Add structured logging, retry/backoff for transient errors, configurable output paths, and data-quality summaries.
15. **What is responsible scraping?** Respect site terms, robots guidance, rate limits and access controls. Never bypass authentication, CAPTCHAs or other restrictions.

## Honest project demonstration
The automated tests use local sample HTML and do not claim that a live scrape has been executed. Run the command in the README to collect current practice-site data when network access is available.
