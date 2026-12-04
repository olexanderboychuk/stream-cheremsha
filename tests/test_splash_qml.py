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

from pathlib import Path

from PySide6.QtGui import QImage
from PySide6.QtQuick import QQuickView

from stream_cheremsha.app.main import build_splash
from stream_cheremsha.paths import stream_cheremsha_root


def test_splash_engine_loads_splash_qml(qapp) -> None:
    # setSource loads the QML synchronously, so no event pumping is needed.
    view = build_splash()
    assert view.status() == QQuickView.Status.Ready
    assert list(view.errors()) == []
    assert view.rootObject() is not None


def test_splash_scene_blends_into_the_graphite_surface(qapp) -> None:
    view = build_splash()
    source = Path(view.source().toLocalFile()).read_text()
    assert "NumberAnimation on opacity" not in source

    image = QImage(str(stream_cheremsha_root() / "assets" / "splash_scene.png"))
    assert (image.width(), image.height()) == (1024, 1536)
    assert image.hasAlphaChannel()
    assert image.pixelColor(0, 768).alpha() == 0
    assert image.pixelColor(256, 768).alpha() == 255
