from PySide6.QtWidgets import QFrame, QVBoxLayout
from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput
from PySide6.QtMultimediaWidgets import QVideoWidget
from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput


class VideoCard(QFrame):

    def __init__(self):
        super().__init__()

        self.current_video = ""

        layout = QVBoxLayout(self)

        self.player = QMediaPlayer()

        self.player.mediaStatusChanged.connect(
            self._loop_video
        )

        self.video = QVideoWidget()

        self.player.setVideoOutput(self.video)

        layout.addWidget(self.video)

        self.audio = QAudioOutput()
        self.audio.setVolume(0)

        self.player.setAudioOutput(self.audio)

    def _loop_video(self, status):

        if status == QMediaPlayer.MediaStatus.EndOfMedia:
            self.player.setPosition(0)
            self.player.play()