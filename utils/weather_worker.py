from PySide6.QtCore import QObject, Signal, Slot

from api.weather_api import get_forecast, get_weather


class WeatherWorker(QObject):
    finished = Signal(dict)

    @Slot(str)
    def fetch(self, city: str) -> None:
        weather = get_weather(city)

        if "error" in weather:
            self.finished.emit({
                "weather": weather,
                "forecast": {"error": "Forecast skipped because current weather failed."},
            })
            return

        forecast = get_forecast(city)
        self.finished.emit({
            "weather": weather,
            "forecast": forecast,
        })
