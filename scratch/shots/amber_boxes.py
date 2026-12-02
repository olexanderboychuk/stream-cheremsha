"""Cluster the amber pixels in a capture into rectangles so crops land on the CTAs."""

import sys

from PySide6.QtGui import QImage

TARGET = (0xD9, 0x82, 0x2B)
TOL = 20

im = QImage(sys.argv[1])
w, h = im.width(), im.height()
pts = []
for y in range(h):
    for x in range(w):
        c = im.pixelColor(x, y)
        if (
            abs(c.red() - TARGET[0]) <= TOL
            and abs(c.green() - TARGET[1]) <= TOL
            and abs(c.blue() - TARGET[2]) <= TOL
        ):
            pts.append((x, y))

# Grid buckets of 40 px; report buckets with a full amber row (a fill, not an edge).
buckets = {}
for x, y in pts:
    buckets.setdefault((x // 40, y // 40), 0)
    buckets[(x // 40, y // 40)] += 1
dense = [k for k, v in buckets.items() if v >= 200]
for bx, by in sorted(dense, key=lambda k: (k[1], k[0])):
    print(f"bbox {bx*40} {by*40} {(bx+1)*40} {(by+1)*40} count {buckets[(bx, by)]}")
