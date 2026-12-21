# Ping Pong Game

A two-player Pong game built from scratch with Python's `turtle` graphics — two paddles, a bouncing ball that speeds up as the rally goes on, and a scoreboard module.

## Features

- **Two players on one keyboard:**
  - Left paddle: `W` to move up, `S` to move down
  - Right paddle: `↑` (Up arrow) to move up, `↓` (Down arrow) to move down
- 800×600 black game window with white paddles and a purple ball.
- Ball bounces off the top and bottom walls and off both paddles.
- The ball gets faster with every paddle hit (`move_speed` is multiplied by 0.9 on each bounce), so rallies escalate.
- When a paddle misses, the ball resets to the centre and play continues — there is no win limit, so a match runs until you close the window.

## Tech Stack

- Python 3, standard library only (`turtle`, `time`) — no third-party dependencies.
- Object-oriented design: `Paddle`, `Ball`, and `Scoreboard` classes each live in their own module.

## Project Structure

```text
PingPong - Game/
├── main.py         # Entry point: window setup, key bindings, game loop, collision detection
├── paddle.py       # Paddle class (movement in 20px steps)
├── ball.py         # Ball class (movement, wall/paddle bounces, speed-up, reset)
└── scoreboard.py   # Scoreboard class (left/right scores, large Courier display)
```

## Setup

No installation needed — `turtle` ships with Python (it requires Tk, which is bundled with standard Python installers on Windows/macOS; on some Linux distros you may need the `python3-tk` package).

## How to Run

```bash
cd "PingPong - Game"
python main.py
```

## Notes

- Known issue in the current code: `main.py` calls `Scoreboard.l_point()` / `Scoreboard.r_point()` on the class itself without ever creating a `Scoreboard` instance, so the score is not displayed and scoring a point will raise a `TypeError`. Creating one instance (e.g. `scoreboard = Scoreboard()`) and calling the methods on it fixes this.
- Paddle movement is step-based (20px per key press, via `onkeypress`), so holding a key relies on your OS key-repeat rate.
