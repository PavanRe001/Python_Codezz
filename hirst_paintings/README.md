# Hirst Paintings

Turtle-graphics artwork inspired by Damien Hirst's spot paintings, plus a random-colour spirograph sketch.

## Features

- **`hist painting.py`** — draws a grid of coloured dots (size 20, spaced 50 px apart) in the style of a Hirst spot painting, picking each dot's colour at random from a fixed palette of 11 RGB colours extracted from the reference image `hirst_paintings.jpg`.
- **`main.py`** — a separate Turtle sketch that draws overlapping circles at 10° heading increments, each in a random RGB colour, producing a spirograph/flower pattern.
- Both open a Turtle window that stays up until you click it (`screen.exitonclick()`).

## Tech Stack

- Python 3 (standard library `turtle`, `random`)
- [`colorgram.py`](https://pypi.org/project/colorgram.py/) — imported in `hist painting.py` for palette extraction from the reference image (see Notes)

## Project Structure

```text
hirst_paintings/
├── hist painting.py     # Hirst-style dot grid (main artwork)
├── main.py              # Random-colour spirograph sketch
└── hirst_paintings.jpg  # Reference image the palette was extracted from
```

## Setup

```bash
pip install colorgram.py
```

A display is required (Turtle opens a GUI window); on Linux you may also need the system Tk package (e.g. `python3-tk`).

## How to Run

```bash
cd hirst_paintings
python "hist painting.py"   # Hirst dot painting
python main.py              # spirograph sketch
```

Note the quotes — the filename contains a space.

## Notes

- The `colorgram.extract(...)` call is currently commented out and the extracted palette is hard-coded as `color_list` in `hist painting.py`, so the painting runs even without the image. Uncomment the extraction code to regenerate a palette from `hirst_paintings.jpg` (or any other image).
- Every run produces a different arrangement because dot colours are chosen randomly.
