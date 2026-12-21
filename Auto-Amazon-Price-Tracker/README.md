# Auto Amazon Price Tracker

> A one-shot Python script that scrapes an Amazon product page and emails you when the price is at or below your target.

## Features

- Prompts for a product URL (press Enter to use the built-in default product) and a target price in ₹ (press Enter to default to ₹500 below the current price)
- Fetches the page with `requests` using a randomly chosen browser User-Agent and a short randomised delay
- Parses the product title and whole-rupee price with BeautifulSoup (`productTitle` / `a-price-whole` elements)
- Sends a price-alert email over Gmail SMTP (`smtp.gmail.com:587`, STARTTLS) when the current price is at or below the target; otherwise prints that the price is still above target
- Handles rate-limit / blocked responses (HTTP 429/503, or a page with no title/price) with a plain "Too many requests" message instead of crashing

## Tech Stack

- Python 3
- `requests`, `beautifulsoup4`, `python-dotenv`
- Standard library: `smtplib`, `os`, `time`, `random`

## Project Structure

```text
Auto-Amazon-Price-Tracker/
├── main_.py      # Entry point — scrape, compare, and email
├── Readme.md     # Original .env setup notes
└── .env          # Your mail credentials (create locally; never commit)
```

## Setup

```bash
pip install requests beautifulsoup4 python-dotenv
```

Create a `.env` file in this folder:

```dotenv
EMAIL=you@example.com        # Gmail address used to log in and send from
SENDER=recipient@example.com # Address the alert is sent to
PASSWORD=your-google-app-password
```

`PASSWORD` must be a [Google App Password](https://myaccount.google.com/apppasswords), not your normal Gmail password.

## How to Run

```bash
python main_.py
```

Then answer the two prompts (product URL and expected price), or press Enter at each to accept the defaults. The script prints the product title, current price, and expected price, and emails the alert if the target is met.

## Notes

- **One check per run:** the script checks the price once and exits — it does not loop or schedule itself. Run it manually, or wrap it in cron / Task Scheduler for periodic checks.
- **Scraping is fragile:** Amazon frequently serves CAPTCHAs or blocks automated requests, and the script depends on Amazon's current HTML class names. A "Too many requests" result usually means the request was blocked, not that the price is unavailable.
- **Security:** keep `.env` out of version control. If real credentials were ever committed, rotate the App Password.
- Prices are parsed as whole rupees (paise are stripped), so comparisons are approximate to the nearest rupee.
