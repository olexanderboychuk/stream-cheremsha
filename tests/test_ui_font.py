"""The face the chrome names is the face the chrome gets.

The plan asks for IBM Plex Sans, three weights, bundled. The tests check the bundle, the
registration, the Ukrainian coverage (`іїєґабв`), and that the weight the chrome asks for is the
real style — a synthesized fake bold is the failure mode of a family with one style.
"""

from __future__ import annotations

from PySide6.QtCore import QRect, Qt
from PySide6.QtGui import QColor, QFont, QFontDatabase, QFontMetrics, QImage, QPainter
from PySide6.QtQuick import QQuickItem
from PySide6.QtWidgets import QApplication

from stream_cheremsha.paths import stream_cheremsha_root
from stream_cheremsha.ui.app_styles import UI_FONT_STACK
from stream_cheremsha.ui.palette import palette_qml_ui_font
from stream_cheremsha.ui.ui_font import UI_FONT_FAMILY, register_ui_fonts

FONTS = stream_cheremsha_root() / "assets" / "fonts"
WEIGHTS = ("Regular", "Medium", "SemiBold")


def _face(size: int, weight: int) -> int:
    """The pixel width of a Ukrainian word at `weight`: the real style, not fake bold."""
    font = QFont(UI_FONT_FAMILY, size)
    font.setWeight(QFont.Weight(weight))
    return QFontMetrics(font).horizontalAdvance("Ефір ефір")


def _ink(ch: str, family: str) -> int:
    """The painted pixels of one glyph at 20 px: a missing glyph paints nothing (or a tofu box)."""
    img = QImage(28, 28, QImage.Format_ARGB32_Premultiplied)
    img.fill(QColor(0, 0, 0, 0))
    p = QPainter(img)
    p.setPen(QColor(255, 255, 255, 255))
    font = QFont(family)
    font.setPixelSize(20)
    p.setFont(font)
    p.drawText(QRect(0, 0, 28, 28), Qt.AlignmentFlag.AlignCenter, ch)
    p.end()
    return sum(1 for x in range(28) for y in range(28) if img.pixelColor(x, y).alpha() > 40)


def test_ui_font_is_registered(qapp):
    names = register_ui_fonts()
    assert UI_FONT_FAMILY in names
    assert UI_FONT_FAMILY in QFontDatabase.families()


def test_the_bundle_ships_the_three_weights(qapp):
    for name in ("IBMPlexSans-Regular.ttf", "IBMPlexSans-Medium.ttf", "IBMPlexSans-SemiBold.ttf"):
        assert (FONTS / name).is_file(), name
        assert (FONTS / name).stat().st_size > 40_000, name
    assert (FONTS / "OFL.txt").is_file(), "the license ships with the face"
    styles = {s.lower() for s in QFontDatabase.styles(UI_FONT_FAMILY)}
    for w in WEIGHTS:
        assert w.lower() in styles, (styles, w)


def test_ukrainian_glyphs_covered(qapp):
    register_ui_fonts()
    for ch in "іїєґабв":
        assert _ink(ch, UI_FONT_FAMILY) > 15, ch


def test_the_chrome_renders_the_bundled_face_not_the_fallback(qapp):
    """Ukrainian letters draw differently in Plex than in DejaVu: the chrome is drawing Plex."""
    register_ui_fonts()
    plex = [_ink(c, UI_FONT_FAMILY) for c in "єв"]
    fallback = [_ink(c, "DejaVu Sans") for c in "єв"]
    assert plex != fallback, "the chrome is drawing the fallback face"


def test_the_weight_the_chrome_asks_for_is_the_face_it_gets(qapp):
    """400 / 500 / 600 render at three distinct widths: the styles are real, not synthesized."""
    register_ui_fonts()
    narrow = _face(12, 400)
    medium = _face(12, 500)
    bold = _face(12, 600)
    assert medium > narrow, (narrow, medium)
    assert bold > medium, (medium, bold)


def test_the_app_font_is_the_bundled_face(qapp):
    register_ui_fonts()
    assert QApplication.instance().font().family() == UI_FONT_FAMILY


def test_conntheme_names_the_loaded_face():
    assert palette_qml_ui_font().split(",")[0].strip().strip('"') == UI_FONT_FAMILY


def test_the_qss_stack_names_the_bundled_face():
    assert '"IBM Plex Sans"' in UI_FONT_STACK


def test_register_ui_fonts_without_files(qapp, tmp_path, monkeypatch):
    """No face bundled: the app launches on the fallback stack, so the function says nothing."""
    monkeypatch.setattr("stream_cheremsha.ui.ui_font.fonts_dir", lambda: tmp_path)
    assert register_ui_fonts() == []


def test_the_qml_stack_resolves_to_the_bundled_face(qml_fixture):
    """`uiFont` is a family stack; QML has to resolve it to Plex, not to the mono face.

    The two lines measure their own advance: the stack line is the Plex width, the mono line is
    the mono width. If the stack fell through to a fallback, the widths would be equal.
    """
    w = qml_fixture.render(
        "import QtQuick\nimport components\nRectangle { color: ConnTheme.cardBase;"
        ' Text { x: 4; y: 4; text: "Поточний гравець"; font.pixelSize: 13;'
        " font.family: ConnTheme.uiFont }"
        ' Text { x: 4; y: 30; text: "Поточний гравець"; font.pixelSize: 13;'
        ' font.family: "JetBrains Mono" } }',
        (260, 60),
    )
    texts = [
        i
        for i in w.rootObject().findChildren(QQuickItem)
        if i.metaObject().className().split("_QMLTYPE")[0].endswith("Text")
    ]
    assert len(texts) == 2, texts
    stack_w, mono_w = (t.width() for t in texts)
    plex_font = QFont(UI_FONT_FAMILY)
    plex_font.setPixelSize(13)
    plex_adv = QFontMetrics(plex_font).horizontalAdvance("Поточний гравець")
    assert plex_adv <= stack_w <= plex_adv + 8, (stack_w, plex_adv)
    assert mono_w > stack_w + 4, (mono_w, stack_w)


def test_the_fonts_are_the_upstream_ofl_face(qapp):
    """The bundle is the OFL face, and the license text is the upstream one."""
    text = (FONTS / "OFL.txt").read_text()
    assert "SIL OPEN FONT LICENSE Version 1.1" in text
    assert "IBM Corp" in text
