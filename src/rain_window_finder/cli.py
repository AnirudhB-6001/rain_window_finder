import argparse
import os
from dotenv import load_dotenv

from rain_window_finder.weatherapi import (
    WeatherAPIError,
    fetch_hourly_rain_probabilities,
)

from rain_window_finder.window import find_best_window


def format_window(window):
    start, end = window
    return f"{start:02d}:00-{end:02d}:00"


def main():
    parser = argparse.ArgumentParser(
        description="Find the longest low-rain-probability window."
    )

    parser.add_argument(
        "--latitude",
        type=float,
        required=True,
    )

    parser.add_argument(
        "--longitude",
        type=float,
        required=True,
    )

    parser.add_argument(
        "--date",
        required=True,
    )

    parser.add_argument(
        "--threshold",
        type=int,
        required=True,
        choices=range(0, 101),
    )

    args = parser.parse_args()

    load_dotenv()

    api_key = os.environ.get("WEATHERAPI_API_KEY")

    if not api_key:
        parser.error("WEATHERAPI_API_KEY is not set")

    try:
        probabilities = fetch_hourly_rain_probabilities(
            latitude=args.latitude,
            longitude=args.longitude,
            date=args.date,
            api_key=api_key,
        )
    except WeatherAPIError as exc:
        parser.error(str(exc))

    window = find_best_window(
    probabilities,
    args.threshold,
    )

    if window is None:
        print("No rain window found")
    else:
        print(format_window(window))


if __name__ == "__main__":
    main()