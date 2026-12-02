"""The Python mirror of the chrome palette.

`qml/components/ConnTheme.qml` is the single source of truth for every chrome colour.
The native QSS (`ui/main_window.py`, `ui/app_styles.py`) and the footer platform dots read
the values from here, so a second palette cannot drift into the native widgets: the rule is
gated by `tests/test_palette.py` and `tests/test_palette_drift.py`.

The file is parsed as text (no Qt engine, no QML import path needed), and token references
(`btnRest: raised`) are resolved, so `palette()["btnRest"]` is the same hex as
`palette()["raised"]` — the same value QML resolves at runtime.
"""

from __future__ import annotations

import re
from functools import lru_cache

from stream_cheremsha.paths import stream_cheremsha_root

_HEX = re.compile(r"#[0-9a-fA-F]{6}")
_PROP = re.compile(r"^\s*readonly property (color|int|real|string) (\w+):\s*(.+?)\s*$")


def conntheme_path():
    return stream_cheremsha_root() / "qml" / "components" / "ConnTheme.qml"


def _declared(text: str) -> dict[str, tuple[str, str]]:
    """`token name -> (qtype, raw value)`, comments stripped, quoted strings unwrapped."""
    raw: dict[str, tuple[str, str]] = {}
    for line in text.splitlines():
        code = line.split("//", 1)[0]
        m = _PROP.match(code)
        if m:
            raw[m.group(2)] = (m.group(1), m.group(3).strip().strip('"'))
    return raw


def _resolve(raw: dict[str, tuple[str, str]], name: str) -> tuple[str, str]:
    kind, value = raw[name]
    seen: set[str] = set()
    while value in raw and value not in seen:
        seen.add(value)
        kind, value = raw[value]
    return kind, value


@lru_cache(maxsize=1)
def palette() -> dict[str, str]:
    """Token name -> `#rrggbb`, cached at module level. The only Python palette source."""
    raw = _declared(conntheme_path().read_text(encoding="utf-8"))
    out: dict[str, str] = {}
    for name in raw:
        _kind, value = _resolve(raw, name)
        if _HEX.fullmatch(value):
            out[name] = value.lower()
    return out


def qss_tokens() -> dict[str, str]:
    """The same values, keyed for QSS f-strings: `f"background: {p['base']};"`."""
    return palette()


@lru_cache(maxsize=1)
def metrics() -> dict[str, int]:
    """The `readonly property int` tokens (the radius family, control heights)."""
    raw = _declared(conntheme_path().read_text(encoding="utf-8"))
    out: dict[str, int] = {}
    for name in raw:
        kind, value = _resolve(raw, name)
        if kind == "int" and value.isdigit():
            out[name] = int(value)
    return out


@lru_cache(maxsize=1)
def reals() -> dict[str, float]:
    """The `readonly property real` tokens (the press scale) — the same values QML resolves."""
    raw = _declared(conntheme_path().read_text(encoding="utf-8"))
    out: dict[str, float] = {}
    for name in raw:
        kind, value = _resolve(raw, name)
        if kind == "real":
            out[name] = float(value)
    return out


def qss_string_token(name: str) -> str:
    """A QML string token (the font stacks) for the QSS `font-family` declarations."""
    raw = _declared(conntheme_path().read_text(encoding="utf-8"))
    return _resolve(raw, name)[1]


def rgba(name: str, alpha: float) -> str:
    """A palette colour with an alpha, as a QSS `rgba()` string. Nothing outside the palette."""
    hex_value = palette()[name]
    red, green, blue = (int(hex_value[i : i + 2], 16) for i in (1, 3, 5))
    return f"rgba({red}, {green}, {blue}, {alpha})"


def palette_qml_ui_font() -> str:
    """The `uiFont` string from ConnTheme.qml, as Task 10's test reads it."""
    return qss_string_token("uiFont")


def qss_font_family(name: str) -> str:
    """A QML font-stack token as a QSS `font-family` value, each family quoted."""
    parts = [p.strip().strip('"') for p in qss_string_token(name).split(",")]
    out = []
    for part in parts:
        out.append(part if part in ("sans-serif", "serif", "monospace") else f'"{part}"')
    return ", ".join(out)
