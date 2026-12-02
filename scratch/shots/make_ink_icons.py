"""Create the ink variants of every icon that sits on the amber primary fill.

A glyph on amber must read as dark ink (`accentFg #1a1208`); the shared grey glyph is the
secondary variant. One file per icon, geometry unchanged.
"""

from pathlib import Path
import re

ICONS = Path("src/stream_cheremsha/assets/icons")
INK = "#1a1208"

NAMES = [
    "web_plus",
    "web_copy",
    "check",
    "editor_grid",
    "editor_fit",
    "edit",
    "arrow-right",
    "play",
    "stop",
    "plus",
]

for name in NAMES:
    src = ICONS / f"{name}.svg"
    text = src.read_text()
    out = re.sub(r'(stroke=")#[0-9a-fA-F]{6}(")', rf"\g<1>{INK}\g<2>", text)
    out = re.sub(r'(fill=")#[0-9a-fA-F]{6}(")', rf"\g<1>{INK}\g<2>", out)
    # The inner tint panel reads as a slightly darker amber wash on the fill.
    out = out.replace('fill="rgba(237,237,237,0.10)"', 'fill="rgba(26,18,8,0.12)"')
    (ICONS / f"{name}_ink.svg").write_text(out)
    print(f"{name}_ink.svg", INK in out)
