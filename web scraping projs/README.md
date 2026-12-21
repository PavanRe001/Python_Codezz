# Web Scraping Projects

A collection of Python web-scraping exercises. It currently contains one project: scraping a "100 movies to watch" list into a text file.

## Features

- **`100 movies to watch start/`** — scrapes Empire magazine's top-100 movies list (via a fixed Internet Archive/Wayback Machine snapshot, so the page structure stays stable) and writes the titles to `movies.txt` in ascending rank order, `1) The Godfather` through `100) Stand By Me`.
- Demonstrates the core BeautifulSoup workflow: fetch with `requests`, parse with the `lxml` parser, select elements by tag + CSS class (`h3.title`), extract text, and reverse the list into rank order.

## Tech Stack

- Python 3
- [`requests`](https://pypi.org/project/requests/) for fetching pages
- [`beautifulsoup4`](https://pypi.org/project/beautifulsoup4/) + [`lxml`](https://pypi.org/project/lxml/) for HTML parsing

## Project Structure

```text
web scraping projs/
└── 100 movies to watch start/
    ├── main.py     # Scraper: fetch, parse, write movies.txt
    ├── movies.txt  # Generated ranked list (output)
    └── README.md   # Original project brief and source URL
```

## Setup

```bash
pip install requests beautifulsoup4 lxml
```

An internet connection is required to fetch the archived page.

## How to Run

```bash
cd "web scraping projs/100 movies to watch start"
python main.py
```

This regenerates `movies.txt` in that folder with the ranked titles.

## Notes

- The scraper deliberately targets the Wayback Machine snapshot rather than the live Empire page, whose markup changes over time and would break the `h3.title` selector.
- `movies.txt` is generated output — re-running the script overwrites it.
- When adding new scrapers, give each its own subfolder with a `main.py` and a short README, following the existing layout. Scrape responsibly: check the target site's terms/robots rules and avoid hammering servers with rapid requests.
