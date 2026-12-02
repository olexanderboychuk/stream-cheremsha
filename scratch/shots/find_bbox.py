"""Find the bbox of bright (ink) pixels in a crop region, for zoom targeting."""

import sys

from PySide6.QtGui import QImage

im = QImage(sys.argv[1])
x0, y0, x1, y1 = (int(v) for v in sys.argv[2:6])
pts = []
for y in range(y0, y1):
    for x in range(x0, x1):
        c = im.pixelColor(x, y)
        if c.red() > 180 and c.green() > 180 and c.blue() > 180:
            pts.append((x, y))
if not pts:
    print("none")
else:
    print("bbox", min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts), len(pts))
