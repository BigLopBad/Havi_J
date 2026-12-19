from PySide6.QtCore import QObject, Signal, Slot

from api.weather_api import get_weather

from api.weather_api import get_weather, get_forecast


class WeatherWorker(QObject):

    finished = Signal(dict)

    @Slot(str)
    def fetch(self, city):

        data = get_weather(city)

        self.finished.emit(data)

    @Slot(str)
    def fetch(self, city):

        weather = get_weather(city)
        forecast = get_forecast(city)

        self.finished.emit({
            "weather": weather,
            "forecast": forecast
        })