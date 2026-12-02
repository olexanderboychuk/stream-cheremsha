"""Crop a rectangle of a PNG and scale it up so small controls can be judged.

Run: .venv/bin/python scratch/shots/zoom.py out/tab03.png x0 y0 x1 y1 out/zoom.png [scale]
"""

import sys

from PySide6.QtCore import QSize, QRect
from PySide6.QtGui import QImage, Qt


def main():
    path = sys.argv[1]
    x0, y0, x1, y1 = map(int, sys.argv[2:6])
    out = sys.argv[6]
    scale = int(sys.argv[7]) if len(sys.argv) > 7 else 2
    img = QImage(path)
    crop = img.copy(QRect(x0, y0, x1 - x0, y1 - y0))
    crop = crop.scaled(
        QSize((x1 - x0) * scale, (y1 - y0) * scale),
        Qt.AspectRatioMode.KeepAspectRatio,
        Qt.TransformationMode.SmoothTransformation,
    )
    crop.save(out)
    print(out)


main()
