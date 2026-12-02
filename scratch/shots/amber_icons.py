"""Which icon names appear on an amber (primary) surface.

Window scan: for every `primary: true` / `primary: <cond>` site, collect the `iconName:` values
in the surrounding 14 lines (the property assignments of the same component instance).
"""

from pathlib import Path
import re

QML = Path("src/stream_cheremsha/qml")
pairs = {}
for f in sorted(QML.rglob("*.qml")):
    lines = f.read_text().split("\n")
    for i, line in enumerate(lines):
        if "primary: true" not in line and "primary: root" not in line:
            continue
        window = "\n".join(lines[max(0, i - 14) : i + 14])
        for m in re.findall(r'iconName:\s*"([^"]+)"', window):
            pairs.setdefault(f.name, set()).add(m)
        # single-line component with both properties
        for m in re.findall(r'iconName="([^"]+)"', window):
            pairs.setdefault(f.name, set()).add(m)
for name, icons in sorted(pairs.items()):
    print(name, sorted(icons))
