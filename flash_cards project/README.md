# Flash Cards — French Vocabulary

A Tkinter flash-card app ("Flashy") for learning French: a French word is shown, the card flips to its English translation after 3 seconds, and words you mark as known are removed from your deck permanently.

## Features

- Deck of 100 French→English word pairs loaded from `data/french_words.csv`, shown in random order.
- Each card displays the French word on the card front and auto-flips to the English translation after 3 seconds (card back), giving you time to recall it first.
- **✓ (right) button:** mark the word as known — it is removed from the deck and the remaining words are saved to `data/words_to_learn.csv`, so progress persists between sessions.
- **✗ (wrong) button:** skip to the next card without removing the word, so it can come up again.
- On later runs the app loads `data/words_to_learn.csv` if it exists, resuming with only the words you have not yet learned.

## Tech Stack

- Python 3
- Tkinter (GUI, card images, 3-second flip timer)
- [pandas](https://pandas.pydata.org/) — reads/writes the word-list CSVs in `main.py`
- Standard-library `csv` module — used by the staged `main_optimized.py` core logic (see Notes)

## Project Structure

```text
flash_cards project/
├── main.py                     # Entry point: Tkinter UI, card flip timer, known/unknown handling
├── main_optimized.py           # Staged optimized core logic (see Notes)
├── data/
│   ├── french_words.csv        # Full deck: 100 French,English pairs
│   └── words_to_learn.csv      # Generated at runtime: words not yet marked known
└── images/
    ├── card_front.png          # Card front background (French side)
    ├── card_back.png           # Card back background (English side)
    ├── right.png               # "Known" (✓) button image
    └── wrong.png               # "Unknown" (✗) button image
```

## Setup

```bash
pip install pandas
```

(Tkinter is bundled with standard Python installers on Windows/macOS; on some Linux distros you may need the `python3-tk` package.)

## How to Run

Run from inside this folder so the relative `data/` and `images/` paths resolve:

```bash
cd "flash_cards project"
python main.py
```

## Notes

- To restart the full deck, delete `data/words_to_learn.csv` — the app will fall back to `data/french_words.csv` on the next run.
- `main_optimized.py` is a staged refactor of the core logic only (stdlib `csv` instead of pandas, O(1) swap-pop removal of known cards). It does not include the Tkinter UI, so it is not yet a drop-in replacement for `main.py`; the UI still needs to be wired to its `load_records` / `next_card` / `mark_known` functions.
