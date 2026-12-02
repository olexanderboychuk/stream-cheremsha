"""One-time edit: the four chrome platform marks take their own muted hue."""

from pathlib import Path
import sys

sys.path.insert(0, "src")
from stream_cheremsha.ui.palette import palette

MAP = {
    "platform_twitch.svg": "twBar",
    "platform_youtube.svg": "ytBar",
    "platform_tiktok.svg": "tkBar",
    "platform_kick.svg": "kkBar",
}

p = palette()
icons = Path("src/stream_cheremsha/assets/icons")
for name, token in MAP.items():
    path = icons / name
    t = path.read_text()
    old = "#a1a1a6"
    assert old in t, name
    path.write_text(t.replace(old, p[token]))
    print(name, p[token])
