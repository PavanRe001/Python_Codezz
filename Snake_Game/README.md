# Snake Game

The classic Snake game in Python's `turtle` graphics: eat the food to grow longer, avoid the walls and your own tail, and chase a persistent high score.

## Features

- **Controls:** arrow keys — `↑` `↓` `←` `→` steer the snake (direct 180° reversals are blocked, so you can't turn back into yourself).
- 600×600 black arena; the white snake starts at three segments and moves in 20px steps.
- Eating the blue food pellet grows the snake by one segment, adds 1 to your score, and respawns the food at a random position.
- Hitting a wall or your own tail resets the snake and score to zero and play continues immediately — there is no separate game-over screen.
- The high score persists between sessions in `highscore.txt` and is shown alongside the current score at the top of the window.

## Tech Stack

- Python 3, standard library only (`turtle`, `random`, `time`) — no third-party dependencies.
- Object-oriented design: `Snake`, `Food`, and `Scoreboard` classes in separate modules.

## Project Structure

```text
Snake_Game/
└── snake_game/
    ├── main.py          # Entry point: window setup, key bindings, game loop, collision detection
    ├── snake.py         # Snake class (segments, movement, growth, steering, reset)
    ├── food.py          # Food class (random respawn within the arena)
    ├── scoreboard.py    # Scoreboard class (score + high score display)
    └── highscore.txt    # Persisted high score (plain integer, read at startup)
```

## Setup

No installation needed — `turtle` ships with Python (it requires Tk, which is bundled with standard Python installers on Windows/macOS; on some Linux distros you may need the `python3-tk` package).

## How to Run

Run from inside `snake_game/` so `highscore.txt` is found and updated in place:

```bash
cd Snake_Game/snake_game
python main.py
```

## Notes

- `highscore.txt` must exist and contain an integer before launch (the scoreboard reads it at startup); the committed file starts at `5`.
- The game loop rewrites `highscore.txt` on every frame, so the stored value always reflects the best score of the current session even if you close the window mid-game.
