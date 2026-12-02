"""Probe the collapse handle's chevron direction from the rendered pixels.

chevron-right.svg is `>`: the arms end on the left, the tip is on the right. A right-pointing
chevron therefore has more bright pixels in its leftmost columns, a left-pointing one in its
rightmost. The handle must read `‹` when the panel is expanded (click to collapse) and `›`
when it is collapsed (click to expand) — the same words as before the rotation.
"""

import tempfile
from pathlib import Path

from PySide6.QtCore import QEventLoop, QUrl, QSize
from PySide6.QtQuick import QQuickItem
from PySide6.QtQuickWidgets import QQuickWidget
from PySide6.QtWidgets import QApplication

from stream_cheremsha.paths import stream_cheremsha_root

app = QApplication([])


def base(o):
    return o.metaObject().className().split("_QMLTYPE")[0]


def render(collapsed: bool):
    src = f"""import QtQuick
import components
Rectangle {{ color: ConnTheme.base
    CollapseHandle {{ id: h; x: 4; y: 4; collapsed: {"true" if collapsed else "false"} }}
}}
"""
    p = Path(tempfile.mkdtemp()) / "c.qml"
    p.write_text(src)
    w = QQuickWidget()
    w.engine().addImportPath(str(stream_cheremsha_root() / "qml"))
    w.setResizeMode(QQuickWidget.ResizeMode.SizeRootObjectToView)
    w.setSource(QUrl.fromLocalFile(str(p)))
    w.resize(QSize(40, 40))
    w.show()
    app.processEvents(QEventLoop.ProcessEventsFlag.AllEvents, 400)
    img = w.grab().toImage()
    # the glyph sits in the middle of the 30 px handle; the fill is dark, the stroke is light
    rows = {}
    for x in range(10, 30):
        n = sum(1 for y in range(10, 30) if img.pixelColor(x, y).red() > 70)
        if n:
            rows[x] = n
    xs = sorted(rows)
    return rows, xs


for collapsed in (False, True):
    rows, xs = render(collapsed)
    left = sum(rows[x] for x in xs[:3])
    right = sum(rows[x] for x in xs[-3:])
    print(
        "collapsed",
        collapsed,
        "xs",
        xs,
        "left",
        left,
        "right",
        right,
        "->",
        "points right" if left > right else "points left",
    )
