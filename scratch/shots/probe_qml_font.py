"""Does the QML `uiFont` string resolve to the bundled face?

QML `font.family` takes one family name; `uiFont` is a stack. The probe renders one Text with the
stack and one with DejaVu, and counts ink: equal counts mean the stack is not matching Plex.
"""

import tempfile
from pathlib import Path

from PySide6.QtCore import QEventLoop, QUrl, QSize, Qt, QRect
from PySide6.QtGui import QColor, QFont, QImage, QPainter
from PySide6.QtQuick import QQuickItem
from PySide6.QtQuickWidgets import QQuickWidget
from PySide6.QtWidgets import QApplication

from stream_cheremsha.paths import stream_cheremsha_root
from stream_cheremsha.ui.palette import palette
from stream_cheremsha.ui.ui_font import UI_FONT_FAMILY, register_ui_fonts

app = QApplication([])
register_ui_fonts()
p = palette()

SRC = """import QtQuick
import components
Rectangle { color: ConnTheme.cardBase
    Text { id: t1; x: 4; y: 4; text: "Поточний гравець"; color: ConnTheme.ink; font.pixelSize: 13; font.family: ConnTheme.uiFont }
    Text { id: t2; x: 4; y: 30; text: "Поточний гравець"; color: ConnTheme.ink; font.pixelSize: 13; font.family: "DejaVu Sans" }
}
"""

path = Path(tempfile.mkdtemp()) / "font.qml"
path.write_text(SRC)
w = QQuickWidget()
w.engine().addImportPath(str(stream_cheremsha_root() / "qml"))
w.setResizeMode(QQuickWidget.ResizeMode.SizeRootObjectToView)
w.setSource(QUrl.fromLocalFile(str(path)))
w.resize(QSize(200, 60))
w.show()
app.processEvents(QEventLoop.ProcessEventsFlag.AllEvents, 400)
shot = w.grab().toImage()
shot.save("scratch/shots/out/z11_qml.png")


def ink_row(y0: int, y1: int) -> int:
    n = 0
    for x in range(0, 200):
        for y in range(y0, y1):
            c = shot.pixelColor(x, y)
            if c.red() > 120:
                n += 1
    return n


print("stack line ink", ink_row(0, 27), "dejavu line ink", ink_row(27, 60))

ref = QImage(200, 30, QImage.Format_ARGB32_Premultiplied)
ref.fill(QColor(p["cardBase"]))
painter = QPainter(ref)
painter.setPen(QColor(p["ink"]))
font = QFont(UI_FONT_FAMILY)
font.setPixelSize(13)
painter.setFont(font)
painter.drawText(QRect(4, 4, 196, 22), Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft,
                 "Поточний гравець")
painter.end()
ref.save("scratch/shots/out/z11_ref.png")
count = 0
for x in range(200):
    for y in range(30):
        c = ref.pixelColor(x, y)
        if c.red() > 120:
            count += 1
print("widget plex ink", count)
