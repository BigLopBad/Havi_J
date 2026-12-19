from PySide6.QtWidgets import (
    QFrame,
    QLabel,
    QGridLayout,
    QVBoxLayout
)


class AICard(QFrame):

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

        title = QLabel("🤖 AI Insight")
        title.setStyleSheet(
            "font-size:24px;font-weight:bold;"
        )

        layout.addWidget(title)

        grid = QGridLayout()

        self.feels = QLabel("--")
        self.recommendation = QLabel("--")
        self.wind = QLabel("--")
        self.summary = QLabel("--")

        grid.addWidget(QLabel("Feels Like"),0,0)
        grid.addWidget(self.feels,0,1)

        grid.addWidget(QLabel("Recommendation"),1,0)
        grid.addWidget(self.recommendation,1,1)

        grid.addWidget(QLabel("Wind"),2,0)
        grid.addWidget(self.wind,2,1)

        grid.addWidget(QLabel("Summary"),3,0)
        grid.addWidget(self.summary,3,1)

        layout.addLayout(grid)