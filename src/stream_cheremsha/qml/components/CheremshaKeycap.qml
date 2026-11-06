import QtQuick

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
    radius: 5
    color: !root.enabled ? "#19191b"
        : flashActive ? "#3a3a3d"
        : keyMa.containsMouse ? "#2a2a2c" : (empty ? "#232325" : "#19191b")
    border.width: 1
    border.color: !root.enabled ? "#2a2a2c"
        : flashActive ? "#e0a45f"
        : keyMa.containsMouse ? "#4a4a4d" : "#2a2a2c"
    Behavior on color { ColorAnimation { duration: 130 } }
    Behavior on border.color { ColorAnimation { duration: 130 } }

    // subtle top highlight for keycap depth
    Rectangle {
        anchors.top: parent.top
        anchors.left: parent.left
        anchors.right: parent.right
        anchors.margins: 1
        height: 1
        radius: 4
        color: "#85858bff"
    }

    Text {
        id: label
        anchors.centerIn: parent
        text: root.empty ? "—" : root.keyText
        color: !root.enabled ? "#3a3a3d" : (root.empty ? "#4a4a4d" : "#ededed")
        font.pixelSize: 12
        font.weight: Font.Medium
        font.family: "JetBrains Mono, Cascadia Mono, Consolas, monospace"
        Behavior on color { ColorAnimation { duration: 130 } }
    }

    scale: keyMa.pressed ? 0.93 : 1.0
    Behavior on scale { NumberAnimation { duration: 90; easing.type: Easing.OutCubic } }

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
