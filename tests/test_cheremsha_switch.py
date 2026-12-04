"""The native switch: 40x22, radius 6, amber fill with the ring off, ink knob.

`CheremshaSwitch` paints in a `paintEvent`. The six-argument
`drawRoundedRect(int, int, int, int, float, float)` overload segfaults in this class under
PySide 6.8 (`scratch/shots/probe_cur.py`), so the paint body stays in the shape the probe
established: the track is one rounded rect, the knob one ellipse. `render()` into a QImage
paints the real widget without showing it, so the pixels are read on the real paint.
"""

from __future__ import annotations

from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QImage

from stream_cheremsha.paths import stream_cheremsha_root
from stream_cheremsha.ui.cheremsha_switch import CheremshaSwitch

W, H = 40, 22
# Track geometry: knob is 14 px, 4 px insets, so the knob centre sits at x = 22 + 7.
KNOB_ON_X, KNOB_OFF_X = 29, 11


def _render(qapp, checked: bool) -> QImage:
    sw = CheremshaSwitch()
    sw.resize(W, H)
    sw.setChecked(checked)
    # The knob slide is an animation; settle it so the pixels are the resting state.
    sw._anim.stop()
    sw._set_slide(1.0 if checked else 0.0)
    img = QImage(W, H, QImage.Format.Format_RGB32)
    img.fill(Qt.GlobalColor.black)
    sw.render(img)
    sw.deleteLater()
    return img


def _pixel(img, x: int, y: int) -> str:
    return img.pixelColor(x, y).name().lower()


def _near(px: str, target: str, tol: int = 9) -> bool:
    """Edge pixels are antialiased mixes, so the check is within a few levels."""
    a = [int(px[i : i + 2], 16) for i in (1, 3, 5)]
    b = [int(target.lstrip("#")[i : i + 2], 16) for i in (0, 2, 4)]
    return all(abs(u - v) <= tol for u, v in zip(a, b))


def test_switch_size(qapp):
    assert CheremshaSwitch().sizeHint() == QSize(W, H)


def test_on_is_amber_fill_with_the_ring_off(qapp):
    img = _render(qapp, True)
    assert _pixel(img, 8, H // 2) == "#d9822b"  # the fill
    assert _pixel(img, KNOB_ON_X, H // 2) == "#1a1208"  # dark ink knob on amber
    # Ring off: the left edge stays the fill, not a darker amber rim.
    assert _near(_pixel(img, 0, H // 2), "#d9822b")


def test_off_is_a_surface_step_with_a_hairline(qapp):
    img = _render(qapp, False)
    assert _pixel(img, KNOB_OFF_X, H // 2) == "#ededed"  # ink knob
    assert _pixel(img, 26, H // 2) == "#262423"  # rest fill
    assert _near(_pixel(img, 0, H // 2), "#2b2927")  # hairline


def test_the_paint_body_is_the_safe_shape():
    """Only drawRoundedRect and drawEllipse — the int overload segfaults under PySide 6.8."""
    import inspect

    src = inspect.getsource(CheremshaSwitch)
    assert "drawEllipse(" in src
    assert "drawRect(" not in src
    assert "QPainter" in src
    # The amber fill carries no ring, and no amber ring value exists at all.
    assert "NoPen if checked" in src
    assert "accentBtnPress" not in src


def test_colours_are_palette_values():
    """The switch reads ConnTheme, so a token change moves the native paint with the QML one."""
    from stream_cheremsha.ui.palette import metrics, palette

    p = palette()
    assert p["accentBtnRest"] == "#d9822b"  # the ON fill the pixels show
    assert p["btnRest"] == "#262423"
    assert metrics()["buttonRadius"] == 6


def test_the_qml_switch_is_the_same_control():
    text = (stream_cheremsha_root() / "qml" / "components" / "CheremshaSwitch.qml").read_text()
    assert "border.width: (sw.checked && !sw.visualFocus) ? 0 : 1" in text  # ring off on the fill
    assert "ConnTheme.accentBtnRest" in text
    assert "accentDeep" not in text  # no amber ring anywhere
    assert "ConnTheme.switchW" in text and "ConnTheme.switchH" in text


def test_switch_is_a_qcheckbox_contract():
    sw = CheremshaSwitch()
    seen = []
    sw.stateChanged.connect(seen.append)
    sw.setChecked(True)
    assert sw.isChecked()
    assert seen and seen[-1] == Qt.CheckState.Checked.value
