# Name Card Website

A minimal Flask site that serves a single-page personal name card for Pavan Reddy, built on the "Identity" template by HTML5 UP.

## Features

- One route (`/`) rendering `templates/index.html` — name, role ("Software Developer"), and an avatar image.
- Social icon links (Twitter/X, Instagram, Facebook) using Font Awesome icons.
- Responsive, card-style layout with a full-page background image, styled from Sass sources compiled to CSS.
- Legacy-browser fallbacks included (IE8/IE9 stylesheets, `html5shiv.js`, `respond.min.js`, and a `<noscript>` stylesheet).

## Tech Stack

- Python 3 with [Flask](https://flask.palletsprojects.com/)
- HTML5 / CSS3 (Sass sources under `static/assets/sass/`)
- Font Awesome icon fonts
- A small inline script that clears the page's loading state

## Project Structure

```text
Name-Card Website/
├── working.py                  # Flask app: single "/" route, runs on port 8080
├── templates/
│   └── index.html              # The name-card page
└── static/
    ├── images/
    │   ├── bg.jpg              # Page background
    │   └── usage.png           # Avatar image shown on the card
    └── assets/
        ├── css/                # Compiled stylesheets (main.css, ie8.css, ie9.css, noscript.css, Font Awesome)
        ├── sass/               # Sass sources the CSS was compiled from
        ├── fonts/              # Font Awesome webfonts
        └── js/                 # Legacy IE shims (html5shiv, respond.js, PIE)
```

## Setup

```bash
pip install flask
```

## How to Run

```bash
cd "Name-Card Website"
python working.py
```

Then open <http://localhost:8080> in your browser.

## Notes

- The server runs with Flask's `debug=True` on port **8080** — convenient for local development, but debug mode should be turned off before any public deployment.
- The contact form in `index.html` is commented out; the live page is display-only, with no form handling or backend logic beyond serving the template.
- Template credit: "Identity" by [HTML5 UP](https://html5up.net/identity), as noted in the page title.
