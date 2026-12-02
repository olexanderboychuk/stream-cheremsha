"""The one switch control for QWidget pages: 40x22, radius 6, ink knob.

Drop-in replacement for a two-state QCheckBox. Same programmatic contract:

- ``setChecked(bool)`` / ``isChecked()`` / ``checkState()``
- ``toggled(bool)`` (inherited from QAbstractButton)
- ``stateChanged(int)`` with Qt.CheckState values (like QCheckBox)

OFF is a surface step with a hairline; ON is the amber on-air fill with a dark knob and the
ring off (colour is the whole feedback, the same rule as the primary button). No state text,
no amber borders. Colours and the radius are read from `ui/palette.py`, so a token change in
`ConnTheme.qml` moves the native switch with the QML one. The knob slides with a one-shot
OutCubic animation in the motion band (~140 ms, the same beat as the QML knob). Programmatic
changes (e.g. settings load with blocked signals) snap instantly. No timers, no polling.

Paint notes: the knob is drawn with ``drawEllipse``. The six-argument
``drawRoundedRect(int, int, int, int, float, float)`` overload segfaults in this
class's paint event under PySide 6.8 (reproduced in ``scratch/shots/probe_cur.py``),
so the rounded-rect knob is not usable here. Keep the paint body in this shape.
"""

from __future__ import annotations

from PySide6.QtCore import Property, QEasingCurve, QPropertyAnimation, QSize, Qt, Signal, Slot
from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import QAbstractButton, QSizePolicy, QWidget

from stream_cheremsha.ui.palette import metrics, palette

_P = palette()
_M = metrics()

_SWITCH_WIDTH = 40
_SWITCH_HEIGHT = 22
_SLIDE_MS = 140
_RADIUS = float(_M["buttonRadius"])

# Every colour is a ConnTheme token value, so the switch cannot drift from the QML switch.
_TRACK_OFF = QColor(_P["btnRest"])
_TRACK_OFF_BORDER = QColor(_P["btnEdge"])
_TRACK_OFF_BORDER_HOVER = QColor(_P["btnEdgeHover"])
_KNOB_OFF = QColor(_P["iconInk"])
_TRACK_ON = QColor(_P["accentBtnRest"])
_KNOB_ON = QColor(_P["iconOnAccent"])
_TRACK_DISABLED = QColor(_P["btnRest"])
_TRACK_DISABLED_BORDER = QColor(_P["btnEdgeHover"])
_KNOB_DISABLED = QColor(_P["muted"])
_FOCUS_RING = QColor(_P["muted"])


class CheremshaSwitch(QAbstractButton):
    """On/off toggle with the QCheckBox two-state contract."""

    stateChanged = Signal(int)

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setCheckable(True)
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        self._slide = 0.0
        self._anim = QPropertyAnimation(self, b"slide", self)
        self._anim.setDuration(_SLIDE_MS)
        self._anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        self.toggled.connect(self._emit_state_changed)

    def sizeHint(self) -> QSize:
        return QSize(_SWITCH_WIDTH, _SWITCH_HEIGHT)

    def minimumSizeHint(self) -> QSize:
        return self.sizeHint()

    def _get_slide(self) -> float:
        return self._slide

    def _set_slide(self, value: float) -> None:
        self._slide = max(0.0, min(1.0, float(value)))
        self.update()

    slide = Property(float, _get_slide, _set_slide)

    @Slot(bool)
    def _emit_state_changed(self, checked: bool) -> None:
        state = Qt.CheckState.Checked if checked else Qt.CheckState.Unchecked
        self.stateChanged.emit(state.value)
        self._anim.stop()
        self._anim.setStartValue(self._slide)
        self._anim.setEndValue(1.0 if checked else 0.0)
        self._anim.start()

    def _knob_x(self, checked: bool, x0: int, track_w: int, knob_d: int) -> float:
        off_x = x0 + 4
        on_x = x0 + track_w - knob_d - 4
        if self._anim.state() != QPropertyAnimation.State.Running:
            self._slide = 1.0 if checked else 0.0
        return off_x + (on_x - off_x) * self._slide

    def paintEvent(self, _event: object) -> None:  # noqa: ANN001
        w = self.width()
        h = self.height()
        track_h = min(_SWITCH_HEIGHT, h)
        track_w = min(_SWITCH_WIDTH, w)
        y0 = (h - track_h) // 2
        x0 = (w - track_w) // 2
        radius = _RADIUS
        checked = self.isChecked()
        enabled = self.isEnabled()

        if not enabled:
            track, border, knob_color = _TRACK_DISABLED, _TRACK_DISABLED_BORDER, _KNOB_DISABLED
        elif checked:
            # Ring off on the amber fill: colour is the whole feedback, same rule as the
            # primary button. OFF keeps the hairline because it is a surface step.
            track, border, knob_color = _TRACK_ON, None, _KNOB_ON
        else:
            border = _TRACK_OFF_BORDER_HOVER if self.underMouse() else _TRACK_OFF_BORDER
            track, knob_color = _TRACK_OFF, _KNOB_OFF

        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing, True)

        if self.hasFocus():
            p.setPen(_FOCUS_RING)
            p.setBrush(Qt.BrushStyle.NoBrush)
            p.drawRoundedRect(x0 - 2, y0 - 2, track_w + 4, track_h + 4, radius + 2, radius + 2)

        # Ring off on the amber fill: colour is the whole feedback, same rule as the
        # primary button. OFF keeps the hairline because it is a surface step.
        p.setPen(Qt.PenStyle.NoPen if checked else border)
        p.setBrush(track)
        p.drawRoundedRect(x0, y0, track_w, track_h, radius, radius)

        knob_d = track_h - 8
        knob_y = y0 + 4
        knob_x = self._knob_x(checked, x0, track_w, knob_d)
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(knob_color)
        p.drawEllipse(int(knob_x), int(knob_y), int(knob_d), int(knob_d))
        p.end()
