# Identity Templating with Flask

> A minimal Flask app that serves a single identity-card style personal page — name, role, avatar, and social links — from a Jinja template with static assets.

The page is based on the "Identity" template by HTML5 UP, personalised with the author's name, photo, and social profiles.

## Features

- Single route (`/`) rendering `templates/index.html`
- Identity-card layout: avatar image, name, job title, and icon links to social profiles
- Fully static styling: compiled CSS (with Sass sources included), Font Awesome icons/fonts, background and avatar images
- Legacy-browser fallbacks (IE8/IE9 stylesheets, html5shiv/respond.js) and a `<noscript>` stylesheet

## Tech Stack

- Python 3, Flask, Jinja2
- HTML/CSS (Sass sources in `static/assets/sass/`), Font Awesome
- No database, no JavaScript framework, no build step

## Project Structure

```text
Identity-Templating using Flask/
├── working.py                  # Entry point — Flask app, route / (port 8080)
├── templates/
│   └── index.html              # The identity-card page
└── static/
    ├── images/
    │   ├── bg.jpg              # Page background
    │   └── usage.png           # Avatar image
    └── assets/
        ├── css/                # main.css (+ ie8/ie9/noscript, Font Awesome)
        ├── fonts/              # Font Awesome webfonts
        ├── js/                 # html5shiv.js, respond.min.js, PIE.htc
        └── sass/               # Sass sources for the CSS
```

## Setup

```bash
pip install flask
```

## How to Run

```bash
python working.py
# Open http://localhost:8080
```

## Notes

- To personalise the page, edit `templates/index.html` (name, title, social links) and replace `static/images/usage.png` / `bg.jpg`. The contact form in the original template is present but commented out.
- Asset paths in the template are relative (`static/...`), which works because the page is served from `/`.
- The app runs with Flask's `debug=True` development server; use a production WSGI server (or static hosting — the page needs no backend) to deploy.
- Template design: "Identity" by [HTML5 UP](https://html5up.net/identity), used under its CCA 3.0 licence — keep the attribution in the footer.
