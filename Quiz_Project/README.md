# Quiz Project

A True/False quiz app in Python, in two versions: a console version with a built-in question set, and an updated Tkinter GUI version that fetches live questions from the Open Trivia Database API.

## Features

### Console version (project root)

- 12 built-in True/False questions defined in `data.py`.
- Asks each question in the terminal, tells you immediately whether you were right, shows the correct answer, and tracks your running score.
- Prints your final score out of 12 at the end.

### Updated version (`Updated_version/`)

- Tkinter GUI ("Quizler") with a question card, a live score label, and True/False image buttons.
- Fetches 10 fresh boolean questions per run from the [Open Trivia Database](https://opentdb.com/) API — no two runs are the same.
- Instant visual feedback: the card flashes green for a correct answer and red for a wrong one before moving on.
- HTML entities in API questions are unescaped before display, and the buttons disable with an end-of-quiz message when the questions run out.

## Tech Stack

- Python 3
- Console version: standard library only
- Updated version: Tkinter (GUI) and [`requests`](https://requests.readthedocs.io/) (API calls)
- Question source for the updated version: Open Trivia Database API (`https://opentdb.com/api.php`)

## Project Structure

```text
Quiz_Project/
├── main.py                  # Console entry point: builds the question bank and runs the quiz loop
├── data.py                  # 12 hard-coded questions (text/answer pairs)
├── question_model.py        # Question class (quiz) holding text + answer
├── quiz_brain.py            # QuizBrain: question flow, answer checking, scoring (console I/O)
└── Updated_version/
    ├── main.py              # GUI entry point: builds the bank, launches the Tkinter interface
    ├── data.py              # Fetches questions from the Open Trivia Database API
    ├── question_model.py    # Question class (text + answer)
    ├── quiz_brain.py        # QuizBrain adapted for the GUI (returns question text, boolean check)
    ├── quiz_ui.py           # QuizInterface: Tkinter window, canvas, buttons, feedback colours
    └── images/
        ├── true.png         # True button image
        └── false.png        # False button image
```

## Setup

The console version needs nothing beyond Python 3. For the updated version:

```bash
pip install requests
```

(Tkinter is bundled with standard Python installers on Windows/macOS; on some Linux distros you may need the `python3-tk` package.)

## How to Run

Console version:

```bash
cd Quiz_Project
python main.py
```

Updated GUI version (requires an internet connection for the API call):

```bash
cd Quiz_Project/Updated_version
python main.py
```

Run the GUI version from inside `Updated_version/` so the `images/true.png` and `images/false.png` paths resolve.

## Notes

- Console answers are compared exactly, so type `True` or `False` with that capitalisation — `true` will be marked wrong. (The GUI version compares case-insensitively.)
- To change the updated version's question count, category, or difficulty, edit the `parameters` dict in `Updated_version/data.py` (currently `amount=10`, `type=boolean`); see the Open Trivia Database API docs for the available options. A commented-out sample question set is kept in that file as a reference for the API response format.
