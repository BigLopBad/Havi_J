from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
)


class ErrorDialog(QDialog):
    """Custom dark-themed error dialog for Havi J."""

    def __init__(
        self,
        title: str,
        message: str,
        category: str = "SYSTEM",
        parent=None,
    ):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setModal(True)
        self.setFixedWidth(440)
        self.setObjectName("errorDialog")
        self.setStyleSheet("""
            QDialog {
                background: #0b1422;
                border: 1px solid #2b4058;
                border-radius: 18px;
            }
            QFrame#dialogSurface {
                background: #111f31;
                border: 1px solid #263c54;
                border-radius: 16px;
            }
            QLabel { color: #edf4ff; }
            QLabel#warningMark {
                color: #ffbd75;
                background: #392b20;
                border: 1px solid #6c4b2d;
                border-radius: 25px;
                font-size: 25px;
                font-weight: 800;
                min-width: 50px;
                max-width: 50px;
                min-height: 50px;
                max-height: 50px;
            }
            QLabel#eyebrow {
                color: #e7a968;
                font-size: 9px;
                font-weight: 800;
                letter-spacing: 2px;
            }
            QLabel#dialogTitle {
                color: #f4f7fc;
                font-size: 20px;
                font-weight: 750;
            }
            QLabel#dialogMessage {
                color: #a9bacd;
                font-size: 13px;
                line-height: 1.4;
            }
            QLabel#category {
                color: #e7b779;
                background: #30291f;
                border: 1px solid #58452d;
                border-radius: 8px;
                padding: 5px 9px;
                font-size: 9px;
                font-weight: 800;
            }
            QPushButton#closeButton {
                color: #07151c;
                background: #65d8cd;
                border: none;
                border-radius: 10px;
                padding: 10px 22px;
                font-weight: 800;
                min-width: 90px;
            }
            QPushButton#closeButton:hover { background: #8ce9df; }
        """)

        outer = QVBoxLayout(self)
        outer.setContentsMargins(10, 10, 10, 10)

        surface = QFrame()
        surface.setObjectName("dialogSurface")
        layout = QVBoxLayout(surface)
        layout.setContentsMargins(24, 24, 24, 22)
        layout.setSpacing(16)

        header = QHBoxLayout()
        header.setSpacing(14)

        mark = QLabel("!")
        mark.setObjectName("warningMark")
        mark.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header.addWidget(mark, 0, Qt.AlignmentFlag.AlignTop)

        heading = QVBoxLayout()
        heading.setSpacing(5)

        eyebrow = QLabel("SOMETHING NEEDS ATTENTION")
        eyebrow.setObjectName("eyebrow")

        title_label = QLabel(title)
        title_label.setObjectName("dialogTitle")
        title_label.setWordWrap(True)

        heading.addWidget(eyebrow)
        heading.addWidget(title_label)
        header.addLayout(heading, 1)
        layout.addLayout(header)

        message_label = QLabel(message)
        message_label.setObjectName("dialogMessage")
        message_label.setWordWrap(True)
        message_label.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse
        )
        layout.addWidget(message_label)

        footer = QHBoxLayout()
        category_label = QLabel(category.upper())
        category_label.setObjectName("category")
        footer.addWidget(category_label)
        footer.addStretch()

        close_button = QPushButton("GOT IT")
        close_button.setObjectName("closeButton")
        close_button.setCursor(Qt.CursorShape.PointingHandCursor)
        close_button.clicked.connect(self.accept)
        footer.addWidget(close_button)

        layout.addLayout(footer)
        outer.addWidget(surface)

        self.setStyleSheet(self.styleSheet() + """
            QDialog#errorDialog { background: #0b1422; }
        """)

    @staticmethod
    def show_error(parent, title: str, message: str, category: str = "SYSTEM"):
        dialog = ErrorDialog(title, message, category, parent)
        dialog.exec()
