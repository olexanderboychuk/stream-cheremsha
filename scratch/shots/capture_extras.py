"""Headless capture of the points settings dialog and the chat popout.

Run: QT_QPA_PLATFORM=offscreen .venv/bin/python scratch/shots/capture_extras.py
"""

from __future__ import annotations

import os
import sys

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
os.environ.setdefault("QT_QPA_PLATFORMTHEME", "")

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src"))

from PySide6.QtCore import QSettings
from PySide6.QtWidgets import QApplication

OUT = os.path.join(os.path.dirname(__file__), "out")
os.makedirs(OUT, exist_ok=True)


def main() -> None:
    app = QApplication(sys.argv)
    from stream_cheremsha.ui.app_styles import app_palette, popup_qss

    app.setPalette(app_palette())
    app.setStyleSheet(popup_qss())

    from stream_cheremsha import l10n
    from stream_cheremsha.ui.chat_popout import ChatPopoutWindow
    from stream_cheremsha.ui.main_window import MainWindow
    from stream_cheremsha.ui.points_settings_dialog import PointsSettingsDialog

    def tr(key: str, *_args: object) -> str:
        return l10n.tr("en", key)

    dlg = PointsSettingsDialog(
        parent=None,
        settings=QSettings("stream-cheremsha", "cheremsha"),
        tr=tr,
    )
    dlg.resize(520, 560)
    dlg.show()
    app.processEvents()
    app.processEvents()
    dlg.grab().save(os.path.join(OUT, "points_dialog.png"))
    dlg.close()

    win = MainWindow()
    win.resize(1680, 1050)
    win.show()
    app.processEvents()
    pop = ChatPopoutWindow(win)
    pop.show()
    app.processEvents()
    app.processEvents()
    pop.grab().save(os.path.join(OUT, "chat_popout.png"))
    pop.close()
    win.close()
    app.quit()


if __name__ == "__main__":
    main()
