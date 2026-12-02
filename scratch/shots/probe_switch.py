"""Probe: paint the switch into a QImage vs. grabbing a shown widget."""

import os
import sys

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
sys.path.insert(0, "src")

from PySide6.QtCore import QEventLoop as QtEventLoop, Qt
from PySide6.QtGui import QImage, QPainter
from PySide6.QtWidgets import QApplication

from stream_cheremsha.ui.cheremsha_switch import CheremshaSwitch

app = QApplication(sys.argv)
sw = CheremshaSwitch()
sw.resize(40, 22)
sw.setChecked(True)

mode = sys.argv[1] if len(sys.argv) > 1 else "image"
if mode == "image":
    img = QImage(40, 22, QImage.Format.Format_RGB32)
    img.fill(Qt.GlobalColor.black)
    sw.render(img)  # renders the widget into a paint device without showing it
    print("image pixel center:", img.pixelColor(20, 11).name())
    print("image pixel knob:", img.pixelColor(37, 11).name())
    print("image pixel edge:", img.pixelColor(1, 11).name())
else:
    sw.show()
    app.processEvents(QtEventLoop.ProcessEventsFlag.AllEvents, 200)
    pm = sw.grab()
    print("grab center:", pm.toImage().pixelColor(20, 11).name())
