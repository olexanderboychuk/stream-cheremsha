"""Headless screenshot capture of the Cheremsha main window tabs.

Run: QT_QPA_PLATFORM=offscreen .venv/bin/python scratch/shots/capture.py
"""

from __future__ import annotations

import os
import sys

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
os.environ.setdefault("QT_QPA_PLATFORMTHEME", "")

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src"))

from PySide6.QtCore import QEventLoop as QtEventLoop
from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication
from qasync import QEventLoop

OUT = os.path.join(os.path.dirname(__file__), "out")
os.makedirs(OUT, exist_ok=True)

W, H = 1680, 1050


def main() -> None:
    app = QApplication(sys.argv)
    # Same startup order as app/main.py: the bundled face is registered before any layout.
    from stream_cheremsha.ui.ui_font import register_ui_fonts

    register_ui_fonts()
    from stream_cheremsha.ui.app_styles import app_palette, popup_qss

    app.setPalette(app_palette())
    app.setStyleSheet(popup_qss())
    loop = QEventLoop(app)
    import asyncio

    asyncio.set_event_loop(loop)

    from stream_cheremsha.ui.main_window import MainWindow

    win = MainWindow()
    win.resize(W, H)
    win.show()

    indices = []
    stack = getattr(win, "_stack", None)
    if stack is not None:
        indices = list(range(stack.count()))

    def shoot(idx: int) -> None:
        pm = win.grab()
        pm.save(os.path.join(OUT, f"tab{idx:02d}.png"))

    bp_index = getattr(win, "_IX_BIG_PICTURE", None)

    def step(i: int) -> None:
        if i >= len(indices):
            app.quit()
            return
        idx = indices[i]
        if idx == bp_index:
            # The Big Picture page only composes when entered through the toggle
            # (it loads its QML panels and reparents the chat). Capture the real
            # mode, then leave, so the following tabs see the normal shell.
            win._enter_big_picture()
            # Offscreen "fullscreen" reports a tiny virtual screen; force the real
            # desktop proportions so the three-panel split is judged as in the app.
            win.showNormal()
            win.resize(W, H)
            app.processEvents()
            app.processEvents()
            shoot(idx)
            win._exit_big_picture()
        else:
            print(f"entering tab {idx}", flush=True)
            try:
                win._set_main_page(idx)
            except Exception as exc:  # noqa: BLE001
                print(f"tab {idx} failed: {exc}", flush=True)
            # QML settles asynchronously (component completion, bindings,
            # animations), so pump the loop for a moment before grabbing:
            # an immediate grab catches half-applied state.
            app.processEvents(QtEventLoop.ProcessEventsFlag.AllEvents, 250)
            app.processEvents(QtEventLoop.ProcessEventsFlag.AllEvents, 250)
            shoot(idx)
        QTimer.singleShot(120, lambda: step(i + 1))

    QTimer.singleShot(400, lambda: step(0))
    with loop:
        loop.run_forever()


if __name__ == "__main__":
    main()
