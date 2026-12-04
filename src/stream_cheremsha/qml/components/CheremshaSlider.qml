import QtQuick
import QtQuick.Controls

import components
// Cheremsha slider: dark groove, neutral fill, ink handle. States: default /
// hover (hairline ring) / pressed (same handle) / focus / disabled. The handle
// never grows and never brightens. Emits the standard valueChanged signal for
// EVERY change (drag, track click, wheel, keyboard) — parents must bind
// `value:` and react in onValueChanged, never onMoved (drag-only).
Slider {
    id: root
    property color fillColor: ConnTheme.muted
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
        color: ConnTheme.cardBase
        border.width: 1
        border.color: root.visualFocus ? ConnTheme.focusRing : ConnTheme.raised
        Behavior on border.color { ColorAnimation { duration: 120 } }
        Rectangle {
            width: root.visualPosition * parent.width
            height: parent.height
            radius: 3
            color: root.enabled ? root.fillColor : ConnTheme.cardEdge
        }
    }

    handle: Rectangle {
        x: root.leftPadding + root.visualPosition * (root.availableWidth - width)
        y: root.topPadding + root.availableHeight / 2 - height / 2
        width: 14
        height: 14
        radius: ConnTheme.buttonRadius
        color: !root.enabled ? ConnTheme.cardEdge : (root.pressed ? ConnTheme.ink2 : ConnTheme.ink)
        border.width: 1
        border.color: (root.visualFocus || root.pressed) ? ConnTheme.focusRing : ConnTheme.cardTop
        Behavior on color { ColorAnimation { duration: 120 } }
        Behavior on border.color { ColorAnimation { duration: 120 } }
    }
}
