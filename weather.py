import sys

import requests

from api import API_KEY, fetch_weather
from models import WeatherReport


def main():
    if not API_KEY:
        sys.exit("API key not found. Check your .env file.")

    city = input("Enter a city name: ").strip() or "Cairo"

    try:
        data = fetch_weather(city)
        report = WeatherReport.from_json(data)
        print(report.summary())
        report.save_json()
        print("\nSaved to last_report.json")
    except requests.exceptions.HTTPError as e:
        print(f"API error: {e.response.status_code} - check city name or API key")
    except requests.exceptions.RequestException as e:
        print(f"Network problem: {e}")
    except (KeyError, IndexError) as e:
        print(f"Unexpected response format, missing: {e}")


if __name__ == "__main__":
    main()