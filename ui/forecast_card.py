from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QLabel, QHBoxLayout, QVBoxLayout


class ForecastItem(QFrame):
    def __init__(self):
        super().__init__()
        self.setObjectName("forecastItem")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 14, 12, 14)
        layout.setSpacing(9)

        self.day = QLabel("--")
        self.day.setObjectName("forecastDay")
        self.day.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.icon = QLabel("·")
        self.icon.setObjectName("forecastIcon")
        self.icon.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.temp = QLabel("--°C")
        self.temp.setObjectName("forecastTemp")
        self.temp.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(self.day)
        layout.addWidget(self.icon)
        layout.addWidget(self.temp)


class ForecastCard(QFrame):
    def __init__(self):
        super().__init__()
        self.setObjectName("forecastPanel")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(22, 18, 22, 20)
        layout.setSpacing(14)

        heading = QHBoxLayout()
        title = QLabel("THE NEXT FIVE DAYS")
        title.setObjectName("eyebrow")
        note = QLabel("5-day outlook")
        note.setObjectName("mutedText")
        heading.addWidget(title)
        heading.addStretch()
        heading.addWidget(note)
        layout.addLayout(heading)

        row = QHBoxLayout()
        row.setSpacing(10)
        self.items = []
        for _ in range(5):
            item = ForecastItem()
            self.items.append(item)
            row.addWidget(item, 1)
        layout.addLayout(row)
