"""The on-air strip says the honest state in words, in both locales.

The product's own element: `В ЕФІРІ` / `ПОЗА ЕФІРОМ`, the channel, the uptime, the live hotkey.
No dashes, no spinners, no progress bars. The dot is a mark, not text; the widget keeps the
fixed 44 px height the chrome uses.
"""

from __future__ import annotations

import ast
import re
import time

from PySide6.QtWidgets import QFrame, QLabel

from stream_cheremsha.l10n import tr
from stream_cheremsha.overlays.stream_info_controller import StreamInfoController
from stream_cheremsha.paths import stream_cheremsha_root
from stream_cheremsha.ui.app_styles import chrome_qss
from stream_cheremsha.ui.on_air_strip import make_on_air_strip, on_air_state
from stream_cheremsha.ui.palette import palette

HEX = re.compile(r"#[0-9a-fA-F]{6}(?![0-9a-fA-F])")
MW = stream_cheremsha_root() / "ui" / "main_window.py"


def _method_src(src: str, name: str) -> str:
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == name:
            return ast.get_source_segment(src, node) or ""
    return ""


def _tr(locale: str):
    def _f(key: str, **kw: object) -> str:
        return tr(locale, key, **kw)

    return _f


def test_idle_state_reads_honest(qapp):
    dot, title, sub, key = on_air_state(
        {"twitch": False, "youtube": False, "tiktok": False, "kick": False},
        None,
        "",
        "Ctrl+1",
        "uk",
    )
    assert dot == "idle"
    assert title == "ПОЗА ЕФІРОМ"
    assert sub == "Не підключено канал"
    assert key == "Ctrl+1"


def test_live_state_with_uptime(qapp):
    started = int(time.time() * 1000) - 420_000
    dot, title, sub, key = on_air_state({"tiktok": True}, started, "oleks", "Ctrl+1", "uk")
    assert dot == "live"
    assert title == "В ЕФІРІ"
    assert sub.endswith("7:00")  # 7 minutes on air
    assert "oleks" in sub


def test_uptime_above_an_hour(qapp):
    started = int(time.time() * 1000) - 3_720_000  # 1h02m
    _dot, _title, sub, _key = on_air_state({"kick": True}, started, "oleks", "", "uk")
    assert sub.endswith("1:02:00")


def test_zero_uptime_live(qapp):
    started = int(time.time() * 1000)
    _dot, _title, sub, _key = on_air_state({"kick": True}, started, "oleks", "", "uk")
    assert sub.endswith("0:00")
    assert _key == ""  # no hotkey registered -> the keycap reads "Set hotkey"


def test_live_started_without_platform_is_honest(qapp):
    started = int(time.time() * 1000) - 60_000
    dot, title, _sub, _key = on_air_state({"twitch": False}, started, "oleks", "", "uk")
    assert dot == "idle"
    assert title == "ПОЗА ЕФІРОМ"


def test_strip_widget_sizes(qapp):
    frame = make_on_air_strip(_tr("uk"))
    assert isinstance(frame, QFrame)
    assert frame.objectName() == "onAirStrip"
    assert frame.minimumHeight() == 44 and frame.maximumHeight() == 44


def test_strip_words_update(qapp):
    strip = make_on_air_strip(_tr("uk"))
    strip.set_state(True, "В ЕФІРІ", "oleks · 12:41", "Ctrl+1")
    texts = [child.text() for child in strip.findChildren(QLabel)]
    assert "В ЕФІРІ" in texts and "oleks · 12:41" in texts and "Ctrl+1" in texts
    strip.set_state(False, "ПОЗА ЕФІРОМ", "Не підключено канал", "")
    texts = [child.text() for child in strip.findChildren(QLabel)]
    assert "ПОЗА ЕФІРОМ" in texts and "Не підключено канал" in texts
    assert "Призначити" in texts  # the keycap invites the action, never a dash


def test_english_locale_values(qapp):
    dot, title, sub, _key = on_air_state(
        {"twitch": True}, int(time.time() * 1000) - 60_000, "oleks", "Ctrl+1", "en"
    )
    assert dot == "live"
    assert title == "ON AIR"
    assert "oleks" in sub


def test_the_dot_is_a_mark_not_text(qapp):
    strip = make_on_air_strip(_tr("uk"))
    labels = [child.text() for child in strip.findChildren(QLabel)]
    assert all("●" not in t for t in labels)


def test_the_strip_sits_in_the_sidebar_foot_above_the_version():
    """Static wiring: the strip is built in `_build_ui` before the version label."""
    src = MW.read_text(encoding="utf-8")
    build = _method_src(src, "_build_ui")
    assert "make_on_air_strip(self._tr)" in build
    strip_at = build.index("side_lay.addWidget(self._on_air_strip)")
    version_at = build.index("self._lbl_side_version")
    assert strip_at < version_at, "the strip must sit above the version line"


def test_the_footer_refresh_drives_the_strip_after_the_platform_states():
    src = MW.read_text(encoding="utf-8")
    footer = _method_src(src, "_refresh_footer")
    assert "on_air_state(" in footer and "self._on_air_strip.set_state(" in footer
    states_at = footer.index("states = {")
    strip_at = footer.index("on_air_state(")
    assert states_at < strip_at, "the strip needs the platform states computed first"


def test_the_uptime_source_is_a_getter_on_the_controller():
    assert callable(StreamInfoController.stream_started_at_ms)


def test_the_strip_is_palette_bound(qapp):
    """The strip's colours come from `palette()`, and the dots from the same values."""
    p = palette()
    qss = chrome_qss(chevron_url="", chevron_up_url="", clear_url="", check_url="")
    assert f"QFrame#onAirStrip {{ background-color: {p['raised']}" in qss
    for svg, token in (("onair_dot_live.svg", "accent"), ("onair_dot_idle.svg", "muted")):
        text = (stream_cheremsha_root() / "assets" / "icons" / svg).read_text()
        fills = HEX.findall(text)
        assert fills == [p[token]], (svg, fills)


def test_the_two_dots_are_the_palette_and_nothing_else(qapp):
    """Every hex in the strip's marks is a palette value: the drift rule covers the assets too."""
    for svg in ("onair_dot_live.svg", "onair_dot_idle.svg"):
        text = (stream_cheremsha_root() / "assets" / "icons" / svg).read_text()
        for hex_ in HEX.findall(text):
            assert hex_ in palette().values(), (svg, hex_)
