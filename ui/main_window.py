from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QLineEdit
)

from PySide6.QtCore import Qt, QThread, Signal, QUrl
from PySide6.QtGui import QPixmap

from PySide6.QtMultimedia import QAudioOutput

from ui.card import Card
from ui.weather_card import WeatherCard
from ui.video_card import VideoCard

from utils.weather_worker import WeatherWorker

from ai.analyzer import WeatherAnalyzer

from data.history import save_weather

from PySide6.QtCore import QTimer

class MainWindow(QMainWindow):

    request_weather = Signal(str)

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Weather AI")
        self.resize(1450, 900)


        self.setStyleSheet("""
        QMainWindow{
            background:#111827;
        }

        QLineEdit{
            background:#1f2937;
            color:white;
            border:none;
            border-radius:12px;
            padding:10px;
            font-size:15px;
        }

        QLabel{
            color:white;
        }
        """)


        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QVBoxLayout(central)


        # Header
        header = QHBoxLayout()

        title = QLabel("Weather AI Dashboard")
        title.setStyleSheet(
            "font-size:30px;font-weight:bold;"
        )


        self.search = QLineEdit()
        self.search.setPlaceholderText(
            "Search city..."
        )

        self.search.returnPressed.connect(
            self.search_weather
        )

        self.loading_timer = QTimer(self)
        self.loading_timer.timeout.connect(
            self.update_search_animation
        )
        self.loading_dots = 0


        header.addWidget(title)
        header.addStretch()
        header.addWidget(self.search)

        main_layout.addLayout(header)



        # Middle

        middle = QHBoxLayout()


        self.weather_card = WeatherCard()
        self.weather_card.setMinimumHeight(350)


        self.video_card = VideoCard()
        self.video_card.setMinimumHeight(350)


        middle.addWidget(
            self.weather_card,
            2
        )

        middle.addWidget(
            self.video_card,
            1
        )


        main_layout.addLayout(middle)



        # AI
        from ui.ai_card import AICard

        self.ai_card = AICard()

        main_layout.addWidget(self.ai_card)



        # Forecast

        from ui.forecast_card import ForecastCard

        self.forecast = ForecastCard()

        main_layout.addWidget(self.forecast)



        # Weather Thread

        self.thread = QThread()

        self.worker = WeatherWorker()

        self.worker.moveToThread(
            self.thread
        )


        self.request_weather.connect(
            self.worker.fetch
        )


        self.worker.finished.connect(
            self.on_weather_received
        )


        self.thread.start()



    def search_weather(self):

        city = self.search.text().strip()

        if not city:
            return
        
        self.last_city = city
        
        self.start_search_animation()

        self.request_weather.emit(city)



    def on_weather_received(self, data):

        self.stop_search_animation(
            self.last_city
        )

        weather = data["weather"]

        if "error" in weather:
            print(weather["error"])
            return

        self.update_weather(weather)

        self.update_forecast(
            data["forecast"]
        )


    def update_weather(self, data):

        self.weather_card.city.setText(
            f"City : {data['name']}"
        )


        self.weather_card.temp.setText(
            f"Temperature : {data['main']['temp']} °C"
        )


        self.weather_card.desc.setText(
            f"Condition : {data['weather'][0]['description']}"
        )


        condition = data["weather"][0]["main"]


        self.set_weather_icon(
            condition
        )


        self.play_weather_video(
            condition
        )


        self.weather_card.humidity.setText(
            f"Humidity : {data['main']['humidity']} %"
        )


        self.weather_card.wind.setText(
            f"Wind : {data['wind']['speed']} m/s"
        )


        self.weather_card.pressure.setText(
            f"Pressure : {data['main']['pressure']} hPa"
        )


        result = WeatherAnalyzer.analyze(data)

        self.ai_card.feels.setText(result["feels"])

        self.ai_card.recommendation.setText(
        result["recommendation"]
        )

        self.ai_card.wind.setText(
        result["wind"]
        )

        self.ai_card.summary.setText(
        result["summary"]
        )

        save_weather(data)



    def set_weather_icon(self, condition):

        icons = {

            "Clear":
            "assets/icons/clear.png",

            "Clouds":
            "assets/icons/clouds.png",

            "Rain":"assets/icons/rain.png","Snow":
            "assets/icons/snow.png",

            "Thunderstorm":
            "assets/icons/thunder.gif",

            "Mist":
            "assets/icons/mist.png"

        }


        path = icons.get(
            condition,
            "assets/icons/clouds.png"
        )


        pixmap = QPixmap(path)


        self.weather_card.icon.setPixmap(
            pixmap.scaled(100,100)
        )



    def play_weather_video(self, condition):


        videos = {

            "Clear":
            "assets/videos/clear.mp4",

            "Clouds":
            "assets/videos/clouds.mp4",

            "Rain":
            "assets/videos/rain.mp4",

            "Snow":
            "assets/videos/snow.mp4",

            "Thunderstorm":
            "assets/videos/thunder.mp4",

            "Mist":
            "assets/videos/mist.mp4"

        }


        path = videos.get(
            condition,
            "assets/videos/clouds.mp4"
        )

        if self.video_card.current_video == path:
            return
        
        self.video_card.current_video = path


        self.video_card.player.setSource(
            QUrl.fromLocalFile(path)
        )


        self.video_card.player.play()

    def update_forecast(self, data):

        if "error" in data:
            return

        days = []

        for item in data["list"]:

            if "12:00:00" in item["dt_txt"]:
                days.append(item)

        days = days[:5]

        for widget, day in zip(self.forecast.items, days):

            widget.day.setText(
                day["dt_txt"][:10]
            )

            widget.temp.setText(
                f"{round(day['main']['temp'])}°C"
            )

            widget.icon.setText(
                day["weather"][0]["main"]
            )

    def start_search_animation(self):

        self.loading_dots = 0 

        self.search.setReadOnly(True)

        self.search.setText("Searching")

        self.loading_timer.start(300)

    def update_search_animation(self):

        self.loading_dots += 1

        if self.loading_dots > 3:
            self.loading_dots = 1

        dots = "." * self.loading_dots

        self.search.setText(
             f"Searching{dots}"
        )

    def stop_search_animation(self, city):

        self.loading_timer.stop()

        self.search.setReadOnly(False)

        self.search.setText(city)