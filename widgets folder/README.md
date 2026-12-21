# Tkinter Widgets

Tkinter practice programs: a tour of the common GUI widgets, plus a small miles-to-kilometres converter built from them.

## Features

- **`Widgets_Tkinter.py`** — a widget showcase in one window: `Label`, `Button`, `Entry`, multi-line `Text`, `Spinbox`, `Scale` (slider), `Checkbutton`, `Radiobutton`s, and a `Listbox` with selection events. Interacting with each control prints its value to the console, demonstrating how to read widget state.
- **`main.py`** — a practical mini-app using the same building blocks: enter a distance in miles, click **Calculate**, and see the equivalent in kilometres (× 1.60934), laid out with the `grid` geometry manager.

## Tech Stack

- Python 3
- Tkinter (standard library GUI)

## Project Structure

```text
widgets folder/
├── Widgets_Tkinter.py  # Widget showcase (pack layout, console feedback)
├── main.py             # Miles → kilometres converter (grid layout)
└── Readme.md           # Original (empty) readme
```

## Setup

No third-party packages are required. A display is needed; on Linux you may need the system Tk package (e.g. `python3-tk`).

## How to Run

```bash
cd "widgets folder"
python Widgets_Tkinter.py   # widget showcase
python main.py              # miles-to-km converter
```

## Notes

- The two scripts are independent — neither imports the other. `Widgets_Tkinter.py` uses `pack` layout while `main.py` uses `grid`, so together they demonstrate both geometry managers.
- The converter expects a numeric entry; typing non-numeric text and clicking **Calculate** will raise a `ValueError`.
