"""Headless render of the splash screen QML.

Run: QT_QPA_PLATFORM=offscreen .venv/bin/python scratch/shots/shoot_splash.py
"""

from __future__ import annotations

import os
import sys

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

SRC = os.path.join(os.path.dirname(__file__), "..", "..", "src", "stream_cheremsha")
OUT = os.path.join(os.path.dirname(__file__), "out")
os.makedirs(OUT, exist_ok=True)

from PySide6.QtCore import QUrl, Qt, QTimer
from PySide6.QtQuickControls2 import QQuickStyle
from PySide6.QtQuickWidgets import QQuickWidget
from PySide6.QtWidgets import QApplication


def main() -> None:
    QQuickStyle.setStyle("Basic")
    app = QApplication(sys.argv)
    view = QQuickWidget()
    view.setResizeMode(QQuickWidget.ResizeMode.SizeRootObjectToView)
    view.resize(640, 360)
    view.setSource(QUrl.fromLocalFile(os.path.join(SRC, "qml", "SplashScreen.qml")))
    root = view.rootObject()
    root.setProperty("statusText", "Завантаження макетів…")
    root.setProperty("tagline", "Керування живими стрімами")
    root.setProperty("progress", 0.62)
    view.show()
    app.processEvents()
    app.processEvents()
    view.grab().save(os.path.join(OUT, "splash.png"))
    QTimer.singleShot(60, app.quit)
    app.exec()


if __name__ == "__main__":
    main()
