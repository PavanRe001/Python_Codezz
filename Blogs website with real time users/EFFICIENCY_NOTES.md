# Efficiency notes — Blogs website with real time users

Suggestions only (no wholesale rewrite):
- Cache repeated DB queries / use `selectinload` for relationships to avoid N+1 queries in list views.
- Add pagination to list/index routes instead of loading all rows.
- Move secrets (secret key, API keys) to environment variables; never commit `.env` or `instance/*.db`.
- Turn `debug=True` off outside local development; use a production server (gunicorn/waitress) for deployment.
- Pin dependencies in `requirements.txt` and remove `.DS_Store`/`__pycache__` via `.gitignore`.
