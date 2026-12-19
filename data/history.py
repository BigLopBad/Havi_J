import csv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
HISTORY_FILE = PROJECT_ROOT / "data" / "weather_history.csv"

FIELDNAMES = [
    "City",
    "Temperature",
    "Humidity",
    "Pressure",
    "Wind",
    "Condition",
]


def save_weather(data: dict) -> None:
    """Append one valid current-weather observation to the history CSV."""
    try:
        main = data["main"]
        wind = data["wind"]
        weather = data["weather"][0]
        row = [
            data["name"],
            main["temp"],
            main["humidity"],
            main["pressure"],
            wind["speed"],
            weather["main"],
        ]
    except (KeyError, IndexError, TypeError):
        return

    HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)
    file_exists = HISTORY_FILE.exists() and HISTORY_FILE.stat().st_size > 0

    with HISTORY_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(FIELDNAMES)
        writer.writerow(row)
