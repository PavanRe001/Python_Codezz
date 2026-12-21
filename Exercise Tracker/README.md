# Exercise Tracker

> A command-line script that turns a plain-English workout description ("ran 5 km and did 30 minutes of yoga") into structured exercise data and logs it to a spreadsheet.

## Features

- Prompts for a natural-language description of the exercises you did
- Sends it to a nutrition/exercise API, which returns each exercise with its duration and calories burned
- Logs every returned exercise as a row — date, time, exercise name, duration (minutes), calories — to a Google Sheet via a Sheety endpoint
- Prints the raw API result and the sheet API's response for confirmation

## Tech Stack

- Python 3
- `requests`
- Standard library: `datetime`
- External services: exercise/nutrition API (natural-language parsing), Sheety (spreadsheet API)

## Project Structure

```text
Exercise Tracker/
└── main.py   # Entry point — prompt, parse, and log
```

## Setup

```bash
pip install requests
```

You need credentials for the exercise API (an app ID and app key) and a Sheety endpoint URL for your own sheet. **Do not hard-code them** — load them from environment variables:

```bash
export EXERCISE_APP_ID="your-app-id"
export EXERCISE_APP_KEY="your-app-key"
export SHEETY_ENDPOINT="https://api.sheety.co/<your-project>/workoutTracker/workouts"
```

…and read them in code with `os.environ` (e.g. `APP_ID = os.environ["EXERCISE_APP_ID"]`).

## How to Run

```bash
python main.py
# Tell me which exercises you did? ran for 30 minutes
```

The script prints the parsed result, then posts one row per exercise to the sheet with today's date and the current time.

## Notes

- **Security warning:** as originally committed, `main.py` contains hard-coded API credentials and a personal sheet endpoint. Treat those values as compromised — rotate/revoke them, move them to environment variables as above, and keep secrets out of version control.
- Body parameters sent to the API (weight, height, age, gender) are fixed constants in `main.py`; edit them to match yourself for accurate calorie estimates.
- The sheet must have columns matching the posted keys (`date`, `time`, `exercise`, `duration`, `calories`) under a `workout` object, or Sheety will reject the rows.
- There is no error handling around the sheet request; a failed post is visible only in the printed response text.
