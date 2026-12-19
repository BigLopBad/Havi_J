from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout, QHBoxLayout, QWidget


class MetricTile(QFrame):
    def __init__(self, label: str, value: str, symbol: str):
        super().__init__()
        self.setObjectName("metricTile")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 12, 14, 12)
        layout.setSpacing(5)

        top = QHBoxLayout()
        glyph = QLabel(symbol)
        glyph.setObjectName("metricGlyph")
        caption = QLabel(label.upper())
        caption.setObjectName("metricCaption")
        top.addWidget(glyph)
        top.addWidget(caption)
        top.addStretch()
        layout.addLayout(top)

        self.value_label = QLabel(value)
        self.value_label.setObjectName("metricValue")
        layout.addWidget(self.value_label)


class WeatherCard(QFrame):
    """Large current-conditions panel. Public label attributes are kept for MainWindow compatibility."""

    def __init__(self):
        super().__init__()
        self.setObjectName("weatherHero")

        root = QVBoxLayout(self)
        root.setContentsMargins(26, 24, 26, 22)
        root.setSpacing(18)

        eyebrow = QLabel("CURRENT CONDITIONS")
        eyebrow.setObjectName("eyebrow")
        root.addWidget(eyebrow)

        heading = QHBoxLayout()
        heading.setSpacing(16)

        location_block = QVBoxLayout()
        location_block.setSpacing(4)
        self.city = QLabel("Waiting for a location")
        self.city.setObjectName("cityName")
        self.desc = QLabel("Search for a city to see its weather")
        self.desc.setObjectName("mutedText")
        location_block.addWidget(self.city)
        location_block.addWidget(self.desc)

        heading.addLayout(location_block, 1)

        self.icon = QLabel("◌")
        self.icon.setObjectName("weatherIcon")
        self.icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.icon.setFixedSize(116, 116)
        heading.addWidget(self.icon)
        root.addLayout(heading)

        temperature_row = QHBoxLayout()
        temperature_row.setSpacing(8)
        self.temp = QLabel("--°")
        self.temp.setObjectName("temperature")
        temperature_row.addWidget(self.temp, 0, Qt.AlignmentFlag.AlignVCenter)

        unit = QLabel("C")
        unit.setObjectName("temperatureUnit")
        temperature_row.addWidget(unit, 0, Qt.AlignmentFlag.AlignBottom)
        temperature_row.addStretch()
        root.addLayout(temperature_row)

        separator = QFrame()
        separator.setObjectName("softSeparator")
        separator.setFixedHeight(1)
        root.addWidget(separator)

        metrics = QHBoxLayout()
        metrics.setSpacing(10)

        self.humidity_tile = MetricTile("Humidity", "-- %", "◉")
        self.wind_tile = MetricTile("Wind", "-- m/s", "↗")
        self.pressure_tile = MetricTile("Pressure", "-- hPa", "⌁")

        metrics.addWidget(self.humidity_tile)
        metrics.addWidget(self.wind_tile)
        metrics.addWidget(self.pressure_tile)
        root.addLayout(metrics)

        # Compatibility labels: MainWindow updates these attributes directly.
        # They remain available but are hidden because the values are shown in tiles.
        self.humidity = QLabel("-- %")
        self.wind = QLabel("-- m/s")
        self.pressure = QLabel("-- hPa")
        for label in (self.humidity, self.wind, self.pressure):
            label.hide()

    def set_metric_values(self, humidity: str, wind: str, pressure: str):
        self.humidity.setText(humidity)
        self.wind.setText(wind)
        self.pressure.setText(pressure)
        self.humidity_tile.value_label.setText(humidity)
        self.wind_tile.value_label.setText(wind)
        self.pressure_tile.value_label.setText(pressure)
