"""Dominant colors in a rect of a PNG, to check what is actually painted."""

import sys

from PySide6.QtGui import QImage

def main():
    path, x0, y0, x1, y1 = sys.argv[1], *map(int, sys.argv[2:6])
    img = QImage(path)
    src = img.convertToFormat(img.Format.Format_RGB32)
    counts = {}
    for y in range(y0, min(y1, src.height())):
        row = src.scanLine(y)
        for x in range(x0, min(x1, src.width())):
            r, g, b = row[x * 4 + 2], row[x * 4 + 1], row[x * 4]
            counts[(r, g, b)] = counts.get((r, g, b), 0) + 1
    for (r, g, b), n in sorted(counts.items(), key=lambda kv: -kv[1])[:6]:
        print(f"  #{r:02x}{g:02x}{b:02x} {n}")

main()
