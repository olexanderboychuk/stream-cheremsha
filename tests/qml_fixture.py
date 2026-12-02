"""Shared offscreen QML host for the component-level tests.

`render(source, size)` writes the source to a temp file, loads it in a `QQuickWidget` with the
app's own QML import path (`src/stream_cheremsha/qml`), shows it offscreen, pumps the loop so
bindings and component completion settle, and returns the widget. The tests read the component's
properties through `child_by_type`, which walks the item tree by `metaObject().className` —
`PySide6.QtQuick` exposes no `QQuickImage` / `QQuickRectangle`, so the class name is the seam.
"""

from __future__ import annotations

import tempfile
from pathlib import Path

import pytest
from PySide6.QtCore import QEventLoop as QtEventLoop
from PySide6.QtCore import QSize, QUrl
from PySide6.QtQuick import QQuickItem
from PySide6.QtQuickWidgets import QQuickWidget

from stream_cheremsha.paths import stream_cheremsha_root


def _base_class(obj) -> str:
    """QML components report `<Name>_QMLTYPE_<n>`; the name is what the tests ask for."""
    return obj.metaObject().className().split("_QMLTYPE")[0]


def child_by_type(root, class_name: str):
    """The first item whose component name matches, depth-first over the item tree."""
    items = root.findChildren(QQuickItem) if root is not None else []
    for obj in items:
        if _base_class(obj) == class_name:
            return obj
    return None


class QmlFixture:
    def __init__(self, app) -> None:
        self._app = app
        self._widgets = []
        self._dir = Path(tempfile.mkdtemp(prefix="qml_fixture_"))
        self._n = 0

    def _pump(self, ms: int) -> None:
        # A deleted PySide wrapper can make processEvents raise from inside a queued
        # signal; the widgets we care about are alive, so pump again.
        try:
            self._app.processEvents(QtEventLoop.ProcessEventsFlag.AllEvents, ms)
        except RuntimeError:
            self._app.processEvents(QtEventLoop.ProcessEventsFlag.AllEvents, ms)

    def render(self, source: str, size: tuple[int, int]) -> QQuickWidget:
        self._n += 1
        path = self._dir / f"fixture{self._n}.qml"
        path.write_text(source)
        w = QQuickWidget()
        w.engine().addImportPath(str(stream_cheremsha_root() / "qml"))
        w.setResizeMode(QQuickWidget.ResizeMode.SizeRootObjectToView)
        w.setSource(QUrl.fromLocalFile(str(path)))
        w.resize(QSize(*size))
        w.show()
        self._pump(300)
        self._widgets.append(w)
        assert w.status() == QQuickWidget.Status.Ready, w.errors()
        return w

    def close(self) -> None:
        for w in self._widgets:
            # Stop the engine's async jobs before the wrapper goes away.
            w.setSource(QUrl())
            w.deleteLater()
        self._widgets.clear()
        self._pump(100)


@pytest.fixture()
def qml_fixture(qapp):
    """Offscreen QML host for the component-level tests (re-exported in conftest)."""
    fx = QmlFixture(qapp)
    yield fx
    fx.close()
