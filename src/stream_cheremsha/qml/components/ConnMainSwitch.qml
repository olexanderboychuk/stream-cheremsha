import QtQuick
import QtQuick.Controls

Switch {
    id: mainSw
    padding: 0
    implicitWidth: 44
    implicitHeight: 24
    focusPolicy: Qt.NoFocus
    hoverEnabled: true

    indicator: Rectangle {
        width: mainSw.implicitWidth
        height: mainSw.implicitHeight
        radius: 6
        color: mainSw.checked ? "#6b4a22" : "#232325"
        border.width: 1
        border.color: mainSw.checked ? "#e0a45f" : "#2a2a2c"
        opacity: mainSw.enabled ? 1.0 : 0.55
        Behavior on color { ColorAnimation { duration: 140; easing.type: Easing.OutCubic } }
        Behavior on border.color { ColorAnimation { duration: 140; easing.type: Easing.OutCubic } }

        Rectangle {
            width: 18
            height: 18
            radius: 3
            y: 3
            x: mainSw.checked ? (parent.width - width - 3) : 3
            color: mainSw.checked ? "#ededed" : "#85858b"
            border.width: 1
            border.color: mainSw.checked ? "#ededed" : "#4a4a4d"
            Behavior on x { NumberAnimation { duration: 140; easing.type: Easing.OutCubic } }
            Behavior on color { ColorAnimation { duration: 140; easing.type: Easing.OutCubic } }
        }
    }

    contentItem: Item {}
}
