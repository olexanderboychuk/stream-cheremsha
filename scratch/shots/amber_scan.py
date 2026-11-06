"""Cluster amber pixels in rendered pages into coarse regions (objective accent audit)."""

import sys
from PySide6.QtGui import QImage


def is_amber(r: int, g: int, b: int) -> bool:
    return r >= 176 and 85 <= g <= 176 and b <= 106 and r > g > b


def scan(path: str, cell: int = 24) -> None:
    im = QImage(path).convertToFormat(QImage.Format.Format_RGB32)
    w, h = im.width(), im.height()
    boxes: dict[tuple[int, int], int] = {}
    for y in range(h):
        row = bytes(im.constScanLine(y))
        for x in range(w):
            o = x * 4  # little-endian BGRA
            if is_amber(row[o + 2], row[o + 1], row[o]):
                key = (x // cell, y // cell)
                boxes[key] = boxes.get(key, 0) + 1
    print(f"{path.split('/')[-1]} {w}x{h} amber_cells={len(boxes)}")
    for (cx, cy), n in sorted(boxes.items(), key=lambda k: (-k[1], k[0])):
        print(f"  x{cx * cell}-{cx * cell + cell} y{cy * cell}-{cy * cell + cell} px={n}")


if __name__ == "__main__":
    for p in sys.argv[1:]:
        scan(p)
