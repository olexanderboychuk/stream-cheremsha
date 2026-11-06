import QtQuick
import QtQuick.Controls

// Compact Cheremsha toggle: label + sliding switch.
// States: checked/unchecked x hover/pressed/disabled.
Item {
    id: root
    property string label: ""
    property bool checked: false
    signal toggled(bool isOn)
    implicitWidth: row.implicitWidth
    implicitHeight: 26

    Row {
        id: row
        spacing: 8
        anchors.verticalCenter: parent.verticalCenter
        Text {
            text: root.label
            color: root.enabled ? "#85858b" : "#3a3a3d"
            font.pixelSize: 12
            anchors.verticalCenter: parent.verticalCenter
        }
        Rectangle {
            id: track
            width: 36
            height: 20
            radius: 6
            anchors.verticalCenter: parent.verticalCenter
            color: !root.enabled ? "#232325"
                : root.checked ? (togMa.containsMouse ? "#b8681f" : "#d9822b") : (togMa.containsMouse ? "#3a3a3d" : "#232325")
            border.width: 1
            border.color: root.checked ? "#e0a45f" : "#3a3a3d"
            Behavior on color { ColorAnimation { duration: 130 } }
            Rectangle {
                y: 2
                x: root.checked ? 18 : 2
                width: 16
                height: 16
                radius: 3
                color: root.enabled ? "white" : "#85858b"
                scale: togMa.pressed ? 0.88 : 1.0
                Behavior on x { NumberAnimation { duration: 130; easing.type: Easing.OutCubic } }
                Behavior on scale { NumberAnimation { duration: 100 } }
            }
            MouseArea {
                id: togMa
                anchors.fill: parent
                anchors.margins: -4
                hoverEnabled: true
                cursorShape: Qt.PointingHandCursor
                enabled: root.enabled
                onClicked: { root.checked = !root.checked; root.toggled(root.checked); }            }
        }
        Text {
            text: root.checked ? "ON" : "OFF"
            color: root.checked ? "#e0a45f" : "#85858b"
            font.pixelSize: 10
            font.weight: Font.Medium
            anchors.verticalCenter: parent.verticalCenter
        }
    }
}
