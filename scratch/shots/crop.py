"""Crop a rectangle of a PNG so it can be read as an image."""

import sys

from PySide6.QtGui import QImage

def main():
    path, x0, y0, x1, y1, out = sys.argv[1], *map(int, sys.argv[2:6]), sys.argv[6]
    img = QImage(path)
    img.copy(x0, y0, x1 - x0, y1 - y0).save(out)
    print(out)

main()
