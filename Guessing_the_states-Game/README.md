# Guessing the States Game

> A Turtle graphics game: name all 50 U.S. states, and each correct guess is written onto the map at that state's location.

## Features

- Blank U.S. map (`blank_states_img.gif`) with a text prompt showing your score (`<n>/50`)
- Correct guesses are labelled on the map at the state's coordinates from `50_states.csv`
- Guesses are case-insensitive (input is title-cased) and duplicates are ignored
- Type `Exit` at any point to save the states you missed to `states_to_learn.csv` for revision
- Win message when all 50 states are guessed

## Tech Stack

- Python 3
- `turtle` (standard library graphics)
- `pandas` (reading state coordinates, writing the missed-states CSV)

## Project Structure

```text
Guessing_the_states-Game/
├── main.py                 # Entry point — the game
├── main_optimized.py       # Optimised version (see Notes)
├── 50_states.csv           # State names with x/y map coordinates
├── blank_states_img.gif    # Blank U.S. map background
├── for_other_countries.png # Extra map image (not used by the code)
└── supplement.py           # Commented-out helper for capturing click coordinates
# states_to_learn.csv is generated when you exit early
```

## Setup

```bash
pip install pandas
```

`turtle` ships with Python but needs a display (Tkinter); on minimal Linux installs you may need `sudo apt install python3-tk`.

## How to Run

Run from inside this folder so the map image and CSV are found:

```bash
python main.py
```

Type a state name in the prompt and press Enter. Type `Exit` to stop and generate `states_to_learn.csv`.

## Notes

- **`main_optimized.py`** is a faster, cleaner rewrite: it builds a `{state: (x, y)}` dictionary once for O(1) lookups instead of filtering the DataFrame on every guess, tracks guesses in a set, handles the prompt being cancelled, and always writes `states_to_learn.csv` (with a header, no index) when the game ends. Run it the same way: `python main_optimized.py`.
- In the original `main.py`, exiting writes `states_to_learn.csv` but the prompt loop continues until all 50 are guessed; closing the window is the way out. The optimised version exits cleanly.
- `supplement.py` is reference only — it shows the mouse-click coordinate helper used to build `50_states.csv`.
