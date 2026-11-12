"""The splash must load in the engine the app builds for it.

SplashScreen.qml draws chrome, so it reads ConnTheme (the `components`
module). The splash window is created before MainWindow, in its own
QQuickView, and `import components` resolves only when that engine has
the package `qml/` directory registered as an import path — the same thing
`ui/main_window.py::_setup_qml_import_path` does for every view widget.
This test pins that guarantee so the splash can never load with a
"module 'components' is not installed" error.
"""

from __future__ import annotations

from PySide6.QtQuick import QQuickView

from stream_cheremsha.app.main import build_splash


def test_splash_engine_loads_splash_qml(qapp) -> None:
    # setSource loads the QML synchronously, so no event pumping is needed.
    view = build_splash()
    assert view.status() == QQuickView.Status.Ready
    assert list(view.errors()) == []
    assert view.rootObject() is not None
