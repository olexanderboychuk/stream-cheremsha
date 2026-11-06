import QtQuick
import QtQuick.Controls

// Category chip: default / hover / pressed / active / focus / disabled.
Button {
    id: root
    property bool active: false
    hoverEnabled: true
    focusPolicy: Qt.TabFocus
    font.pixelSize: 12
    font.weight: Font.Medium
    implicitHeight: 32
    implicitWidth: Math.max(52, chipText.implicitWidth + 24)

    contentItem: Text {
        id: chipText
        text: root.text
        color: !root.enabled ? "#3a3a3d" : (root.active ? "#ededed" : (root.hovered ? "#ededed" : "#85858b"))
        font: root.font
        horizontalAlignment: Text.AlignHCenter
        verticalAlignment: Text.AlignVCenter
        elide: Text.ElideRight
    }
    background: Rectangle {
        radius: 6
        // Active category reads as a surface step, not an accent fill.
        color: !root.enabled ? "#141415"
            : root.active ? "#2a2a2c"
            : root.pressed ? "#2a2a2c" : (root.hovered ? "#19191b" : "#14141524")
        border.width: 1
        border.color: !root.enabled ? "#2a2a2c"
            : root.active ? "#4a4a4d"
            : root.visualFocus ? "#85858b"
            : root.hovered ? "#3a3a3d" : "#232325"
        Behavior on color { ColorAnimation { duration: 130 } }
        Behavior on border.color { ColorAnimation { duration: 130 } }
    }
    scale: root.pressed ? 0.98 : 1.0
    Behavior on scale { NumberAnimation { duration: 100; easing.type: Easing.OutCubic } }
}
