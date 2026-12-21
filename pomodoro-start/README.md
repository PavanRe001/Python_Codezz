# Pomodoro Timer

A Tkinter Pomodoro timer that alternates 25-minute work sessions with short and long breaks, displayed over a tomato graphic.

## Features

- Classic Pomodoro cycle: **25 min work → 5 min short break**, with a **20 min long break** after every fourth work session; sessions then repeat automatically.
- Live `MM:SS` countdown rendered on a tomato image, with a colour-coded phase title (`WORK` in green, `BREAK` in pink/red).
- **START** begins the cycle; **RESET** cancels the timer, restores `00:00`, and clears the session count.
- A check-mark label under the timer tracks completed work sessions.

## Tech Stack

- Python 3
- Tkinter (standard library GUI; `window.after()` drives the countdown)
- `math` (standard library) for time formatting

## Project Structure

```text
pomodoro-start/
├── main.py      # Timer logic and UI
└── tomato.png   # Tomato graphic behind the countdown
```

## Setup

No third-party packages are required. A display is needed; on Linux you may need the system Tk package (e.g. `python3-tk`). Run from inside the folder so `tomato.png` is found by its relative path.

## How to Run

```bash
cd pomodoro-start
python main.py
```

Click **START** to begin the first work session.

## Notes

- Durations are constants at the top of `main.py` (`WORK_MIN`, `SHORT_BREAK_MIN`, `LONG_BREAK_MIN`) — edit them to customise the cycle (useful for testing with 1-minute sessions).
- There is no pause button and no sound/notification when a phase ends; the next phase simply starts and the title changes.
- Known quirk: the check-mark string appended per completed session is currently empty in the code, so completed-session marks may not visibly accumulate until a check-mark character is added there.
