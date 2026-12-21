# FLASK Library

> Documentation for **My Book Library**, a Flask + SQLAlchemy web app for managing a personal book collection — add books, view them in a card grid, edit ratings, and delete entries, persisted in SQLite.

> **Note:** this folder contains documentation only. The runnable app lives in the sibling folder [`../FLASK (My Book Library)/`](../FLASK%20(My%20Book%20Library)/). This README describes that app; consider merging the two folders to avoid duplication.

## Features

- **Add books** — title, author, and rating saved to the database (`/add`)
- **View collection** — all books on the home page (`/`), ordered by title, in a responsive card grid
- **Edit ratings** — update a book's rating via `/edit?id=<id>`
- **Delete books** — remove a book via `/delete?id=<id>`
- **Persistent storage** — SQLite database created automatically on first run
- **Themed UI** — warm library styling with Google Fonts (Playfair Display + Lato), no JavaScript framework

## Tech Stack

- Python 3, Flask 3.0
- Flask-SQLAlchemy 3.1 / SQLAlchemy 2.0 (ORM)
- SQLite, Jinja2 templates, HTML/CSS

## Project Structure

This folder:

```text
FLASK Library/
└── Readme.md   # Full project documentation (this app's original README)
```

The runnable app, in `../FLASK (My Book Library)/`:

```text
FLASK (My Book Library)/
├── main.py                  # Flask app, Book model, and routes (port 8080)
├── requirements.txt         # Flask, flask_sqlalchemy, SQLAlchemy (pinned)
├── requirements_3.13.txt    # Alternate pins for Python 3.13
├── Prototype Preview.png    # UI preview screenshot
└── templates/
    ├── index.html           # Home page — book card grid
    ├── add.html             # Add-book form
    └── edit.html            # Edit-rating form
# instance/new-books-collection.db is generated on first run
```

## Setup

```bash
cd "../FLASK (My Book Library)"
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## How to Run

```bash
python main.py
# Open http://localhost:8080
```

The SQLite database (`instance/new-books-collection.db`) is created automatically on first run.

## Routes

| Method | Route | Description |
|--------|-------|-------------|
| `GET` | `/` | Home page — all books, ordered by title |
| `GET` / `POST` | `/add` | Add-book form / create a book |
| `GET` / `POST` | `/edit?id=<id>` | Edit-rating form / update the rating |
| `GET` | `/delete?id=<id>` | Delete a book |

The `Book` model has `id` (primary key), `title` (unique, required), `author` (required), and `rating` (required, stored as text).

## Notes

- Deletion happens on a plain `GET` request with no confirmation — fine for a local learning project, not for production.
- The app runs with Flask's `debug=True` development server on port 8080.
- Duplicate titles are rejected by the database's unique constraint and will surface as an error page; there is no form validation or flash messaging yet.
