import pytest
import requests

from rain_window_finder.weatherapi import (
    WeatherAPIError,
    fetch_hourly_rain_probabilities,
)

def test_extracts_hourly_rain_probabilities(monkeypatch):
    fake_response = {
        "forecast": {
            "forecastday": [
                {
                    "hour": [{"chance_of_rain": value} for value in range(24)]
                }
            ]
        }
    }

    class FakeHTTPResponse:
        ok = True

        def json(self):
            return fake_response

    def fake_get(*args, **kwargs):
        return FakeHTTPResponse()

    monkeypatch.setattr("rain_window_finder.weatherapi.requests.get", fake_get)

    result = fetch_hourly_rain_probabilities(
        latitude=12.97,
        longitude=77.59,
        date="2026-08-19",
        api_key="fake-key",
    )

    assert result[:2] == [0, 1]


def test_malformed_api_data_raises_error(monkeypatch):
    class FakeHTTPResponse:
        ok = True

        def json(self):
            return {"unexpected": "data"}

    monkeypatch.setattr(
        "rain_window_finder.weatherapi.requests.get",
        lambda *args, **kwargs: FakeHTTPResponse(),
    )

    with pytest.raises(WeatherAPIError):
        fetch_hourly_rain_probabilities(
            latitude=12.97,
            longitude=77.59,
            date="2026-08-19",
            api_key="fake-key",
        )

def test_network_failure_raises_error(monkeypatch):
    def fake_get(*args, **kwargs):
        raise requests.RequestException()

    monkeypatch.setattr(
        "rain_window_finder.weatherapi.requests.get",
        fake_get,
    )

    with pytest.raises(WeatherAPIError):
        fetch_hourly_rain_probabilities(
            latitude=12.97,
            longitude=77.59,
            date="2026-08-19",
            api_key="fake-key",
        )