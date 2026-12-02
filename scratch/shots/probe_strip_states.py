"""Render the strip in both states, in both locales, with the real chrome QSS.

The words come from `on_air_state`, so the probe shows what the desk shows.
"""

import time

from PySide6.QtWidgets import QApplication, QWidget

from stream_cheremsha.l10n import tr
from stream_cheremsha.ui.app_styles import chrome_qss
from stream_cheremsha.ui.on_air_strip import OnAirStrip, on_air_state

app = QApplication([])
host = QWidget()
host.setStyleSheet(chrome_qss(chevron_url="", chevron_up_url="", clear_url="", check_url=""))
host.setFixedSize(240, 200)

started = int(time.time() * 1000) - 761_000  # 12 min 41 s on air

for i, (locale, live) in enumerate((("uk", False), ("uk", True), ("en", False), ("en", True))):
    trf = lambda key, **kw: tr(locale, key, **kw)
    strip = OnAirStrip(trf)
    strip.setParent(host)
    strip.move(10, 8 + i * 48)
    strip.resize(220, 44)
    dot, title, sub, key = on_air_state(
        {"tiktok": live},
        started if live else None,
        "oleks",
        "Ctrl+1" if live else "",
        locale,
    )
    strip.set_state(dot == "live", title, sub, key)

host.show()
host.grab().save("scratch/shots/out/z9_states.png")
