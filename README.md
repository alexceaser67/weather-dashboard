# Weather Dashboard

Small Flask app that shows the current weather and a 5-day forecast for a few cities.
Forecast results are cached in S3 so we don't hit the weather API on every page load.

## Setup

```bash
pip install -r requirements.txt
python app.py
```

Then open http://localhost:5000

## Config

Settings are loaded from `.env` (see `config.py`).

## TODO
- add more cities
- dark mode
- deploy to EC2
