"""One-time edit: drop the hairline on surface tones.

Cards, panels, sections, rows and preview frames sit on a panel one tone step below it, so the
tone step is the separator and the outline is a second, decorative one. Controls (buttons,
fields, chips, keycaps) keep their rings: the block is skipped when it is a `background:` seam
or carries an input control.
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, "tests")
from test_panel_radii import _rectangle_blocks  # noqa: E402

QML = Path("src/stream_cheremsha/qml")
CONTROLS = ("TextInput", "Button", "Switch", "TextArea", "ComboBox", "Slider", "Repeater")
DROP = re.compile(r"^\s*(border\.width:\s*1;|border\.width: 1$|border\.color: (?!.*accent)|Behavior on border\.color)")
ONELINE = re.compile(r"border\.width:\s*1;\s*border\.color:[^}\n]*")


def surface(block):
    own = []
    depth = 0
    for line in block.split("\n"):
        s = line.strip()
        if depth == 1 and s:
            own.append(s)
        depth += line.count("{") - line.count("}")
    filled = any(l.startswith(("anchors.fill: parent", "Layout.fillWidth: true")) for l in own)
    family = any("radius: ConnTheme.cardRadius" in l or "radius: ConnTheme.panelRadius" in l for l in own)
    painted = any("color:" in l and "cardBase" in l and "?" not in l for l in own)
    ringed = any(l.startswith("border.width: 1") for l in own)
    return filled and family and painted and ringed


def clean(block):
    block = ONELINE.sub("border.width: 0", block)
    return "\n".join(l for l in block.split("\n") if not DROP.match(l))


total = 0
for path in sorted(QML.rglob("*.qml")):
    if path.name in ("ConnTheme.qml", "CheremshaColorPicker.qml", "CheremshaFontPicker.qml"):
        continue
    text = path.read_text()
    out = text
    n = 0
    for block in _rectangle_blocks(text):
        if not surface(block):
            continue
        start = out.find(block)
        if start < 0:
            continue  # outer block already rewritten
        if out[max(0, start - 14) : start].rstrip().endswith("background:"):
            continue
        if any(c in block for c in CONTROLS):
            continue
        out = out[:start] + clean(block) + out[start + len(block) :]
        n += 1
    if n:
        path.write_text(out)
        print(path.name, n)
        total += n
print(total, "surfaces")
