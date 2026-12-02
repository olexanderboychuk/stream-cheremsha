"""Chrome census — objective counts over the app chrome, for before/after comparison.

Run: .venv/bin/python scratch/shots/chrome_census.py [--json]

Counts, per file, in `src/stream_cheremsha/qml` and the native QSS files:
- distinct hexes (palette drift), and the hexes that are not in ConnTheme's token set;
- literal `radius:` values outside the radius family {5, 6, 8, 12};
- animation `duration:` values outside the feedback band 100-200ms;
- `Animation.Infinite`, `gradient:`, `radius: 999` pills, emoji, and text glyphs used as icons.

Exits 0 always; it reports, it does not gate. The gating lives in the tests.
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path("src/stream_cheremsha")
QML = ROOT / "qml"
NATIVE = [ROOT / "ui" / "main_window.py", ROOT / "ui" / "app_styles.py", ROOT / "ui" / "palette.py"]
TOKENS = QML / "components" / "ConnTheme.qml"

RADIUS_FAMILY = {5, 6, 8, 12}
BAND = (100, 200)
# Files that draw true circles (avatars, dots, knobs) — radius is geometry, not chrome.
RADIUS_ALLOWLIST = {"CheremshaColorPicker.qml", "CheremshaCalendar.qml", "AnalyticsPanel.qml",
                    "BigPictureAnalyticsPanel.qml", "CheremshaKeycap.qml"}
# Data presets keep raw hexes on purpose: viewer-facing output and user-picked colours.
HEX_ALLOWLIST_DIRS = [ROOT / "overlays", ROOT / "docks"]
GLYPHS = "☰×↻→•⌄↑↓✕✓▾⌕★☆✨🚀"
EMOJI = re.compile("[\U0001F000-\U0001FAFF\U00002600-\U000027BF\U0001F100-\U0001F1FF]")


def hexes(text: str) -> list[str]:
    return [h.lower() for h in re.findall(r"#[0-9a-fA-F]{6}", text)]


def tokens() -> set[str]:
    return {h.lower() for h in re.findall(r'#[0-9a-fA-F]{6}', TOKENS.read_text())}


def main() -> int:
    as_json = "--json" in sys.argv
    token_set = tokens()
    qml_files = sorted(p for p in QML.rglob("*.qml"))
    rows = []
    for path in qml_files + [p for p in NATIVE if p.exists()]:
        text = path.read_text()
        rel = str(path.relative_to(ROOT))
        radii = [int(v) for v in re.findall(r"radius:\s*(\d+)", text)]
        durations = [int(v) for v in re.findall(r"duration:\s*(\d+)", text)]
        rows.append({
            "file": rel,
            "hexes": len(set(hexes(text))),
            "off_token": sorted(set(hexes(text)) - token_set),
            "bad_radius": sorted(r for r in radii if r not in RADIUS_FAMILY
                                 and path.name not in RADIUS_ALLOWLIST),
            "bad_duration": sorted(d for d in durations if not BAND[0] <= d <= BAND[1]),
            "infinite": text.count("Animation.Infinite"),
            "gradient": len(re.findall(r"gradient\s*:", text)) + text.count("qlineargradient")
                        + text.count("radialgradient"),
            "pill": len(re.findall(r"radius:\s*(999|\d{4,})", text)),
            "emoji": len(EMOJI.findall(text)),
            "glyphs": sum(text.count(g) for g in GLYPHS),
        })

    totals = {k: sum(r[k] if isinstance(r[k], int) else len(r[k]) for r in rows)
              for k in ("hexes", "off_token", "bad_radius", "bad_duration", "infinite",
                        "gradient", "pill", "emoji", "glyphs")}

    if as_json:
        print(json.dumps({"totals": totals, "rows": rows}, indent=2))
        return 0

    print(f"TOKEN SET: {len(token_set)} hexes in ConnTheme.qml")
    print(f"TOTALS: {totals}")
    for row in rows:
        flags = {k: v for k, v in row.items() if v not in ([], 0)}
        print(f"{row['file']}: {flags}")
    return 0


main()
