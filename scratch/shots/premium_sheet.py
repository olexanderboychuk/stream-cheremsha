"""One sheet of native chrome states + popup surfaces, for the premium audit.

Run: QT_QPA_PLATFORM=offscreen .venv/bin/python scratch/shots/premium_sheet.py
"""

from __future__ import annotations

import os
import sys

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
os.environ.setdefault("QT_QPA_PLATFORMTHEME", "")

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src"))

from PySide6.QtCore import QPoint, Qt
from PySide6.QtGui import QColor, QFont, QPainter, QPixmap
from PySide6.QtWidgets import (
    QApplication,
    QCheckBox,
    QComboBox,
    QGroupBox,
    QLabel,
    QLineEdit,
    QMenu,
    QPushButton,
    QRadioButton,
    QSlider,
    QSpinBox,
    QToolButton,
    QToolTip,
    QWidget,
)

from stream_cheremsha.ui.app_styles import app_palette, popup_qss, settings_panel_stylesheet
from stream_cheremsha.ui.cheremsha_switch import CheremshaSwitch
from stream_cheremsha.ui.palette import palette

OUT = os.path.join(os.path.dirname(__file__), "out")
os.makedirs(OUT, exist_ok=True)

CELL_W = 240
ROW_H = 78


def _cells(app: QApplication) -> list[tuple[str, QWidget]]:
    p = palette()
    cells: list[tuple[str, QWidget]] = []

    def add(name: str, w: QWidget) -> None:
        w.setStyleSheet(settings_panel_stylesheet())
        w.resize(CELL_W - 12, ROW_H - 14)
        w.show()
        cells.append((name, w))

    b = QPushButton("Connect")
    add("button / rest", b)
    bp = QPushButton("Go live")
    bp.setObjectName("primaryButton")
    add("primary / rest", bp)
    bd = QPushButton("Connect")
    bd.setEnabled(False)
    add("button / disabled", bd)
    bc = QPushButton("Connect")
    bc.setCheckable(True)
    bc.setChecked(True)
    add("button / checked", bc)
    bfoc = QPushButton("Connect")
    bfoc.setStyleSheet(settings_panel_stylesheet())
    add("button / focus", bfoc)
    bfoc.setFocus()
    tb2 = QToolButton()
    tb2.setText("Layouts")
    tb2.setStyleSheet(
        settings_panel_stylesheet()
        + "QToolButton#tbfocus:focus { border-color: "
        + p["focusRing"]
        + "; }"
    )
    tb2.setObjectName("tbfocus")
    add("toolbutton / focus", tb2)
    tb2.setFocus()
    rb2 = QRadioButton("Cloned voice")
    rb2.setStyleSheet(settings_panel_stylesheet())
    rb2.setObjectName("rfoc")
    add("radio / focus", rb2)
    rb2.setFocus()

    tb = QToolButton()
    tb.setText("Soundpad")
    tb.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextOnly)
    add("toolbutton / rest", tb)

    cb = QCheckBox("Auto-play next")
    cb.setChecked(True)
    add("checkbox / checked", cb)
    cb2 = QCheckBox("Follow stream")
    cb2.setStyleSheet(settings_panel_stylesheet())
    cb2.setObjectName("foc")
    add("checkbox / focus ring", cb2)
    cb2.setFocus()

    rb = QRadioButton("Speaker voice")
    rb.setChecked(True)
    add("radio / checked", rb)

    le = QLineEdit("cheremsha")
    le.setStyleSheet(
        settings_panel_stylesheet()
        + "QLineEdit#foc { border: 1px solid "
        + p["focusRing"]
        + "; outline: 2px solid "
        + p["focusRing"]
        + "; outline-offset: -1px; }"
    )
    le.setObjectName("foc")
    le.show()
    le.setFocus()
    add("field / focus ring", le)

    le2 = QLineEdit("locked")
    le2.setEnabled(False)
    add("field / disabled", le2)

    combo = QComboBox()
    combo.addItems(["Ukrainian (Lysa)", "Polish", "English"])
    add("combo / rest", combo)

    spin = QSpinBox()
    spin.setRange(0, 120)
    spin.setValue(64)
    add("spinbox / rest", spin)

    sl = QSlider(Qt.Orientation.Horizontal)
    sl.setRange(0, 100)
    sl.setValue(62)
    add("slider / rest", sl)

    sw_on = CheremshaSwitch()
    sw_on.setChecked(True)
    add("switch / on", sw_on)
    sw_off = CheremshaSwitch()
    add("switch / off", sw_off)
    sw_dis = CheremshaSwitch()
    sw_dis.setChecked(True)
    sw_dis.setEnabled(False)
    add("switch / disabled", sw_dis)

    gb = QGroupBox("Voice")
    gb.setEnabled(False)
    lab = QLabel("Text to speech", gb)
    lab.move(14, 22)
    add("groupbox / disabled", gb)

    return cells


def _popups(app: QApplication) -> list[tuple[str, QPixmap]]:
    shots: list[tuple[str, QPixmap]] = []

    menu = QMenu()
    menu.addAction("Open soundpad")
    sub = menu.addMenu("Overlays")
    menu.addSeparator()
    if hasattr(menu, "setActiveAction"):
        menu.setActiveAction(menu.actions()[0])
    act = menu.addAction("Disconnect")
    act.setEnabled(False)
    menu.adjustSize()
    menu.show()
    app.processEvents()
    # Amber wash under the pointer: draw the hovered item via the style.
    shots.append(("menu / open", menu.grab()))
    menu.hide()

    combo = QComboBox()
    combo.addItems(["Ukrainian (Lysa)", "Polish", "English", "German"])
    combo.setStyleSheet(settings_panel_stylesheet())
    combo.resize(210, 34)
    combo.show()
    app.processEvents()
    combo.showPopup()
    app.processEvents()
    combo.view().setCurrentIndex(combo.view().model().index(1, 0))
    app.processEvents()
    shots.append(("combo popup / highlight", combo.view().window().grab()))
    combo.hidePopup()
    combo.hide()

    tip_host = QWidget()
    tip_host.resize(220, 40)
    tip_host.show()
    app.processEvents()
    QToolTip.showText(tip_host.mapToGlobal(QPoint(12, 34)), "Volume of the TTS voice", tip_host)
    app.processEvents()
    tipwin = [
        w
        for w in app.topLevelWidgets()
        if w.isVisible() and w.inherits("QLabel")
    ]
    shots.append(("tooltip", tipwin[0].grab() if tipwin else QPixmap(1, 1)))
    QToolTip.hideText()
    tip_host.hide()

    return shots


def main() -> None:
    app = QApplication(sys.argv)
    app.setPalette(app_palette())
    app.setStyleSheet(popup_qss())
    p = palette()

    cells = _cells(app)
    popups = _popups(app)

    rows = (len(cells) + 2) // 3
    body_h = rows * ROW_H
    pop_h = 0
    pop_shots = []
    for name, pm in popups:
        pop_shots.append((name, pm))
        pop_h = max(pop_h, pm.height() + 40)

    W = 3 * CELL_W + 24
    H = body_h + pop_h + 64
    sheet = QPixmap(W, H)
    sheet.fill(QColor(p["base"]))
    pr = QPainter(sheet)
    pr.setPen(QColor(p["ink"]))
    pr.setFont(QFont("Inter, DejaVu Sans", 13))
    pr.drawText(16, 26, "Native chrome - state sheet")
    pr.setPen(QColor(p["muted"]))
    pr.setFont(QFont("Inter, DejaVu Sans", 9))
    pr.drawText(16, 42, "rest / checked / disabled / focus, plus the popup surfaces")

    for i, (name, w) in enumerate(cells):
        r, c = divmod(i, 3)
        x = 12 + c * CELL_W
        y = 52 + r * ROW_H
        pr.setPen(QColor(p["muted"]))
        pr.setFont(QFont("Inter, DejaVu Sans", 8))
        pr.drawText(x + 2, y + 11, name)
        w.setFocus()
        app.processEvents()
        pr.drawPixmap(x, y + 14, w.grab())
    pr.end()

    sheet2 = QPixmap(3 * max(pm.width() for _, pm in pop_shots) + 24, pop_h)
    sheet2.fill(QColor(p["base"]))
    pr2 = QPainter(sheet2)
    for i, (name, pm) in enumerate(pop_shots):
        x = 12 + i * (max(q.width() for _, q in pop_shots) + 8)
        pr2.setPen(QColor(p["muted"]))
        pr2.setFont(QFont("Inter, DejaVu Sans", 8))
        pr2.drawText(x, 12, name)
        pr2.drawPixmap(x, 18, pm)
    pr2.end()

    combined = QPixmap(W, H + pop_h)
    combined.fill(QColor(p["base"]))
    pc = QPainter(combined)
    pc.drawPixmap(0, 0, sheet)
    pc.drawPixmap(0, H, sheet2)
    pc.end()
    out = os.path.join(OUT, "premium_native.png")
    combined.save(out)
    print("wrote", out, combined.size().width(), "x", combined.size().height())


if __name__ == "__main__":
    main()
