"""Locate the amber regions in a capture so the zoom crops land on primary buttons."""

import sys

from PySide6.QtGui import QImage

TARGET = (0xD9, 0x82, 0x2B)
TOL = 20

im = QImage(sys.argv[1])
w, h = im.width(), im.height()
cols, rows = [], []
for y in range(h):
    for x in range(w):
        c = im.pixelColor(x, y)
        if (
            abs(c.red() - TARGET[0]) <= TOL
            and abs(c.green() - TARGET[1]) <= TOL
            and abs(c.blue() - TARGET[2]) <= TOL
        ):
            cols.append(x)
            rows.append(y)
if not cols:
    print("no amber pixels")
else:
    print("amber bbox", min(cols), min(rows), max(cols), max(rows), "count", len(cols))
