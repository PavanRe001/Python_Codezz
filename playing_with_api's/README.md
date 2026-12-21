# Playing with APIs — Weather + SMS Alerts

A prototype that fetches an hourly weather forecast from the Open-Meteo API and sends an SMS alert via Twilio — a template for API-driven notification projects.

## Features

- Fetches a one-day hourly forecast (temperature, visibility, rain, and weather code) for a fixed latitude/longitude from the free [Open-Meteo](https://open-meteo.com/) API — no API key needed for the weather call.
- Inspects the hourly weather codes and prints a simple condition message (e.g. "Partly cloudy sky").
- Sends an SMS through [Twilio](https://www.twilio.com/) and prints the message status.
- Designed to be run on a schedule by an external runner (e.g. a cron job or a hosted scheduler) so alerts arrive daily or at set intervals.

## Tech Stack

- Python 3
- [`requests`](https://pypi.org/project/requests/) for the weather API call
- [`twilio`](https://pypi.org/project/twilio/) for sending SMS

## Project Structure

```text
playing_with_api's/
├── main.py     # Open-Meteo forecast fetch + Twilio SMS send
└── Readme.md   # Original prototype notes
```

## Setup

```bash
pip install requests twilio
```

You need a Twilio account (account SID, auth token, and a Twilio phone number). The credentials and phone numbers in `main.py` are placeholders — replace them with your own, ideally loaded from environment variables:

```bash
export TWILIO_ACCOUNT_SID="your-account-sid"
export TWILIO_AUTH_TOKEN="your-auth-token"
```

Adjust the latitude/longitude in the Open-Meteo URL to the location you want forecasts for.

## How to Run

```bash
cd "playing_with_api's"
python main.py
```

For recurring alerts, schedule that command with cron, Task Scheduler, or a hosted runner.

## Notes

- **Never commit real Twilio credentials.** The auth token can send messages billed to your account; keep it in an environment variable and rotate it if it was ever committed.
- This is a prototype: the SMS body is currently a fixed placeholder string and does not yet include the fetched weather data — wiring the forecast summary into the message body is the natural next step.
- Twilio trial accounts can only message verified numbers, and each SMS is billed, so be mindful of the schedule interval.
