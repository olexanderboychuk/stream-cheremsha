"""One-time palette propagation for the icon set (2026-12-02).

Every icon stroke/fill becomes a ConnTheme token value: `#85858b` -> muted, `#a1a1a6` -> ink2,
`currentColor` -> muted (Qt's SVG renderer resolves currentColor to black, which disappears on
the dark desk). The saturated brand copies in `assets/` are overlay art and are not in this
directory.
"""

from pathlib import Path
import re

ICONS = Path("src/stream_cheremsha/assets/icons")

HEX = {
    "#85858b": "#8f8c8a",   # muted
    "#a1a1a6": "#b9b6b4",   # ink2
    "#5f5f63": "#4b4846",   # cardTop
    "#3a3a3d": "#4b4846",
    "#2a2a2c": "#2b2927",   # cardEdge
    "#ededed": "#ededed",   # ink
}
LITERAL = {
    'stroke="currentColor"': 'stroke="#8f8c8a"',
    'fill="rgba(241,245,249,0.12)"': 'fill="rgba(237,237,237,0.10)"',
}


def convert(text: str) -> str:
    def hex_sub(m):
        return HEX.get(m.group(0).lower(), m.group(0))

    out = re.sub(r"#[0-9a-fA-F]{6}", hex_sub, text)
    for a, b in LITERAL.items():
        out = out.replace(a, b)
    return out


changed = []
for f in sorted(ICONS.glob("*.svg")):
    t = f.read_text()
    c = convert(t)
    if c != t:
        f.write_text(c)
        changed.append(f.name)
print(len(changed), "icons updated")
