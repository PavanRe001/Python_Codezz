# Coffee & Wifi — Static Site

A static HTML export of the Coffee & Wifi cafe-finder site: a landing page, a table of 15 Bangalore cafes rated for coffee, wifi, and power sockets, and an "add a cafe" page. **This folder is generated/static output — the source app is the Flask project in `../Coffee and Wifi webpg/`; make changes there and re-export rather than editing these files by hand.**

## Features

- Landing page (`index.html`) introducing the collection, linking through to the cafe list.
- Cafe table (`cafes/index.html`) listing 15 cafes with location (Google Maps link), opening/closing times, and emoji ratings for coffee quality (☕), wifi strength (💪), and power-socket availability (🔌).
- Add-a-cafe page (`add/index.html`) with fields for name, Maps URL, opening/closing times, and the three ratings — presentational only in this static export (see Notes).
- Dark theme via a small custom stylesheet (`static/css/styles.css`) layered over Bootstrap.

## Tech Stack

- Plain HTML/CSS — no build step and no server-side code in this folder.
- [Bootstrap 5.3.5](https://getbootstrap.com/) loaded from the jsDelivr CDN, with a vendored copy of Bootstrap/Bootswatch assets under `bootstrap/` (all Bootswatch themes, icons, and JS) included in the export.

## Project Structure

```text
coffee and wifi (static) webpg/
├── index.html                  # Landing page
├── cafes/
│   └── index.html              # Table of all 15 cafes with ratings and Maps links
├── add/
│   └── index.html              # Add-a-cafe form page (non-functional when static)
├── static/
│   └── css/styles.css          # Custom dark-theme overrides
└── bootstrap/                  # Vendored Bootstrap + Bootswatch CSS/JS/icon assets from the export
```

## How to Run

Open `index.html` directly in a browser, or serve the folder with any static file server:

```bash
cd "coffee and wifi (static) webpg"
python -m http.server 8000
# then visit http://localhost:8000
```

## Notes

- **Static snapshot:** cafe data is baked into `cafes/index.html` at export time. The add-a-cafe form posts to itself and cannot save anything without the Flask backend — to add or edit cafes, use the source app in `../Coffee and Wifi webpg/` and regenerate this export.
- Pages pull Bootstrap CSS from a CDN, so an internet connection is needed for full styling even though a vendored copy sits in `bootstrap/`.
