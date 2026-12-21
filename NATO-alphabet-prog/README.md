# NATO Phonetic Alphabet Converter

A small command-line tool that converts a word into its NATO phonetic alphabet spelling — for example, `CAT` becomes `['Charlie', 'Alfa', 'Tango']`.

## Features

- Loads the full A–Z letter-to-code-word mapping from `nato_phonetic_alphabet.csv` at startup, rather than hard-coding it.
- Accepts input in any case (it is upper-cased before lookup).
- Re-prompts with `Please enter a valid name` if the input contains characters that are not in the alphabet table, instead of crashing.

## Tech Stack

- Python 3
- [pandas](https://pandas.pydata.org/) — used to read the CSV and build the lookup dictionary (`main.py`)
- Standard-library `csv` module — used by the staged `main_optimized.py` variant (see Notes)

## Project Structure

```text
NATO-alphabet-prog/
├── main.py                        # Entry point: loads the CSV, prompts for a word, prints the codes
├── main_optimized.py              # Staged stdlib-only variant (see Notes)
└── nato_phonetic_alphabet.csv     # letter,code mapping for A–Z
```

## Setup

```bash
pip install pandas
```

## How to Run

Run from inside this folder so the relative CSV path resolves:

```bash
cd "NATO-alphabet-prog"
python main.py
# Enter the word: Pavan
# ['Papa', 'Alfa', 'Victor', 'Alfa', 'November']
```

## Notes

- Input must consist of letters A–Z only: spaces, digits, and punctuation are not in the CSV, so they trigger the re-prompt.
- `main_optimized.py` is a staged, behaviour-equivalent variant that replaces pandas with the standard-library `csv` module (no third-party dependency, faster startup) and uses a loop instead of recursion on invalid input. Run it the same way: `python main_optimized.py`.
