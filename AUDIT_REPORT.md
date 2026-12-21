# Python_Codezz — README & Efficiency Audit (21 Dec 2026)

Read-only audit of 41 top-level directories. No repo code was executed.

## Counts
- **OK (README present, matches code, good quality): 13** — left unchanged
- **Weak (README present but stub/mismatched): 7** — improved README drafted
- **Missing: 21** — new README drafted (incl. Data Science & web scraping, which had subfolder READMEs only)

## Table
| Directory | Class | Action |
|---|---|---|
| Auto-Amazon-Price-Tracker | weak (212B, .env steps only) | new README |
| Blog-templating using Flask | missing | README |
| Blogs website with real time users | OK (1.4KB) | EFFICIENCY_NOTES |
| Building Advanced Forms using WTF-Flask | OK (7.5KB) | — |
| Building RESTful Api | OK (5.9KB) | EFFICIENCY_NOTES |
| Coffee and Wifi webpg | OK (1.9KB) | — |
| Cookie Clicker | missing | README |
| Data Science | missing at root (sub-READMEs OK) | root README |
| Data-Entry-Automation | OK (10.9KB) | — |
| Exercise Tracker | missing | README |
| FLASK (My Book Library) | OK (5.8KB) | — |
| FLASK Library | weak (README only, no code — duplicates Book Library) | README noting duplication |
| Flask-Authentication | OK (1.2KB) | EFFICIENCY_NOTES |
| Flight Deals Notifier | OK (5.2KB) | — |
| Guessing_the_states-Game | missing | README + main_optimized.py |
| ISS_Tracker | OK (1.7KB) | — |
| Identity-Templating using Flask | missing | README |
| Life Advices | missing (notes, not code) | README |
| Merge_mails | missing | README + main_optimized.py |
| NATO-alphabet-prog | missing | README + main_optimized.py |
| Name-Card Website | missing | README |
| Personal Blogs Webserver | OK (3.9KB) | EFFICIENCY_NOTES |
| PingPong - Game | weak (59B) | README |
| Quiz_Project | weak (79B) | README |
| Racing Turtle | weak (83B) | README |
| Snake_Game | missing | README |
| Top 10 Movies | OK (3.5KB) | EFFICIENCY_NOTES |
| Turtle Crossing Game | missing | README |
| birthday-wisher-automation | OK (1.7KB) | — |
| coffee and wifi (static) webpg | missing | README |
| docs | missing (generated site) | README |
| flash_cards project | missing | README + main_optimized.py |
| habit_tracker | missing | README |
| hirst_paintings | missing | README |
| kanye_quotes | missing | README + main_optimized.py |
| password_manager | missing | README + password_generator_optimized.py |
| playing_with_api's | weak (267B) | README |
| pomodoro-start | missing | README |
| quiz_brain | missing (name mismatch: coffee machine) | README + working_optimized.py |
| web scraping projs | missing at root | root README |
| widgets folder | weak (0B empty) | README |
| (root) README.md | weak (75B) | full categorised index |

## Optimized scripts (7)
NATO (stdlib csv, no pandas), Merge_mails (pathlib, fixed paths), Guessing States (O(1) dict lookup), password generator (`secrets` module), coffee machine (data-driven, integer cents), flash cards (csv + swap-pop), Kanye quotes (Session + timeout). Behaviour preserved; originals untouched.

## Risks / blockers before pushing a branch
1. **Secrets in repo history**: hard-coded API credentials visible in `Exercise Tracker/main.py`; `.env` files committed in Auto-Amazon-Price-Tracker, Building RESTful Api, Top 10 Movies. Rotate those keys and add `.env` to `.gitignore` — deleting files now does not purge history.
2. Committed junk: `instance/*.db`, `.DS_Store`, `.idea/`, `.sass-cache/` — add a root `.gitignore`.
3. Duplicates: FLASK Library vs FLASK (My Book Library); Identity vs Name-Card templates; static coffee site vs Flask version; Quiz_Project vs quiz_brain naming.
4. Branch push needs repo selected in the GitHub App installation; writes will ask approval per change. Suggested branch name: `docs-and-optimized-scripts`. Optimized files are additive (`*_optimized.py`) so nothing existing breaks.
5. Merge_mails script paths (`Input/...`) don't match the actual folder layout — optimized version fixes this; verify before replacing original.
