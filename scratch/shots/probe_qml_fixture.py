"""Print the class names of the items under a QQuickWidget root."""

import os
import sys
import tempfile
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
sys.path.insert(0, "src")
sys.path.insert(0, ".")

from PySide6.QtCore import QEventLoop as QtEventLoop, QSize, QUrl
from PySide6.QtQuick import QQuickItem
from PySide6.QtWidgets import QApplication
from PySide6.QtQuickWidgets import QQuickWidget

from stream_cheremsha.paths import stream_cheremsha_root

app = QApplication(sys.argv)
src = (
    "import QtQuick\nimport components\nRectangle { color: ConnTheme.base;"
    ' ConnPillButton { primary: true; text: "Go live" } }'
)
p = Path(tempfile.mkdtemp()) / "f.qml"
p.write_text(src)
w = QQuickWidget()
w.engine().addImportPath(str(stream_cheremsha_root() / "qml"))
w.setResizeMode(QQuickWidget.ResizeMode.SizeRootObjectToView)
w.setSource(QUrl.fromLocalFile(str(p)))
w.resize(QSize(220, 60))
w.show()
app.processEvents(QtEventLoop.ProcessEventsFlag.AllEvents, 300)
print("status", w.status(), w.errors())
root = w.rootObject()
print("root class:", root.metaObject().className())
for o in root.findChildren(QQuickItem):
    print(" item:", o.metaObject().className(), repr(o.property("text")))
