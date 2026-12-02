"""One-time edit: collapse the radius vocabulary to the token family {5,6,8,12}.

Measured 2026-12-02: literal radii 7, 9, 10, 11, 13, 14, 15, 16 in the chrome. Mapping:
9 -> 6 (control), 10 -> 8 (card), 11 -> 8 (card), 7 -> 6, 13/14/15/16 -> 12 (panel).
Files that draw true circles (radius = size/2) are skipped: swatches, avatars, the switch
knob, the font-preview rings.
"""

from pathlib import Path
import re

QML = Path("src/stream_cheremsha/qml")
SKIP = {"CheremshaSwitch.qml", "CheremshaColorPicker.qml", "CheremshaFontPicker.qml",
        "AnalyticsPanel.qml"}
MAP = {
    "5": "ConnTheme.keycapRadius",
    "6": "ConnTheme.buttonRadius",
    "7": "ConnTheme.buttonRadius",
    "9": "ConnTheme.buttonRadius",
    "8": "ConnTheme.cardRadius",
    "10": "ConnTheme.cardRadius",
    "11": "ConnTheme.cardRadius",
    "12": "ConnTheme.panelRadius",
    "13": "ConnTheme.panelRadius",
    "14": "ConnTheme.panelRadius",
    "15": "ConnTheme.panelRadius",
    "16": "ConnTheme.panelRadius",
}
LITERAL = re.compile(r"radius:\s*([0-9]+)\s*(?=;|$)", re.MULTILINE)

changed = 0
for path in sorted(QML.rglob("*.qml")):
    if path.name in SKIP:
        continue
    text = path.read_text()
    out = LITERAL.sub(lambda m: "radius: " + MAP.get(m.group(1), m.group(1)), text)
    if out != text:
        path.write_text(out)
        changed += 1
        print(path.name)
print(changed, "files")
