from pathlib import Path

from PySide6.QtCore import Qt, QThread, QTimer, QUrl, Signal
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from ai.analyzer import WeatherAnalyzer
from data.history import save_weather
from ui.ai_card import AICard
from ui.forecast_card import ForecastCard
from ui.error_dialog import ErrorDialog
from ui.video_card import VideoCard
from ui.weather_card import WeatherCard
from utils.weather_worker import WeatherWorker


PROJECT_ROOT = Path(__file__).resolve().parents[1]

APP_STYLE = """
QMainWindow, QWidget#pageRoot { background: #09111f; }
QScrollArea { border: none; background: transparent; }
QLabel { color: #edf4ff; }
QFrame#topBar, QFrame#weatherHero, QFrame#videoPanel,
QFrame#insightPanel, QFrame#forecastPanel {
    background: #111e30;
    border: 1px solid #1c3048;
    border-radius: 20px;
}
QFrame#weatherHero { border: 1px solid #24435a; }
QFrame#metricTile, QFrame#insightTile, QFrame#forecastItem {
    background: #17283d;
    border: 1px solid #233b54;
    border-radius: 14px;
}
QLabel#brandMark {
    color: #5eead4;
    font-size: 20px;
    font-weight: 900;
    letter-spacing: 2px;
}
QLabel#appTitle { color: #f2f7ff; font-size: 23px; font-weight: 700; }
QLabel#eyebrow {
    color: #67d9d0;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2px;
}
QLabel#mutedText { color: #8da3bb; font-size: 12px; }
QLabel#cityName { color: #f4f8ff; font-size: 22px; font-weight: 700; }
QLabel#weatherIcon { color: #9be8e0; font-size: 56px; }
QLabel#temperature { color: #f4f8ff; font-size: 76px; font-weight: 800; }
QLabel#temperatureUnit { color: #75d9d0; font-size: 26px; font-weight: 700; }
QLabel#metricGlyph { color: #67d9d0; font-size: 16px; }
QLabel#metricCaption { color: #8da3bb; font-size: 9px; font-weight: 800; letter-spacing: 1px; }
QLabel#metricValue { color: #f0f6ff; font-size: 17px; font-weight: 700; }
QLabel#panelTitle { color: #f0f6ff; font-size: 18px; font-weight: 700; }
QLabel#insightValue { color: #e7f0fc; font-size: 13px; font-weight: 600; }
QLabel#prototypeBadge {
    color: #f4c779; background: #3b3020; border: 1px solid #70552d;
    border-radius: 9px; padding: 7px 10px; font-size: 9px; font-weight: 800;
}
QLabel#forecastDay { color: #9cb0c7; font-size: 11px; font-weight: 700; }
QLabel#forecastIcon { color: #7ce1d8; font-size: 24px; }
QLabel#forecastTemp { color: #f4f8ff; font-size: 18px; font-weight: 800; }
QFrame#softSeparator { background: #294158; border: none; }
QLineEdit#citySearch {
    color: #eff6ff; background: #17283d; border: 1px solid #29445e;
    border-radius: 12px; padding: 11px 14px; min-width: 210px; font-size: 13px;
}
QLineEdit#citySearch:focus { border: 1px solid #55cfc4; }
QPushButton#searchButton {
    color: #07151c; background: #65d8cd; border: none; border-radius: 12px;
    padding: 10px 18px; font-weight: 800;
}
QPushButton#searchButton:hover { background: #8ce9df; }
QPushButton#searchButton:disabled { background: #35515b; color: #9db2b7; }
QLabel#statusLine { color: #7891aa; font-size: 11px; padding: 2px 4px; }
"""


class MainWindow(QMainWindow):
    request_weather = Signal(str)

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Havi J | Weather Observatory")
        self.resize(1360, 900)
        self.setMinimumSize(920, 680)
        self.setStyleSheet(APP_STYLE)

        self._request_in_progress = False
        self._last_city = ""

        scroll = QScrollArea(self)
        scroll.setWidgetResizable(True)
        self.setCentralWidget(scroll)

        page = QWidget()
        page.setObjectName("pageRoot")
        scroll.setWidget(page)

        root = QVBoxLayout(page)
        root.setContentsMargins(30, 24, 30, 24)
        root.setSpacing(16)

        # Header
        top = QFrame()
        top.setObjectName("topBar")
        top_layout = QHBoxLayout(top)
        top_layout.setContentsMargins(20, 15, 20, 15)
        top_layout.setSpacing(12)

        brand = QLabel("H/")
        brand.setObjectName("brandMark")
        title_block = QVBoxLayout()
        title_block.setSpacing(2)
        title = QLabel("Weather Observatory")
        title.setObjectName("appTitle")
        subtitle = QLabel("A clearer view of the atmosphere")
        subtitle.setObjectName("mutedText")
        title_block.addWidget(title)
        title_block.addWidget(subtitle)

        top_layout.addWidget(brand)
        top_layout.addLayout(title_block)
        top_layout.addStretch()

        self.search = QLineEdit()
        self.search.setObjectName("citySearch")
        self.search.setPlaceholderText("Search city · e.g. Shiraz")
        self.search.returnPressed.connect(self.search_weather)

        self.search_button = QPushButton("EXPLORE")
        self.search_button.setObjectName("searchButton")
        self.search_button.clicked.connect(self.search_weather)

        top_layout.addWidget(self.search)
        top_layout.addWidget(self.search_button)
        root.addWidget(top)

        # Main weather + atmospheric video
        hero_row = QHBoxLayout()
        hero_row.setSpacing(16)

        self.weather_card = WeatherCard()
        self.weather_card.setMinimumWidth(450)
        self.weather_card.setMinimumHeight(390)

        self.video_card = VideoCard()
        self.video_card.setMinimumWidth(300)
        self.video_card.setMinimumHeight(390)

        hero_row.addWidget(self.weather_card, 3)
        hero_row.addWidget(self.video_card, 2)
        root.addLayout(hero_row)

        self.ai_card = AICard()
        root.addWidget(self.ai_card)

        self.forecast = ForecastCard()
        root.addWidget(self.forecast)

        footer = QHBoxLayout()
        self.status_label = QLabel("READY  /  Search a city to begin")
        self.status_label.setObjectName("statusLine")
        footer.addWidget(self.status_label)
        footer.addStretch()
        signature = QLabel("HAVI J  •  ATMOSPHERIC DATA")
        signature.setObjectName("statusLine")
        footer.addWidget(signature)
        root.addLayout(footer)

        self.loading_timer = QTimer(self)
        self.loading_timer.setInterval(320)
        self.loading_timer.timeout.connect(self.update_search_animation)
        self.loading_dots = 0

        self.thread = QThread(self)
        self.worker = WeatherWorker()
        self.worker.moveToThread(self.thread)
        self.request_weather.connect(
            self.worker.fetch, Qt.ConnectionType.QueuedConnection
        )
        self.worker.finished.connect(
            self.on_weather_received, Qt.ConnectionType.QueuedConnection
        )
        self.thread.finished.connect(self.worker.deleteLater)
        self.thread.start()

    def search_weather(self):
        if self._request_in_progress:
            return

        city = self.search.text().strip()
        if not city:
            self.status_label.setText("READY  /  Enter a city name first")
            return

        self._last_city = city
        self._request_in_progress = True
        self.search.setReadOnly(True)
        self.search_button.setEnabled(False)
        self.search_button.setText("LOADING")
        self.loading_dots = 0
        self.loading_timer.start()
        self.status_label.setText(f"CONNECTING  /  Fetching atmospheric data for {city}")
        self.request_weather.emit(city)

    def update_search_animation(self):
        self.loading_dots = (self.loading_dots + 1) % 4
        self.search.setPlaceholderText("Searching" + "." * self.loading_dots)

    def stop_search_animation(self):
        self.loading_timer.stop()
        self.search.setReadOnly(False)
        self.search.setPlaceholderText("Search city · e.g. Shiraz")
        self.search.setText(self._last_city)
        self.search_button.setEnabled(True)
        self.search_button.setText("EXPLORE")
        self._request_in_progress = False

    def on_weather_received(self, result: dict):
        self.stop_search_animation()

        weather = result.get("weather", {}) if isinstance(result, dict) else {}
        forecast = result.get("forecast", {}) if isinstance(result, dict) else {}

        if not isinstance(weather, dict) or "error" in weather:
            message = weather.get("error", "Could not load weather data.")
            self.status_label.setText(f"REQUEST FAILED  /  {message}")
            ErrorDialog.show_error(self, "Weather request failed", message, "CONNECTION")
            return

        try:
            self.update_weather(weather)
        except (KeyError, IndexError, TypeError, ValueError) as exc:
            message = f"Incomplete weather response: {exc}"
            self.status_label.setText(f"DATA ERROR  /  {message}")
            ErrorDialog.show_error(self, "Invalid weather data", message, "DATA")
            return

        if isinstance(forecast, dict) and "error" not in forecast:
            self.update_forecast(forecast)
            self.status_label.setText(
                f"UPDATED  /  {weather.get('name', self._last_city)}"
            )
        else:
            self.clear_forecast()
            self.status_label.setText(
                "PARTIAL UPDATE  /  Current conditions loaded; forecast unavailable"
            )

    def update_weather(self, data: dict):
        main = data["main"]
        weather_info = data["weather"][0]
        condition = weather_info["main"]

        self.weather_card.city.setText(data.get("name", self._last_city))
        self.weather_card.temp.setText(f"{round(main['temp'])}°")
        self.weather_card.desc.setText(
            weather_info.get("description", condition).capitalize()
        )
        self.weather_card.set_metric_values(
            f"{main['humidity']}%",
            f"{data['wind']['speed']} m/s",
            f"{main['pressure']} hPa",
        )

        self.set_weather_icon(condition)
        self.play_weather_video(condition)

        # AI is intentionally left as a prototype while its implementation evolves.
        insight = WeatherAnalyzer.analyze(data)
        self.ai_card.feels.setText(insight.get("feels", "--"))
        self.ai_card.recommendation.setText(
            insight.get("recommendation", "Insight unavailable")
        )
        self.ai_card.wind.setText(insight.get("wind", "--"))
        self.ai_card.summary.setText(insight.get("summary", "--"))

        save_weather(data)

    def set_weather_icon(self, condition: str):
        icon_files = {
            "Clear": "clear.png",
            "Clouds": "clouds.png",
            "Rain": "rain.png",
            "Drizzle": "rain.png",
            "Snow": "snow.png",
            "Thunderstorm": "thunder.gif",
            "Mist": "mist.png",
            "Fog": "mist.png",
            "Haze": "mist.png",
        }
        path = PROJECT_ROOT / "assets" / "icons" / icon_files.get(condition, "clouds.png")
        pixmap = QPixmap(str(path))
        if not pixmap.isNull():
            self.weather_card.icon.setPixmap(
                pixmap.scaled(
                    104, 104,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation,
                )
            )
        else:
            self.weather_card.icon.setText("◌")

    def play_weather_video(self, condition: str):
        video_files = {
            "Clear": "clear.mp4",
            "Clouds": "clouds.mp4",
            "Rain": "rain.mp4",
            "Drizzle": "rain.mp4",
            "Snow": "snow.mp4",
            "Thunderstorm": "rain.mp4",
            "Mist": "mist.mp4",
            "Fog": "mist.mp4",
            "Haze": "mist.mp4",
        }
        path = PROJECT_ROOT / "assets" / "videos" / video_files.get(condition, "clouds.mp4")
        if path.exists():
            self.video_card.play(QUrl.fromLocalFile(str(path)))
        else:
            self.video_card.caption.setText(f"Visual asset unavailable · {path.name}")

    def update_forecast(self, data: dict):
        entries = data.get("list", [])
        daily = {}
        for item in entries:
            stamp = item.get("dt_txt", "")
            date = stamp.split(" ")[0]
            if not date:
                continue
            if date not in daily or "12:00:00" in stamp:
                daily[date] = item

        selected = list(daily.values())[:5]
        for index, widget in enumerate(self.forecast.items):
            if index >= len(selected):
                widget.day.setText("--")
                widget.temp.setText("--°C")
                widget.icon.setText("·")
                continue

            item = selected[index]
            widget.day.setText(item.get("dt_txt", "--")[:10])
            widget.temp.setText(f"{round(item['main']['temp'])}°C")
            widget.icon.setText(item["weather"][0].get("main", "·"))

    def clear_forecast(self):
        for widget in self.forecast.items:
            widget.day.setText("--")
            widget.temp.setText("--°C")
            widget.icon.setText("·")

    def closeEvent(self, event):
        self.loading_timer.stop()
        self.video_card.stop()
        if self.thread.isRunning():
            self.thread.quit()
            if not self.thread.wait(22000):
                self.thread.wait()
        event.accept()
