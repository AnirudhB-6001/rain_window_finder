import requests


BASE_URL = "https://api.weatherapi.com/v1/forecast.json"
TIMEOUT_SECONDS = 10


class WeatherAPIError(Exception):
    pass


def fetch_hourly_rain_probabilities(latitude, longitude, date, api_key):
    params = {
        "key": api_key,
        "q": f"{latitude},{longitude}",
        "dt": date,
        "days": 1,
        "aqi": "no",
        "alerts": "no",
    }

    try:
        response = requests.get(
            BASE_URL,
            params=params,
            timeout=TIMEOUT_SECONDS,
        )
    except requests.RequestException as exc:
        raise WeatherAPIError("Could not reach WeatherAPI") from exc

    if not response.ok:
        raise WeatherAPIError("WeatherAPI request failed")

    try:
        data = response.json()
    except ValueError as exc:
        raise WeatherAPIError("WeatherAPI returned invalid JSON") from exc

    try:
        forecast_days = data["forecast"]["forecastday"]

        if len(forecast_days) != 1:
            raise WeatherAPIError("WeatherAPI did not return the requested date")

        hours = forecast_days[0]["hour"]
    except (KeyError, TypeError):
        raise WeatherAPIError("WeatherAPI response is missing forecast data")

    probabilities = []

    for hour in hours:
        try:
            probability = hour["chance_of_rain"]
        except (KeyError, TypeError):
            raise WeatherAPIError("WeatherAPI response is missing hourly rain data")

        if not isinstance(probability, int) or not 0 <= probability <= 100:
            raise WeatherAPIError("WeatherAPI returned invalid rain probability")

        probabilities.append(probability)

    if len(probabilities) != 24:
        raise WeatherAPIError("WeatherAPI did not return 24 hourly forecasts")

    return probabilities