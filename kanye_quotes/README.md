# Kanye Quotes

A Tkinter desktop app that fetches a random Kanye West quote from the [kanye.rest](https://api.kanye.rest/) API and displays it over a background image.

## Features

- Click the Kanye image button to fetch a fresh random quote (`GET https://api.kanye.rest/`) and render it on the canvas.
- Quote text is drawn over `background.png` in bold white Arial, wrapped to the canvas width.
- No API key required.

## Tech Stack

- Python 3
- Tkinter (standard library GUI)
- [`requests`](https://pypi.org/project/requests/) for the API call

## Project Structure

```text
kanye_quotes/
├── main.py            # Original app: window, canvas, quote fetching
├── main_optimized.py  # Optimized variant (see Notes)
├── background.png     # Canvas background image
└── kanye.png          # Image used for the fetch button
```

## Setup

```bash
pip install requests
```

A display and an internet connection are required. On Linux you may also need the system Tk package (e.g. `python3-tk`). Run from inside the folder so the PNG assets are found by their relative paths.

## How to Run

```bash
cd kanye_quotes
python main.py
```

## Notes

- `main_optimized.py` is a drop-in improved version of the same app: it reuses a `requests.Session` (connection pooling), sets a 5-second timeout so the UI never hangs indefinitely, and shows a friendly "check your connection" message instead of crashing on a network error. Run it the same way: `python main_optimized.py`.
- The original `main.py` has no timeout or error handling, so a failed request will raise an exception.
