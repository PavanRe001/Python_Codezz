# Password Manager

A Tkinter desktop app that generates strong random passwords, copies them to the clipboard, and saves website credentials locally — with search in the updated version.

## Features

- **Generate** a password from 8–10 letters, 2–4 symbols (`!#$%&()*+`), and 2–4 digits, shuffled; the result is inserted into the password field and copied to the clipboard automatically.
- **Save** website / email-or-username / password entries, with a confirmation dialog and empty-field validation.
- **Search** saved credentials by website name (`updated version/` only) and view them in a popup.
- Two iterations are included:
  - `main.py` (root) — the original; appends entries to `passwords.txt`, no search.
  - `updated version/main.py` — the newer iteration; stores entries as JSON and adds the Search button.

## Tech Stack

- Python 3
- Tkinter (standard library GUI, including `messagebox` dialogs)
- [`pyperclip`](https://pypi.org/project/pyperclip/) for clipboard access
- `json` (standard library) in the updated version

## Project Structure

```text
password_manager/
├── main.py                            # Original version (passwords.txt storage)
├── logo.png                           # App logo shown in the window
├── password_generator_optimized.py    # Safer generator using `secrets` (see Notes)
└── updated version/
    ├── main.py                        # Newer version: JSON storage + search
    ├── logo.png
    └── bugs.txt                       # Author's notes on known bugs/workarounds
```

Runtime data files (`passwords.txt` / `data.json`) are created next to whichever `main.py` you run.

## Setup

```bash
pip install pyperclip
```

A display is required; on Linux you may also need the system Tk package (e.g. `python3-tk`) and a clipboard mechanism for `pyperclip` (e.g. `xclip`).

## How to Run

```bash
cd password_manager
python main.py                  # original version

cd "updated version"
python main.py                  # newer version with search
```

## Notes

> **⚠️ Security warning:** Saved passwords are stored in **plaintext** (`passwords.txt` in the original, JSON in the updated version) with no encryption or master password. Anyone who can read the file can read every credential. This is a learning project — do not store real credentials in it; use a proper password manager for those.

- `password_generator_optimized.py` is a safer drop-in generator: it uses the `secrets` module (cryptographically secure randomness) instead of `random`, and `string` constants instead of hand-typed character lists. Run it standalone to print a generated password: `python password_generator_optimized.py`.
- Known issues in `updated version/` (see its `bugs.txt`): searching before any data file exists shows a "No Data File Found" error, and the save routine reads/creates a file named `data. json` (with a space) while search reads `data.json`, so saved entries may not be found until the filenames are made consistent.
