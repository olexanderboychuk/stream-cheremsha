import QtQuick
import QtQuick.Controls

// Cheremsha slider: dark groove, deep-amber fill, squircle handle.
// States: default / hover (handle brightens) / pressed (handle enlarges) /
// focus (hairline ring) / disabled. Emits the standard valueChanged signal for
// EVERY change (drag, track click, wheel, keyboard) — parents must bind
// `value:` and react in onValueChanged, never onMoved (drag-only).
Slider {
    id: root
    property color fillColor: "#85858b"
    from: 0.0
    to: 1.0
    hoverEnabled: true
    focusPolicy: Qt.TabFocus
    implicitHeight: 22

    background: Rectangle {
        x: root.leftPadding
        y: root.topPadding + root.availableHeight / 2 - height / 2
        width: root.availableWidth
        height: 6
        radius: 3
        color: "#19191b"
        border.width: 1
        border.color: root.visualFocus ? "#85858b" : "#232325"
        Behavior on border.color { ColorAnimation { duration: 120 } }
        Rectangle {
            width: root.visualPosition * parent.width
            height: parent.height
            radius: 3
            color: root.enabled ? root.fillColor : "#2a2a2c"
        }
    }

    handle: Rectangle {
        x: root.leftPadding + root.visualPosition * (root.availableWidth - width)
        y: root.topPadding + root.availableHeight / 2 - height / 2
        width: root.pressed ? 17 : (root.hovered || root.visualFocus ? 15 : 13)
        height: width
        radius: width / 2
        color: !root.enabled ? "#2a2a2c" : (root.hovered || root.pressed || root.visualFocus ? "#ffffff" : "#ededed")
        border.width: 1
        border.color: root.visualFocus ? "#85858b" : "#4a4a4d"
        Behavior on width { NumberAnimation { duration: 110; easing.type: Easing.OutCubic } }
        Behavior on color { ColorAnimation { duration: 120 } }
    }
}
