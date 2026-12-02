"""The chrome token layer: one ramp, two greys, platform hues, pill tints, one radius family.

Every value here is the approved premium-pass palette (`unslop/color-design.md`). The test
parses `ConnTheme.qml` textually so the rules hold even when no Qt engine is available, and
computes WCAG ratios / HSL bands so a later value change cannot quietly drop contrast.

`tkBar` (`#66b7b4`) and `ytBar` (`#c16767`) sit at the approved hues with lightness nudged
into the 55-65 band; the design draft's `#5fb0ad` / `#c05858` measured 53.1 / 54.9.
"""

from __future__ import annotations

import re
from pathlib import Path

import stream_cheremsha
from stream_cheremsha.paths import stream_cheremsha_root

CONN_THEME = stream_cheremsha_root() / "qml" / "components" / "ConnTheme.qml"

_PROP = re.compile(r"^\s*readonly property (color|int|string) (\w+):\s*(.+?)\s*$")


def _declared(text: str) -> dict[str, tuple[str, str]]:
    """`token name -> (qtype, raw value)`, comments stripped, quoted strings unwrapped."""
    raw: dict[str, tuple[str, str]] = {}
    for line in text.splitlines():
        code = line.split("//", 1)[0]
        m = _PROP.match(code)
        if m:
            raw[m.group(2)] = (m.group(1), m.group(3).strip().strip('"'))
    return raw


def load_tokens(text: str | None = None) -> dict[str, str | int]:
    """Token map with references resolved, so `btnRest: raised` compares equal to `#262423`."""
    raw = _declared(CONN_THEME.read_text() if text is None else text)
    out: dict[str, str | int] = {}
    for name in raw:
        kind, value = raw[name]
        seen: set[str] = set()
        while value in raw and value not in seen:
            seen.add(value)
            kind, value = raw[value]
        out[name] = int(value) if kind == "int" and value.lstrip("-").isdigit() else value
    return out


tokens = load_tokens()


def _rgb(hex_value: str) -> tuple[int, int, int]:
    body = hex_value.lstrip("#")
    return tuple(int(body[i : i + 2], 16) for i in (0, 2, 4))


def _linear(channel: int) -> float:
    value = channel / 255
    return value / 12.92 if value <= 0.03928 else ((value + 0.055) / 1.055) ** 2.4


def luminance(hex_value: str) -> float:
    red, green, blue = (_linear(c) for c in _rgb(hex_value))
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


def contrast(fg: str, bg: str) -> float:
    a, b = luminance(fg), luminance(bg)
    return (max(a, b) + 0.05) / (min(a, b) + 0.05)


def hsl(hex_value: str) -> tuple[float, float, float]:
    """Hue (deg), saturation (%), lightness (%) — the WCAG-adjacent HSL used by the band rule."""
    red, green, blue = (c / 255 for c in _rgb(hex_value))
    top, bottom = max(red, green, blue), min(red, green, blue)
    lightness = (top + bottom) / 2
    if top == bottom:
        return 0.0, 0.0, lightness * 100
    delta = top - bottom
    saturation = delta / (2 - top - bottom) if lightness > 0.5 else delta / (top + bottom)
    if red == top:
        hue = (green - blue) / delta % 6
    elif green == top:
        hue = (blue - red) / delta + 2
    else:
        hue = (red - green) / delta + 4
    return hue * 60, saturation * 100, lightness * 100


def test_token_file_exists_and_is_a_singleton():
    assert CONN_THEME.is_file()
    assert stream_cheremsha_root().name == "stream_cheremsha"
    text = CONN_THEME.read_text()
    assert text.startswith("pragma Singleton")
    assert len(tokens) >= 30, "the token layer must be the single source of the palette"


def test_ramp_and_text_tokens():
    assert tokens["base"] == "#151413"
    assert tokens["sidebar"] == "#100f10"
    assert tokens["cardBase"] == "#1c1a19"
    assert tokens["raised"] == "#262423"
    assert tokens["fieldBg"] == "#1a1918"
    assert tokens["cardEdge"] == "#2b2927"
    assert tokens["cardTop"] == "#4b4846"
    assert tokens["focusRing"] == "#8f8c8a"
    assert tokens["ink"] == "#ededed"
    assert tokens["ink2"] == "#b9b6b4"
    assert tokens["muted"] == "#8f8c8a"
    # The ramp is a single family: low-chroma surfaces, no blue cast.
    for surface in ("base", "sidebar", "cardBase", "raised", "fieldBg"):
        red, green, blue = _rgb(tokens[surface])
        assert blue <= red, surface
        assert max(red, green, blue) - min(red, green, blue) <= 3, surface


def test_text_contrast_floors():
    floors = {
        ("ink", "base"): 7.0,
        ("ink", "sidebar"): 7.0,
        ("ink", "cardBase"): 7.0,
        ("ink", "raised"): 7.0,
        ("ink", "fieldBg"): 7.0,
        ("ink2", "base"): 4.5,
        ("ink2", "cardBase"): 4.5,
        ("ink2", "raised"): 4.5,
        ("ink2", "fieldBg"): 4.5,
        ("muted", "base"): 4.5,
        ("muted", "cardBase"): 4.5,
        ("muted", "raised"): 4.5,
        ("muted", "fieldBg"): 4.5,
    }
    for (fg, bg), floor in floors.items():
        ratio = contrast(tokens[fg], tokens[bg])
        assert ratio >= floor, f"{fg} on {bg}: {ratio:.2f} < {floor}"


def test_the_two_text_greys_are_far_apart():
    # Hierarchy comes from luminance distance, not from a third grey.
    assert luminance(tokens["ink2"]) / luminance(tokens["muted"]) >= 1.3
    assert tokens["ink2"] != tokens["muted"]


def test_surface_tone_steps_are_visible():
    # Surfaces separate by tone step: each step up is measurably lighter than the one below.
    assert luminance(tokens["cardBase"]) > luminance(tokens["base"])
    assert luminance(tokens["raised"]) > luminance(tokens["cardBase"])
    assert luminance(tokens["cardTop"]) > luminance(tokens["cardEdge"])


def test_platform_hues_in_band():
    for name in ("tkBar", "twBar", "ytBar", "kkBar"):
        _hue, sat, light = hsl(tokens[name])
        assert 55 <= light <= 65, f"{name} lightness {light:.1f}"
        assert sat <= 45, f"{name} saturation {sat:.1f}"
    assert tokens["tkBar"] == "#66b7b4"
    assert tokens["twBar"] == "#8b7fc7"
    assert tokens["ytBar"] == "#c16767"
    assert tokens["kkBar"] == "#6bb86a"
    for pair in ("tk", "tw", "yt", "kk"):
        assert tokens[f"{pair}Hi"] == tokens[f"{pair}Bar"]
    # No platform hue outshines the accent.
    for name in ("tkBar", "twBar", "ytBar", "kkBar"):
        assert hsl(tokens[name])[1] < hsl(tokens["accent"])[1], name


def test_pill_pairs_pass_contrast():
    assert tokens["pillLiveBg"] == "#2a1c10"
    assert tokens["pillPositiveBg"] == "#172a1d"
    assert tokens["pillNegativeBg"] == "#2c1a20"
    assert contrast(tokens["accentInk"], tokens["pillLiveBg"]) >= 4.5
    assert contrast(tokens["positive"], tokens["pillPositiveBg"]) >= 4.5
    assert contrast(tokens["negativeOnTint"], tokens["pillNegativeBg"]) >= 4.5
    # A pill is a dark tint under the hue, never a saturated fill with light text.
    for tint in ("pillLiveBg", "pillPositiveBg", "pillNegativeBg"):
        assert luminance(tokens[tint]) <= 0.02, tint
        assert hsl(tokens[tint])[1] <= 45, tint


def test_platform_tile_tints_are_the_hue_over_raised():
    for pair, bar in (("tk", "tkBar"), ("tw", "twBar"), ("yt", "ytBar"), ("kk", "kkBar")):
        tint = tokens[f"{pair}Tint"]
        hue, sat, _light = hsl(tint)
        bar_hue, bar_sat, _bar_light = hsl(tokens[bar])
        assert abs(hue - bar_hue) < 20, f"{pair}Tint hue drifted"
        assert sat <= 15, f"{pair}Tint is a tint, not a fill"
        assert sat <= bar_sat, f"{pair}Tint is more saturated than the hue"
        # The tile sits on the raised surface as a tone step, and the hue on it reads.
        assert 0.01 <= luminance(tint) <= 0.035, f"{pair}Tint is not a tint"
        assert contrast(tokens[bar], tint) >= 3.0, f"{pair} hue on its own tile"


def test_radius_scale():
    assert tokens["panelRadius"] == 12
    assert tokens["cardRadius"] == 8
    assert tokens["fieldRadius"] == 6
    assert tokens["buttonRadius"] == 6
    assert tokens["chipRadius"] == 6
    assert tokens["keycapRadius"] == 5


def test_ring_and_icon_ink():
    assert "accentHair" not in tokens
    assert "checkEdge" not in tokens
    assert tokens["iconInk"] == "#ededed"
    assert tokens["iconOnAccent"] == "#1a1208"
    assert tokens["accentBtnRest"] == tokens["accent"]
    assert tokens["accentBtnHover"] == "#c97a24"
    assert tokens["accentBtnPress"] == tokens["accentDeep"]
    # The amber fill is dark enough for its own ink glyph.
    assert contrast(tokens["accentFg"], tokens["accent"]) >= 4.5
    assert contrast(tokens["iconOnAccent"], tokens["accent"]) >= 4.5


def test_the_ramp_is_not_pure_gray():
    # The desk is a night studio: the ramp carries a hair of warmth, saturation < 10%.
    for surface in ("base", "sidebar", "cardBase", "raised", "fieldBg"):
        _hue, sat, _light = hsl(tokens[surface])
        assert 0 < sat < 10, f"{surface} saturation {sat:.1f}"


def test_switch_geometry_is_unchanged():
    assert tokens["switchW"] == 40
    assert tokens["switchH"] == 22
    assert tokens["switchKnob"] == 14
    assert tokens["controlH"] == 34
    assert tokens["compactH"] == 32
    assert tokens["rowH"] == 36


def test_ui_font_is_the_bundled_face():
    assert tokens["uiFont"].split(",")[0].strip().strip('"') == "IBM Plex Sans"
