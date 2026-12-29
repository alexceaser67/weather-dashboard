import json
import time

import boto3
import requests
from flask import Flask, render_template

import config

app = Flask(__name__)

s3 = boto3.client(
    "s3",
    aws_access_key_id=config.AWS_ACCESS_KEY_ID,
    aws_secret_access_key=config.AWS_SECRET_ACCESS_KEY,
    region_name=config.AWS_REGION,
)

CACHE_SECONDS = 30 * 60


def get_forecast(city):
    key = f"forecast/{city.lower().replace(' ', '-')}.json"
    try:
        obj = s3.get_object(Bucket=config.CACHE_BUCKET, Key=key)
        data = json.loads(obj["Body"].read())
        if time.time() - data["fetched_at"] < CACHE_SECONDS:
            return data
    except Exception:
        pass

    # open-meteo doesn't need an API key
    geo = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name": city, "count": 1},
        timeout=10,
    ).json()["results"][0]
    weather = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": geo["latitude"],
            "longitude": geo["longitude"],
            "current_weather": True,
            "daily": "temperature_2m_max,temperature_2m_min",
            "timezone": "auto",
        },
        timeout=10,
    ).json()
    data = {"city": city, "fetched_at": time.time(), "weather": weather}
    s3.put_object(Bucket=config.CACHE_BUCKET, Key=key, Body=json.dumps(data))
    return data


@app.route("/")
def index():
    forecasts = [get_forecast(c) for c in config.CITIES]
    return render_template("index.html", forecasts=forecasts)


if __name__ == "__main__":
    app.run(debug=config.DEBUG)
