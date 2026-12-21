# Cookie Clicker Automation

> A Selenium bot that plays the [Cookie Clicker](https://ozh.github.io/cookieclicker/) web game for five minutes — clicking the big cookie and automatically buying the most expensive upgrade it can afford.

## Features

- Opens Cookie Clicker in Chrome and dismisses the language-selection screen (selects English)
- Clicks the big cookie continuously in a tight loop
- Every 5 seconds, checks the store and buys the most expensive currently affordable (`enabled`) product
- Runs for 5 minutes, then prints the final cookie count
- Leaves the browser open when finished (`detach` option), so you can keep playing from where the bot left off

## Tech Stack

- Python 3
- Selenium WebDriver (Chrome)
- Standard library: `time`

## Project Structure

```text
Cookie Clicker/
└── Cookie-Clicker.py   # Entry point — the entire bot
```

## Setup

```bash
pip install selenium
```

Google Chrome must be installed; Selenium (4.10+) manages the matching ChromeDriver automatically. An internet connection is required to load the game.

## How to Run

```bash
python Cookie-Clicker.py
```

A Chrome window opens, the bot selects English, and play begins. After ~5 minutes it prints the final result (e.g. `Final result: 1,234 cookies`) and exits, leaving the browser window open.

## Notes

- The bot depends on the game's current DOM element IDs/classes; a game update can break it.
- Progress is not saved by the script — it relies on whatever the game itself stores in the browser profile, and a fresh Selenium profile starts a new game each run.
- Timing is fixed in code: purchase checks every 5 seconds, total runtime 5 minutes. Edit `wait_time` / `five_min` in `Cookie-Clicker.py` to change them.
- Automating a game may violate its terms of use; this is a learning project — run it against your own session only.
