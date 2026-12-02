"""One-time edit: every amber primary button drops its ring.

The rule is that a primary control changes fill only: rest accent, hover accentHover, press
accentDeep, no border. Nine sites carried `border.color: ConnTheme.accentDeep`.
"""

from pathlib import Path
import re

QML = Path("src/stream_cheremsha/qml")
FILES = [
    "components/SoundpadLibraryPanel.qml",
    "components/SoundpadEmptyState.qml",
    "components/ServiceHistoryPage.qml",
    "SoundpadView.qml",
    "DonationsView.qml",
    "WidgetsView.qml",
]
# border.width + border.color pairs, one-line and two-line forms.
TWO = re.compile(r"border\.width:\s*1\s*\n(\s*)border\.color:\s*ConnTheme\.accentDeep")
ONE = re.compile(r"border\.width:\s*1;\s*border\.color:\s*ConnTheme\.accentDeep")

for rel in FILES:
    p = QML / rel
    t = p.read_text()
    n = 0
    t, k = TWO.subn(lambda m: "border.width: 0", t)
    n += k
    t, k = ONE.subn("border.width: 0", t)
    n += k
    if n:
        p.write_text(t)
        print(rel, n)
