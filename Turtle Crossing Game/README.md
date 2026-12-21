# Turtle Crossing Game

A Frogger-style game in Python's `turtle` graphics: hop the turtle across a road of randomly spawning cars, and each successful crossing raises the level — and the traffic speed.

## Features

- **Controls:** `↑` (Up arrow) moves the turtle 10px forward. That is the only control — timing is everything.
- 600×600 window; the turtle starts at the bottom centre and must reach the top (y > 280).
- Cars spawn randomly at the right edge (roughly a 1-in-6 chance per frame) at random heights, in six colours, and drive left across the screen.
- Reaching the far side sends the turtle back to the start, increments the level shown in the top-left corner, and increases car speed by 10 for the next crossing.
- Touching any car ends the game with a "GAME OVER" message; click the window to close it.

## Tech Stack

- Python 3, standard library only (`turtle`, `random`, `time`) — no third-party dependencies.
- Object-oriented design: `Player`, `CarManager`, and `Scoreboard` classes in separate modules.

## Project Structure

```text
Turtle Crossing Game/
├── main.py          # Entry point: window setup, key binding, game loop, collision/level checks
├── player.py        # Player class (the turtle: start position, upward movement)
├── car_manager.py   # CarManager class (random spawning, movement, speed increases)
└── scoreboard.py    # Scoreboard class (level display, game-over message)
```

## Setup

No installation needed — `turtle` ships with Python (it requires Tk, which is bundled with standard Python installers on Windows/macOS; on some Linux distros you may need the `python3-tk` package).

## How to Run

```bash
cd "Turtle Crossing Game"
python main.py
```

## Notes

- There is no sideways or downward movement and no pause — once a car is coming, your only options are to advance or wait.
- Cars that leave the left edge are not removed from the manager's list, so very long sessions accumulate off-screen car objects.
