"""Find the rows with bright (ink) pixels in a capture so crops land on button labels."""

import sys

from PySide6.QtGui import QImage

TARGET = (0xED, 0xED, 0xED)
TOL = 12

im = QImage(sys.argv[1])
w, h = im.width(), im.height()
rows = {}
for y in range(h):
    n = 0
    for x in range(w):
        c = im.pixelColor(x, y)
        if abs(c.red() - TARGET[0]) <= TOL and abs(c.green() - TARGET[1]) <= TOL and abs(c.blue() - TARGET[2]) <= TOL:
            n += 1
    if n > 10:
        rows[y] = n

groups = []
for y, n in sorted(rows.items()):
    if groups and y - groups[-1][1] <= 6:
        groups[-1] = (groups[-1][0], y)
    else:
        groups.append((y, y))
for a, b in groups:
    vals = [v for (yy, v) in rows.items() if a <= yy <= b]
    print(f"rows {a}..{b} max {max(vals)}")
