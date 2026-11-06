import QtQuick
import QtQuick.Controls

Switch {
    id: prefSw
    padding: 0
    implicitWidth: 44
    implicitHeight: 24
    focusPolicy: Qt.NoFocus
    hoverEnabled: true

    indicator: Rectangle {
        width: prefSw.implicitWidth
        height: prefSw.implicitHeight
        radius: 6
        color: prefSw.checked ? "#3a3a3d" : "#232325"
        border.width: 1
        border.color: prefSw.checked ? "#d9822b" : "#2a2a2c"
        opacity: prefSw.enabled ? 1.0 : 0.55
        Behavior on color { ColorAnimation { duration: 140; easing.type: Easing.OutCubic } }
        Behavior on border.color { ColorAnimation { duration: 140; easing.type: Easing.OutCubic } }

        Rectangle {
            width: 18
            height: 18
            radius: 3
            y: 3
            x: prefSw.checked ? (parent.width - width - 3) : 3
            color: prefSw.checked ? "#ededed" : "#85858b"
            border.width: 1
            border.color: prefSw.checked ? "#e0a45f" : "#4a4a4d"
            Behavior on x { NumberAnimation { duration: 140; easing.type: Easing.OutCubic } }
            Behavior on color { ColorAnimation { duration: 140; easing.type: Easing.OutCubic } }
            Behavior on border.color { ColorAnimation { duration: 140; easing.type: Easing.OutCubic } }
        }
    }

    contentItem: Item {}
}
