"""QML component sheet: the shared control language, rendered headless.

Run: QT_QPA_PLATFORM=offscreen .venv/bin/python scratch/shots/premium_qml.py
"""

from __future__ import annotations

import os
import sys

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src"))

from PySide6.QtCore import QEventLoop as QtEventLoop
from PySide6.QtCore import QUrl
from PySide6.QtQuickControls2 import QQuickStyle
from PySide6.QtQuickWidgets import QQuickWidget
from PySide6.QtWidgets import QApplication

ROOT = os.path.join(os.path.dirname(__file__), "..", "..", "src", "stream_cheremsha")
QML = os.path.join(ROOT, "qml")
OUT = os.path.join(os.path.dirname(__file__), "out")
os.makedirs(OUT, exist_ok=True)

SOURCE = """
import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import components

Rectangle {
    width: 900
    height: 1120
    color: ConnTheme.base

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 18
        spacing: 14

        Text { text: "QML control language - rest / disabled / keyboard focus"
               color: ConnTheme.ink; font.pixelSize: 15; font.weight: Font.Medium }

        RowLayout {
            spacing: 10
            ConnPillButton { text: "Secondary" }
            ConnPillButton { text: "Go live"; primary: true }
            ConnPillButton { text: "Secondary"; enabled: false }
            ConnPillButton { text: "Go live"; primary: true; enabled: false }
            ConnPillButton { text: "With glyph"; iconName: "gear.svg" }
            Item { Layout.fillWidth: true }
            Text { text: "buttons"; color: ConnTheme.muted; font.pixelSize: 10 }
        }

        RowLayout {
            spacing: 12
            CheremshaSwitch { checked: true }
            CheremshaSwitch { }
            CheremshaSwitch { checked: true; enabled: false }
            CheremshaSwitch { id: swFocus; Component.onCompleted: forceActiveFocus() }
            CheremshaSlider { Layout.preferredWidth: 150; from: 0; to: 100; value: 62 }
            CheremshaSlider { Layout.preferredWidth: 150; from: 0; to: 100; value: 30
                              id: slFocus; Component.onCompleted: forceActiveFocus() }
            Item { Layout.fillWidth: true }
            Text { text: "switches + sliders"; color: ConnTheme.muted; font.pixelSize: 10 }
        }

        RowLayout {
            spacing: 10
            CheremshaKeycap { keyText: "Ctrl+K" }
            CheremshaKeycap { keyText: "" }
            CheremshaKeycap { keyText: ""; id: kcFocus; Component.onCompleted: forceActiveFocus() }
            CheremshaKeycap { keyText: "F7"; enabled: false }
            CheremshaCategoryChip { text: "All"; active: true }
            CheremshaCategoryChip { text: "Alerts" }
            CheremshaCategoryChip { text: "Fun" }
            CheremshaPlayButton { id: pb }
            CheremshaPlayButton { playing: true }
            CheremshaPlayButton { enabled: false }
            CheremshaPlayButton { loading: true }
            Item { Layout.fillWidth: true }
            Text { text: "keycaps, chips, play"; color: ConnTheme.muted; font.pixelSize: 10 }
        }

        CollapseHandle { id: ch; title: "Platform card";
                         Component.onCompleted: forceActiveFocus() }

        RowLayout {
            Layout.fillWidth: true
            spacing: 8
            ConnLinkButton { text: "Open OBS" }
            ConnLinkButton { text: "Open OBS"; enabled: false }
            Item { Layout.fillWidth: true }
            Text { text: "links"; color: ConnTheme.muted; font.pixelSize: 10 }
        }

        RowLayout {
            Layout.fillWidth: true
            Layout.topMargin: 8
            spacing: 12
            CheremshaServiceCard {
                Layout.fillWidth: true
                Layout.preferredHeight: 196
                title: "Donatik"
                description: "Підключіть акаунт, щоб бачити донати у чаті й озвучувати їх."
                iconSource: Qt.resolvedUrl(
                    "../../../src/stream_cheremsha/assets/icons/web_donatik.svg")
                connected: false
                statusConnectedText: "Підключено"
                statusDisconnectedText: "Не підключено"
                actionText: "Configure"
                descriptionMinHeight: 36
                showToggles: true
                liveOn: true
                ttsOn: false
                liveLabel: "Live"
                ttsLabel: "TTS"
            }
            CheremshaServiceCard {
                Layout.fillWidth: true
                Layout.preferredHeight: 196
                title: "Donatello"
                description: "Другий провайдер донатів з тим самим інтерфейсом картки."
                iconSource: Qt.resolvedUrl(
                    "../../../src/stream_cheremsha/assets/icons/web_donatello.svg")
                connected: true
                statusConnectedText: "Підключено"
                statusDisconnectedText: "Не підключено"
                actionText: "Налаштувати"
                descriptionMinHeight: 36
                showToggles: true
                liveOn: true
                ttsOn: true
                liveLabel: "Live"
                ttsLabel: "TTS"
            }
        }

        Item { Layout.fillHeight: true }
    }

    CheremshaModal {
        id: modal
        anchors.fill: parent
        title: "Add a sound"
        subtitle: "Choose a file, name it, assign a hotkey"
        preferredWidth: 460
        opened: true
        body: Component {
            ColumnLayout {
                spacing: 10
                Text { text: "File"; color: ConnTheme.muted; font.pixelSize: 11 }
                Rectangle { Layout.fillWidth: true; height: 38; radius: 8
                            color: ConnTheme.fieldBg; border.color: ConnTheme.cardTop
                            border.width: 1 }
                Text { text: "A short note about the sound."; color: ConnTheme.muted
                       font.pixelSize: 11; Layout.fillWidth: true; wrapMode: Text.WordWrap }
            }
        }
        footer: Component {
            RowLayout {
                spacing: 8
                Item { Layout.fillWidth: true }
                ConnPillButton { text: "Cancel" }
                ConnPillButton { text: "Save"; primary: true }
            }
        }
    }

    Component.onCompleted: {
        pb.forceActiveFocus();
        ch.forceActiveFocus();
    }
}
"""


def pump(app, ms: int) -> None:
    for _ in range(35):
        try:
            app.processEvents(QtEventLoop.ProcessEventsFlag.AllEvents, ms)
        except RuntimeError:
            pass


def main() -> None:
    app = QApplication(sys.argv)
    QQuickStyle.setStyle("Basic")
    w = QQuickWidget()
    w.engine().addImportPath(QML)
    w.setResizeMode(QQuickWidget.ResizeMode.SizeRootObjectToView)
    tmp = os.path.join(OUT, "premium_qml_source.qml")
    source = (SOURCE.replace("opened: true", "opened: false")
              if os.environ.get("NO_MODAL") else SOURCE)
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(source)
    w.setSource(QUrl.fromLocalFile(tmp))
    if w.status() == QQuickWidget.Status.Error:
        for e in w.errors():
            print("QML:", e)
        raise SystemExit(1)
    w.resize(900, 1120)
    w.show()
    pump(app, 20)
    img = w.grab()
    out = os.path.join(OUT, "premium_qml.png")
    img.save(out)
    print("wrote", out, img.width(), "x", img.height())


main()
