"""Render the strip with the real chrome QSS and measure the keycap box."""

from PySide6.QtWidgets import QApplication, QLabel, QWidget

from stream_cheremsha.l10n import tr
from stream_cheremsha.ui.app_styles import chrome_qss
from stream_cheremsha.ui.on_air_strip import OnAirStrip

app = QApplication([])
host = QWidget()
host.setStyleSheet(chrome_qss(chevron_url="", chevron_up_url="", clear_url="", check_url=""))
host.setFixedSize(230, 60)
strip = OnAirStrip(lambda key, **kw: tr("en", key, **kw))
strip.setParent(host)
strip.move(10, 8)
strip.resize(210, 44)
host.show()
host.grab().save("scratch/shots/out/z9_qss.png")
for lbl in strip.findChildren(QLabel):
    print(repr(lbl.text()), "box", lbl.x(), lbl.y(), lbl.width(), lbl.height(), "hint", lbl.sizeHint().width())
