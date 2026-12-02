"""One-time palette propagation: cold graphite chrome -> warm graphite ramp (2026-12-02).

Applies to QML app chrome only (src/stream_cheremsha/qml). Overlay HTML in overlays/ and the
viewer-facing docks/ are untouched: those are OBS browser sources, the product's output.
The map is the token set in `qml/components/ConnTheme.qml` (see
`.agent/decisions/ui_visual_tokens.md`), so every chrome hex becomes a token value.
Idempotent: old hexes are keys, new ones are not.
"""

from pathlib import Path
import re

QML = Path("src/stream_cheremsha/qml")

# Old ramp -> warm ramp. Keys are the cold chrome hexes, values are ConnTheme token values.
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
    "#5f5f63": "#4b4846",
    # text greys: two roles, far apart
    "#a1a1a6": "#b9b6b4",   # ink2
    "#85858b": "#8f8c8a",   # muted
    # amber: the ring hairline is gone, hover/press stay as the token pair
    "#8f5216": "#b8681f",   # accentHair (ring) -> accentDeep
    "#6b4a22": "#b8681f",   # amber-brown hairline -> accentDeep
    # danger roles: the pair the pills use (dark tint, tinted red text)
    "#4a2527": "#2c1a20",   # pillNegativeBg
    "#23161a": "#2c1a20",
    "#e08585": "#ef6b70",   # negativeOnTint
    # chrome ramp leftovers in the layout preview / status text
    "#5eead4": "#4cc38a",
}
RGB = {
    "rgba(25, 25, 27": "rgba(28, 26, 25",     # cardBase
    "rgba(25,25,27": "rgba(28,26,25",
    "rgba(15, 15, 16": "rgba(16, 15, 16",     # sidebar
    "rgba(15,15,16": "rgba(16,15,16",
    "rgba(35, 35, 37": "rgba(38, 36, 35",     # raised
    "rgba(35,35,37": "rgba(38,36,35",
}


def convert(text: str) -> str:
    def hex_sub(m):
        return HEX.get(m.group(0).lower(), m.group(0))

    out = re.sub(r"#[0-9a-fA-F]{6}", hex_sub, text)
    for a, b in RGB.items():
        out = out.replace(a, b)
    return out


changed = []
for f in sorted(QML.rglob("*.qml")):
    if f.name == "ConnTheme.qml":
        continue
    t = f.read_text()
    c = convert(t)
    if c != t:
        f.write_text(c)
        changed.append(f)
print(f"{len(changed)} files updated")
