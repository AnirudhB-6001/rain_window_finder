import sys

import pytest

from rain_window_finder.cli import main


def test_missing_api_key(monkeypatch):
    monkeypatch.delenv("WEATHERAPI_API_KEY", raising=False)

    monkeypatch.setattr(
        "rain_window_finder.cli.load_dotenv",
        lambda: None,
    )

    monkeypatch.setattr(
        sys,
        "argv",
        [
            "rain_window_finder",
            "--latitude",
            "12.97",
            "--longitude",
            "77.59",
            "--date",
            "2026-08-19",
            "--threshold",
            "30",
        ],
    )

    with pytest.raises(SystemExit) as exc:
        main()

    assert exc.value.code == 2


def test_prints_rain_window(monkeypatch, capsys):
    monkeypatch.setenv("WEATHERAPI_API_KEY", "fake-key")

    monkeypatch.setattr(
        sys,
        "argv",
        [
            "rain_window_finder",
            "--latitude",
            "12.97",
            "--longitude",
            "77.59",
            "--date",
            "2026-08-19",
            "--threshold",
            "30",
        ],
    )

    monkeypatch.setattr(
        "rain_window_finder.cli.fetch_hourly_rain_probabilities",
        lambda **kwargs: [70, 20, 10, 80, 90],
    )

    main()

    captured = capsys.readouterr()

    assert "01:00-03:00" in captured.out


def test_prints_no_window(monkeypatch, capsys):
    monkeypatch.setenv("WEATHERAPI_API_KEY", "fake-key")

    monkeypatch.setattr(
        sys,
        "argv",
        [
            "rain_window_finder",
            "--latitude",
            "12.97",
            "--longitude",
            "77.59",
            "--date",
            "2026-08-19",
            "--threshold",
            "30",
        ],
    )

    monkeypatch.setattr(
        "rain_window_finder.cli.fetch_hourly_rain_probabilities",
        lambda **kwargs: [80, 90, 70, 60],
    )

    main()

    captured = capsys.readouterr()

    assert "No rain window found" in captured.out