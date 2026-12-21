# Coffee Machine (`quiz_brain`)

A console simulation of a coffee vending machine — drink menu, ingredient resources, and coin payment. Despite the folder name, this project is **not** a quiz app; `working.py` is the coffee-machine program described below.

## Features

- Order **espresso** ($1.50), **latte** ($2.50), or **cappuccino** ($3.00) from a text prompt.
- Pay by inserting quarters, dimes, nickels, and pennies; the machine validates the amount, refunds if insufficient, and returns change.
- Tracks ingredient resources (water, milk, coffee) and refuses orders it cannot fulfil.
- `report` prints the current resource levels; `off` shuts the machine down.

## Tech Stack

- Python 3 (standard library only — no dependencies)

## Project Structure

```text
quiz_brain/
├── working.py            # Original coffee-machine simulation
└── working_optimized.py  # Optimized rewrite (see Notes)
```

## Setup

Nothing to install — just Python 3.

## How to Run

```bash
cd quiz_brain
python working.py
# "What would you like? (espresso/latte/cappuccino):
```

Type a drink name, insert coins when prompted, or enter `report` / `off`.

## Notes

- `working_optimized.py` is a cleaned-up rewrite of the same simulation: a data-driven menu, unified payment/resource checks, money handled in integer cents to avoid floating-point errors, `report` that also shows money earned and keeps the machine running, and milk properly checked and deducted for lattes/cappuccinos. Prefer it for actual use: `python working_optimized.py`.
- Known quirks in the original `working.py`: `report` prints resources but then exits the program, milk is never checked or deducted, and water/coffee levels are computed from the starting values each order rather than accumulating correctly across multiple drinks.
- The folder name (`quiz_brain`) does not match its contents — there is no quiz code in this directory.
