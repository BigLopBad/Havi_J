from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout

class WeatherCard(QFrame):
    def __init__(self):
        super().__init__()

        self.setStyleSheet("""
        QFrame{
            background:#1f2937;
            border-radius:18px;
        }

        QLabel{
            color:white;
        }
        """)

        layout = QVBoxLayout(self)

        title = QLabel("Current Weather")
        title.setStyleSheet("font-size:22px;font-weight:bold;")

        self.city = QLabel("City : -")
        self.icon = QLabel()
        self.icon.setFixedSize(120,120)
        self.temp = QLabel("Temperature : -")
        self.desc = QLabel("Condition : -")
        self.humidity = QLabel("Humidity : -")
        self.wind = QLabel("Wind : -")
        self.pressure = QLabel("Pressure : -")

        for w in [
            self.icon,
            title,
            self.city,
            self.temp,
            self.desc,
            self.humidity,
            self.wind,
            self.pressure,
        ]:
            w.setStyleSheet("font-size:18px;")
            layout.addWidget(w)

        layout.addStretch()