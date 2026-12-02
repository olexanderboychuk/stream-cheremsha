import QtQuick

import components

// Keycap for hotkeys: DEFAULT / HOVER / PRESSED / FOCUS / DISABLED + hotkey flash.
// Flash via flash() — called when a global hotkey fires.
Rectangle {
    id: root
    property string keyText: "F2"
    property bool empty: keyText === ""
    property bool flashActive: false
    signal clicked()

    implicitWidth: Math.max(40, label.implicitWidth + 18)
    implicitHeight: 28
    radius: ConnTheme.keycapRadius
    color: !root.enabled ? ConnTheme.cardBase
        : flashActive ? ConnTheme.cardTop
        : keyMa.containsMouse ? ConnTheme.cardEdge : (empty ? ConnTheme.raised : ConnTheme.cardBase)
    border.width: 1
    border.color: !root.enabled ? ConnTheme.cardEdge
        : flashActive ? ConnTheme.accent
        : keyMa.containsMouse ? ConnTheme.cardTop : ConnTheme.cardEdge
    Behavior on color { ColorAnimation { duration: 130; easing.type: Easing.OutCubic } }
    Behavior on border.color { ColorAnimation { duration: 130; easing.type: Easing.OutCubic } }

    // subtle top highlight for keycap depth
    Rectangle {
        anchors.top: parent.top
        anchors.left: parent.left
        anchors.right: parent.right
        anchors.margins: 1
        height: 1
        radius: 4
        color: "#8f8c8a55"
    }

    Text {
        id: label
        anchors.centerIn: parent
        text: root.empty ? "Set hotkey" : root.keyText
        color: !root.enabled ? ConnTheme.cardTop : (root.empty ? ConnTheme.muted : ConnTheme.ink)
        font.pixelSize: root.empty ? 10 : 12
        font.weight: Font.Medium
        font.family: root.empty ? ConnTheme.uiFont : ConnTheme.monoFont
        Behavior on color { ColorAnimation { duration: 130; easing.type: Easing.OutCubic } }
    }

    scale: keyMa.pressed ? ConnTheme.pressScale : 1.0
    Behavior on scale { NumberAnimation { duration: 120; easing.type: Easing.OutCubic } }

    function flash() {
        flashActive = true;
        flashTimer.restart();
    }
    Timer {
        id: flashTimer
        interval: 450
        repeat: false
        onTriggered: root.flashActive = false
    }

    MouseArea {
        id: keyMa
        anchors.fill: parent
        hoverEnabled: true
        cursorShape: Qt.PointingHandCursor
        enabled: root.enabled
        onClicked: root.clicked()
    }
}
