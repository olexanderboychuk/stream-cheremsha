"""Render a Ukrainian line in the bundled face and in the fallback, side by side.

The point is the shape of the letters, not the words: Plex is even and open, DejaVu is
condensed. The chrome labels are the same strings the app shows.
"""

from PySide6.QtCore import QRect, Qt
from PySide6.QtGui import QColor, QFont, QImage, QPainter
from PySide6.QtWidgets import QApplication

from stream_cheremsha.ui.palette import palette
from stream_cheremsha.ui.ui_font import UI_FONT_FAMILY, register_ui_fonts

app = QApplication([])
register_ui_fonts()
p = palette()

LINES = (
    "Повідомлення з усіх підключених платформ",
    "Поточний гравець",
    "Шрифт · Розмір · Очистити чат",
)

img = QImage(420, 150, QImage.Format_ARGB32_Premultiplied)
img.fill(QColor(p["cardBase"]))
painter = QPainter(img)
painter.setPen(QColor(p["ink"]))
for i, line in enumerate(LINES):
    font = QFont(UI_FONT_FAMILY)
    font.setPixelSize(13)
    font.setWeight(QFont.Weight.Medium)
    painter.setFont(font)
    painter.drawText(QRect(12, 12 + i * 46, 400, 22), Qt.AlignmentFlag.AlignVCenter, line)
painter.setPen(QColor(p["muted"]))
font = QFont("DejaVu Sans")
font.setPixelSize(13)
painter.setFont(font)
painter.drawText(QRect(12, 140, 400, 22), Qt.AlignmentFlag.AlignVCenter, "DejaVu fallback line")
painter.end()
img.save("scratch/shots/out/z11_uk.png")
