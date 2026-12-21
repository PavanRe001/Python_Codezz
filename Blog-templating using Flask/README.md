# Blog Templating with Flask

> A Flask blog that fetches posts from a JSON API and renders them with Jinja templates — home, about, contact, and individual post pages.

This folder contains two iterations of the same project. **`New Version/` is the current app** (styled, multi-page); `Old Version/` is the earlier minimal version, kept for reference.

## Features

**New Version**

- Home page (`/`) listing blog posts fetched as JSON from an npoint.io endpoint
- Individual post pages at `/post/<id>`, rendered from the same fetched data
- Static About (`/about`) and Contact (`/contact`) pages, with the current year injected into templates
- Shared header/footer templates and a Bootstrap-based theme (Clean Blog style) with local CSS, JS, favicon, and header images

**Old Version**

- Minimal two-route app: home (`/`) and post detail (`/blogs/<id>`), fetching posts from its own npoint.io endpoint on each request

## Tech Stack

- Python 3, Flask, Jinja2
- `requests` (fetching post JSON)
- HTML/CSS/JavaScript, Bootstrap theme assets

## Project Structure

```text
Blog-templating using Flask/
├── New Version/            # Current app
│   ├── main.py             # Routes: /, /about, /post/<id>, /contact (port 8080)
│   ├── templates/
│   │   ├── index.html      # Post listing
│   │   ├── post.html       # Single post
│   │   ├── about.html
│   │   ├── contact.html
│   │   ├── header.html     # Shared header/nav
│   │   └── footer.html     # Shared footer
│   └── static/
│       ├── css/styles.css
│       ├── js/scripts.js
│       └── assets/         # favicon.ico and img/ header photos
└── Old Version/            # Earlier minimal version (reference)
    ├── main.py             # Routes: /, /blogs/<id> (port 8080)
    ├── post.py             # Placeholder Post class (unused)
    ├── templates/          # index.html, post.html
    └── static/css/styles.css
```

## Setup

```bash
pip install flask requests
```

No API key is required; posts come from a public JSON endpoint configured in `main.py`. An internet connection is needed at startup (New Version) / per request (Old Version).

## How to Run

```bash
cd "New Version"
python main.py
# Open http://localhost:8080
```

To run the old version instead:

```bash
cd "Old Version"
python main.py
# Open http://localhost:8080
```

## Notes

- In the New Version, posts are fetched **once at startup**, so new posts only appear after a restart, and the app will fail to start if the JSON endpoint is unreachable.
- The Contact page is a front-end form only — there is no backend handler, so submissions are not delivered anywhere.
- Both versions run with Flask's `debug=True` development server; do not use it in production.
- To use your own posts, point the `requests.get(...)` URL in `main.py` at your own JSON endpoint returning a list of posts with `id`, `title`, `subtitle`, `author`, `date`, `body`, and `image_url` fields.
