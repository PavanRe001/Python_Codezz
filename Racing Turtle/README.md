# Racing Turtle

A turtle-graphics betting game: pick a colour, then watch five turtles race across the screen in random steps to see if yours wins.

## Features

- A pop-up dialog asks "Which turtle would you bet on?" before the race starts.
- Five turtles (red, blue, green, yellow, violet) line up at the left of a 500×400 window and advance by a random 0–10 pixels per step, so every race is different.
- The first turtle past the finish line (x > 230) ends the race, and the result is printed to the console — whether your turtle won, or which colour beat it.

## Tech Stack

- Python 3, standard library only (`turtle`, `random`) — no third-party dependencies.

## Project Structure

```text
Racing Turtle/
└── main.py     # Everything: window setup, bet prompt, turtle creation, race loop
```

## Setup

No installation needed — `turtle` ships with Python (it requires Tk, which is bundled with standard Python installers on Windows/macOS; on some Linux distros you may need the `python3-tk` package).

## How to Run

```bash
cd "Racing Turtle"
python main.py
```

Type your bet (one of `red`, `blue`, `green`, `yellow`, `violet`) into the dialog and click OK. The window stays open after the race — click it to close.

## Notes

- The bet is compared exactly against the winning turtle's colour name, so use the lowercase colour names listed above; anything else (including `orange`, which appears in the colour list in the code but is never assigned to a racer) cannot win.
- Cancelling the bet dialog leaves the turtles on the start line with no race.
