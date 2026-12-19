from PySide6.QtCore import QUrl
from PySide6.QtMultimedia import QAudioOutput, QMediaPlayer
from PySide6.QtMultimediaWidgets import QVideoWidget
from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout


class VideoCard(QFrame):
    def __init__(self):
        super().__init__()
        self.setObjectName("videoPanel")
        self.current_video = ""

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(10)

        header = QLabel("ATMOSPHERIC VIEW")
        header.setObjectName("eyebrow")
        layout.addWidget(header)

        self.video = QVideoWidget(self)
        self.video.setMinimumHeight(270)
        self.video.setStyleSheet("background:#080f1b; border-radius:14px;")
        layout.addWidget(self.video, 1)

        self.caption = QLabel("Live visual • Ambient conditions")
        self.caption.setObjectName("mutedText")
        layout.addWidget(self.caption)

        self.player = QMediaPlayer(self)
        self.audio = QAudioOutput(self)
        self.audio.setVolume(0.0)
        self.player.setAudioOutput(self.audio)
        self.player.setVideoOutput(self.video)
        self.player.mediaStatusChanged.connect(self._loop_video)

    def play(self, source):
        if isinstance(source, str):
            url = QUrl.fromLocalFile(source)
            key = source
        else:
            url = source
            key = source.toString()

        if self.current_video == key:
            if self.player.playbackState() != QMediaPlayer.PlaybackState.PlayingState:
                self.player.play()
            return

        self.current_video = key
        self.player.setSource(url)
        self.player.play()

    def stop(self):
        self.player.stop()
        self.player.setSource(QUrl())

    def _loop_video(self, status):
        if status == QMediaPlayer.MediaStatus.EndOfMedia:
            self.player.setPosition(0)
            self.player.play()
