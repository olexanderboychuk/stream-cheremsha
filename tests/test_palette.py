"""The native QSS reads the QML palette, not a copy of it.

`ui/palette.py` parses `qml/components/ConnTheme.qml`, and every hex in the native stylesheet
comes from it. This is the drift that made the desk flat: a second palette of greys living in
`main_window.py`, which no QML token could move.
"""

from __future__ import annotations

import re
from pathlib import Path

from stream_cheremsha.paths import stream_cheremsha_root
from stream_cheremsha.ui.app_styles import UI_FONT_STACK, chrome_qss
from stream_cheremsha.ui.palette import palette, qss_tokens

HEX = re.compile(r"#[0-9a-fA-F]{6}(?![0-9a-fA-F])")
RGBA = re.compile(r"rgba\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*[\d.]+\s*\)")

NATIVE = [
    stream_cheremsha_root() / "ui" / "main_window.py",
    stream_cheremsha_root() / "ui" / "app_styles.py",
    stream_cheremsha_root() / "ui" / "chat_popout.py",
    stream_cheremsha_root() / "ui" / "chat_formatting.py",
    stream_cheremsha_root() / "ui" / "cheremsha_switch.py",
]

# Raw hexes that are data, not chrome: viewer-facing widget defaults written into the
# overlay config the browser source renders.
DATA_ALLOWLIST = {"widgets_qml_api.py": ["#d9822b"]}


def _allowed_hexes() -> set[str]:
    return {v.lower() for v in palette().values()}


def _allowed_rgb_triples() -> set[tuple[int, int, int]]:
    out = set()
    for value in palette().values():
        out.add(tuple(int(value[i : i + 2], 16) for i in (1, 3, 5)))
    return out


def test_palette_parses_conntheme():
    p = palette()
    assert p["base"] == "#151413"
    assert p["accent"] == "#d9822b"
    assert p["tkBar"] == "#66b7b4"
    assert p["twBar"] == "#8b7fc7"
    assert p["ytBar"] == "#c16767"
    assert p["kkBar"] == "#6bb86a"
    assert p["focusRing"] == "#8f8c8a"
    assert len(p) >= 30


def test_palette_resolves_token_references():
    p = palette()
    assert p["btnRest"] == p["raised"]
    assert p["focusRing"] == p["muted"]
    assert p["liveBg"] == p["pillLiveBg"]


def test_qss_tokens_are_the_same_values():
    assert qss_tokens() == palette()


def test_qss_uses_only_palette_values():
    allowed = _allowed_hexes()
    for path in NATIVE:
        text = path.read_text()
        for hex_value in HEX.findall(text):
            assert hex_value.lower() in allowed, f"{path.name}: {hex_value}"


def test_qss_rgba_uses_only_palette_values():
    allowed = _allowed_rgb_triples()
    for path in NATIVE:
        for match in RGBA.findall(path.read_text()):
            triple = tuple(int(v) for v in match)
            assert triple in allowed, f"{path.name}: rgba{triple}"


def test_footer_dots_read_the_platform_hue():
    """The footer row colours its dots from the palette, so no literal grey stays."""
    src = (stream_cheremsha_root() / "ui" / "main_window.py").read_text()
    block = src[src.index("def _refresh_footer") : src.index("def _on_tiktok_transport_clicked")]
    assert "palette()" in block
    assert "#85858b" not in block
    for token in ("twBar", "ytBar", "tkBar", "kkBar"):
        assert token in block, token


def test_qss_font_family_names_the_loaded_face():
    """The native QSS uses the bundled face; the old generic stacks are gone."""
    src = "\n".join(p.read_text() for p in NATIVE)
    assert '"Geist"' not in src
    assert '"Inter"' not in src
    assert '"IBM Plex Sans"' in UI_FONT_STACK
    assert UI_FONT_STACK.startswith('"IBM Plex Sans"')


def test_primary_button_qss_has_no_ring():
    """The amber fill carries the button: hover and press change the fill only."""
    qss = chrome_qss("a", "b", "c", "d")
    rule = qss[qss.index("QPushButton#cheremshaPrimaryButton {") :]
    head = rule[: rule.index("}") + 1]
    assert "border: none" in head, head
    assert "1px solid" not in head, head


def test_palette_is_the_only_python_source_of_colours():
    """A second palette file in Python is the drift this pass exists to kill."""
    allowed = {v.lower() for v in palette().values()}
    offenders = []
    for path in (stream_cheremsha_root() / "ui").glob("*.py"):
        if path.name == "palette.py":
            continue
        exempt = set(x.lower() for x in DATA_ALLOWLIST.get(path.name, []))
        for hex_value in HEX.findall(path.read_text()):
            if hex_value.lower() not in allowed and hex_value.lower() not in exempt:
                offenders.append((path.name, hex_value))
    assert offenders == []


def test_paths_are_the_same_root_the_qml_engine_uses():
    assert (stream_cheremsha_root() / "qml" / "components" / "ConnTheme.qml").is_file()
    assert Path(str(stream_cheremsha_root())).name == "stream_cheremsha"
