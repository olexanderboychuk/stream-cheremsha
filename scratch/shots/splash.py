from __future__ import annotations

import os
import sys

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src"))

from PySide6.QtCore import QTimer, QUrl
from PySide6.QtQuickWidgets import QQuickWidget
from PySide6.QtWidgets import QApplication

OUT = os.path.join(os.path.dirname(__file__), "out")
os.makedirs(OUT, exist_ok=True)

app = QApplication(sys.argv)
w = QQuickWidget()
w.setResizeMode(QQuickWidget.ResizeMode.SizeRootObjectToView)
w.setFixedWidth(1100)
w.setFixedHeight(700)
p = os.path.join(os.path.dirname(__file__), "..", "..", "src", "stream_cheremsha", "qml", "SplashScreen.qml")
w.setSource(QUrl.fromLocalFile(p))
w.show()


def shoot() -> None:
    w.grab().save(os.path.join(OUT, "splash.png"))
    app.quit()


QTimer.singleShot(600, shoot)
app.exec()
