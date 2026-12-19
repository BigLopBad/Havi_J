from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout, QHBoxLayout


class AICard(QFrame):
    """AI/prototype panel. Keeps the QLabel attributes used by the analyzer integration."""

    def __init__(self):
        super().__init__()
        self.setObjectName("insightPanel")

        root = QVBoxLayout(self)
        root.setContentsMargins(22, 20, 22, 20)
        root.setSpacing(14)

        header = QHBoxLayout()
        title_block = QVBoxLayout()
        title_block.setSpacing(3)

        title = QLabel("ATMOSPHERE INTELLIGENCE")
        title.setObjectName("eyebrow")
        subtitle = QLabel("Personal weather insights")
        subtitle.setObjectName("panelTitle")
        title_block.addWidget(title)
        title_block.addWidget(subtitle)

        self.status = QLabel("IN DEVELOPMENT")
        self.status.setObjectName("prototypeBadge")
        self.status.setAlignment(Qt.AlignmentFlag.AlignCenter)

        header.addLayout(title_block)
        header.addStretch()
        header.addWidget(self.status)
        root.addLayout(header)

        grid = QHBoxLayout()
        grid.setSpacing(12)

        self.feels_panel, self.feels = self._insight("FEELS LIKE", "--")
        self.recommendation_panel, self.recommendation = self._insight(
            "RECOMMENDATION", "Waiting for weather data"
        )
        self.wind_panel, self.wind = self._insight("WIND PROFILE", "--")
        self.summary_panel, self.summary = self._insight("CONDITION SUMMARY", "--")

        for panel in (
            self.feels_panel,
            self.recommendation_panel,
            self.wind_panel,
            self.summary_panel,
        ):
            grid.addWidget(panel, 1)
        root.addLayout(grid)

    @staticmethod
    def _insight(label: str, initial: str):
        panel = QFrame()
        panel.setObjectName("insightTile")
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(14, 12, 14, 12)
        layout.setSpacing(7)

        caption = QLabel(label)
        caption.setObjectName("metricCaption")
        value = QLabel(initial)
        value.setObjectName("insightValue")
        value.setWordWrap(True)
        value.setMinimumHeight(42)
        layout.addWidget(caption)
        layout.addWidget(value)
        return panel, value
