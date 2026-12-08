"""Fetch the next 24 hours for the WidgetPixie cities and emit one public forecast."""
import json
import math
import os
from pathlib import Path
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import urlopen

CITIES = {
    "hcm": "10.7769,106.7009", "hanoi": "21.0278,105.8342",
    "danang": "16.0471,108.2068", "cantho": "10.0341,105.7883",
    "haiphong": "20.8449,106.6881", "tokyo": "35.6762,139.6503",
    "seoul": "37.5665,126.9780", "singapore": "1.3521,103.8198",
    "bangkok": "13.7563,100.5018", "london": "51.5072,-0.1276",
    "paris": "48.8566,2.3522", "new_york": "40.7128,-74.0060",
}


def condition(code):
    if code == 1000:
        return "clearsky"
    if code in (1003, 1006):
        return "partlycloudy"
    if code == 1009:
        return "cloudy"
    if code in (1030, 1135, 1147):
        return "fog"
    if code in (1087, 1273, 1276, 1279, 1282):
        return "thunder"
    if code in (1066, 1069, 1072, 1114, 1117, 1168, 1171, 1204, 1207,
                1210, 1213, 1216, 1219, 1222, 1225, 1237, 1249, 1252,
                1255, 1258, 1261, 1264):
        return "snow"
    return "rain" if 1000 < code <= 1282 else "unknown"


def extract(payload, now):
    hours = [
        hour for day in payload["forecast"]["forecastday"] for hour in day["hour"]
        if now - 3600 < hour["time_epoch"] <= now + 86400
    ]
    if not hours:
        raise ValueError("hourly forecast missing")
    first = hours[0]

    def temperature(hour):
        value = float(hour["temp_c"])
        if not math.isfinite(value) or not -100 <= value <= 80:
            raise ValueError("invalid temperature")
        return round(value)

    temperatures = [temperature(hour) for hour in hours]
    return {
        "temperature": temperature(first), "low": min(temperatures), "high": max(temperatures),
        "symbol": condition(int(first["condition"]["code"])), "validAt": first["time_epoch"] * 1000,
    }


def main(output):
    key = os.environ.get("WEATHERAPI_KEY")
    if not key:
        raise SystemExit("Add the repository Actions secret WEATHERAPI_KEY first.")
    now = int(time.time())
    forecasts = {}
    for city, coordinates in CITIES.items():
        query = urlencode({"key": key, "q": coordinates, "days": 2, "aqi": "no", "alerts": "no"})
        try:
            with urlopen("https://api.weatherapi.com/v1/forecast.json?" + query, timeout=12) as response:
                forecasts[city] = extract(json.load(response), now)
        except HTTPError as error:
            raise SystemExit(f"WeatherAPI failed for {city}: HTTP {error.code}") from None
        except (URLError, OSError, ValueError, KeyError, TypeError):
            raise SystemExit(f"WeatherAPI returned no usable forecast for {city}.") from None
        time.sleep(0.15)

    destination = Path(output)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps({
        "source": "WeatherAPI.com",
        "generatedAt": now * 1000,
        "cities": forecasts,
    }, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"Prepared forecasts for {len(forecasts)} cities.")


if __name__ == "__main__":
    main(sys.argv[1])
