# Habit Tracker (Pixela)

A small Python script that records a daily cycling distance on a [Pixela](https://pixe.la/) habit graph via its REST API.

## Features

- Prompts for today's cycling distance in kilometres and posts it as a dated "pixel" to a Pixela graph (`POST /v1/users/<username>/graphs/<graph-id>`).
- Authenticates with Pixela's `X-USER-TOKEN` header.
- Includes ready-to-uncomment examples for the rest of the Pixela workflow:
  - creating a Pixela user account,
  - creating the graph itself (configured as "Cycling Graph", unit `Km`, type `float`),
  - updating today's pixel (`PUT`),
  - deleting today's pixel (`DELETE`).

## Tech Stack

- Python 3
- [`requests`](https://pypi.org/project/requests/) for HTTP calls
- Pixela API (`https://pixe.la/v1/users`)

## Project Structure

```text
habit_tracker/
└── main.py    # Pixela user/graph/pixel API calls; only pixel creation is active
```

## Setup

```bash
pip install requests
```

Create a Pixela account and graph first (the commented-out blocks at the top of `main.py` show how), then set your username, token, and graph ID in `main.py` — or, preferably, refactor them to environment variables (see Notes).

## How to Run

```bash
cd habit_tracker
python main.py
# How many kilometers did you cycle today? 4.5
```

The script prints Pixela's JSON response confirming whether the pixel was recorded.

## Notes

- **Only pixel creation runs by default.** User creation, graph creation, update, and delete are commented out in `main.py`; uncomment a block to use it (account/graph creation only needs to run once).
- **Keep your token secret.** The token grants write access to your Pixela account. Never commit a real token to a public repository — load it from an environment variable instead, e.g. `TOKEN = os.environ["PIXELA_TOKEN"]`. If a real token was ever committed, rotate it.
- The graph is configured for cycling distance; change the graph name/unit in `graph_config` to track a different habit.
