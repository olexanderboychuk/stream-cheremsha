"""One-time palette propagation for the native QSS (2026-12-02).

Every chrome hex in the native widgets becomes a ConnTheme token value, so the native
stylesheet and the QML views read one palette. The map is the token set in
`qml/components/ConnTheme.qml`; see `.agent/decisions/ui_visual_tokens.md`.
Idempotent: old hexes are keys, new ones are not.
"""

from pathlib import Path
import re

UI = Path("src/stream_cheremsha/ui")

HEX = {
    # surfaces
    "#141415": "#151413",   # base
    "#0f0f10": "#100f10",   # sidebar
    "#19191b": "#1c1a19",   # cardBase
    "#232325": "#262423",   # raised
    "#1a1a1c": "#1a1918",   # fieldBg
    # hairlines and interactive outlines (the two line roles, one step brighter)
    "#2a2a2c": "#2b2927",   # cardEdge
    "#3a3a3d": "#4b4846",   # cardTop
    "#4a4a4d": "#4b4846",   # the old "strong" step collapses into cardTop
    # text greys: two roles, far apart
    "#a1a1a6": "#b9b6b4",   # ink2
    "#85858b": "#8f8c8a",   # muted
    # amber: the ring hairline is gone; press is the deep token
    "#8f5216": "#b8681f",   # accentDeep
    "#6b4a22": "#b8681f",
    # danger roles: the pair the pills use (dark tint, tinted red text)
    "#4a2527": "#2c1a20",   # pillNegativeBg
    "#e08585": "#ef6b70",   # negativeOnTint
}
RGB = {
    "rgba(10, 11, 14": "rgba(16, 15, 16",   # sidebar, as an alpha veil
    "rgba(12, 14, 20": "rgba(16, 15, 16",
}

FILES = [
    "main_window.py",
    "chat_popout.py",
    "chat_formatting.py",
    "cheremsha_switch.py",
    "widgets_qml_api.py",
    "app_styles.py",
]


def convert(text: str) -> str:
    def hex_sub(m):
        return HEX.get(m.group(0).lower(), m.group(0))

    out = re.sub(r"#[0-9a-fA-F]{6}", hex_sub, text)
    for a, b in RGB.items():
        out = out.replace(a, b)
    return out


changed = []
for name in FILES:
    p = UI / name
    t = p.read_text()
    c = convert(t)
    if c != t:
        p.write_text(c)
        changed.append(name)
print(len(changed), "files updated:", changed)
