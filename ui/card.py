from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout


class Card(QFrame):
    def __init__(self, title):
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

        self.layout = QVBoxLayout(self)

        self.title = QLabel(title)
        self.title.setStyleSheet(
            "font-size:22px;font-weight:bold;"
        )

        self.layout.addWidget(self.title)
        self.layout.addStretch()