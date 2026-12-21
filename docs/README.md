# docs — Published Blog Site (Static Output)

The published, static HTML version of Pavan Reddy's blog ("True Living Guy - Blogs"), laid out for GitHub Pages-style hosting. **This folder is generated output — do not edit these files directly; change the source Flask blog app and re-export/regenerate this site instead.**

## Features

- Home page (`index.html`) listing the blog posts with titles, subtitles, authors, and dates.
- Three post pages under `post/`: "The Life of Cactus", "Top 15 Things to do When You are Bored", and "Introduction to Intermittent Fasting".
- About page (`about/index.html`) with the author's bio, and a contact page (`contact/index.html`) with a message form.
- Shared navigation (Home / About / Contact) and social links (Twitter/X, Facebook, GitHub) across pages.
- Clean Blog theme styling with header background images, favicon, and Google Fonts (Lora, Open Sans).

## Tech Stack

- Plain HTML/CSS/JS — no server-side code in this folder.
- [Start Bootstrap "Clean Blog"](https://startbootstrap.com/theme/clean-blog) theme (`static/css/styles.css`, `static/js/scripts.js`), with Bootstrap 5.2.3 and Font Awesome loaded from CDNs.
- `.nojekyll` marker so GitHub Pages serves the files as-is without Jekyll processing.

## Project Structure

```text
docs/
├── .nojekyll                   # Tells GitHub Pages to serve files verbatim
├── index.html                  # Home page: post listing
├── about/
│   └── index.html              # About page
├── contact/
│   └── index.html              # Contact page with form
├── post/
│   ├── 1/index.html            # "The Life of Cactus"
│   ├── 2/index.html            # "Top 15 Things to do When You are Bored"
│   └── 3/index.html            # "Introduction to Intermittent Fasting"
└── static/
    ├── assets/
    │   ├── favicon.ico
    │   └── img/                # Header/background images (home, about, contact, post)
    ├── css/styles.css          # Clean Blog theme stylesheet
    └── js/scripts.js           # Theme JavaScript
```

## How to Run

Open `index.html` directly in a browser, or serve the folder with any static file server:

```bash
cd docs
python -m http.server 8000
# then visit http://localhost:8000
```

## Notes

- **Generated output:** post content, dates, and page structure are baked in at export time. Editing files here will be overwritten on the next publish — make changes in the source blog app instead.
- The contact form is front-end only in this static version; it has no working backend here, so submissions are not delivered from these pages alone.
- Several assets (Bootstrap, Font Awesome, Google Fonts) load from CDNs, so an internet connection is needed for full styling.
