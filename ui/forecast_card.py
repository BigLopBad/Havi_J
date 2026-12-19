from PySide6.QtWidgets import (
    QFrame,
    QLabel,
    QHBoxLayout,
    QVBoxLayout
)


class ForecastItem(QFrame):

    def __init__(self):
        super().__init__()

        self.setStyleSheet("""
        QFrame{
            background:#273449;
            border-radius:12px;
        }

        QLabel{
            color:white;
        }
        """)

        layout = QVBoxLayout(self)

        self.day = QLabel("--")

        self.icon = QLabel("☀️")

        self.temp = QLabel("--°C")

        self.day.setStyleSheet("font-size:18px;")
        self.icon.setStyleSheet("font-size:32px;")
        self.temp.setStyleSheet("font-size:20px;font-weight:bold;")

        layout.addWidget(self.day)
        layout.addWidget(self.icon)
        layout.addWidget(self.temp)


class ForecastCard(QFrame):

    def __init__(self):
        super().__init__()

        self.setStyleSheet("""
        QFrame{
            background:#1f2937;
            border-radius:18px;
        }
        """)

        layout = QVBoxLayout(self)

        title = QLabel("5-Day Forecast")
        title.setStyleSheet("""
        color:white;
        font-size:22px;
        font-weight:bold;
        """)

        layout.addWidget(title)

        row = QHBoxLayout()

        self.items = []

        for _ in range(5):

            item = ForecastItem()

            self.items.append(item)

            row.addWidget(item)

        layout.addLayout(row)