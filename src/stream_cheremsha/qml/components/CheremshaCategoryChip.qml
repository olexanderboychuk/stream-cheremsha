import QtQuick
import QtQuick.Controls

import components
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
        color: !root.enabled ? ConnTheme.cardTop : (root.active ? ConnTheme.ink : (root.hovered ? ConnTheme.ink : ConnTheme.muted))
        font: root.font
        horizontalAlignment: Text.AlignHCenter
        verticalAlignment: Text.AlignVCenter
        elide: Text.ElideRight
    }
    background: Rectangle {
        radius: ConnTheme.buttonRadius
        // Active category reads as a surface step, not an accent fill.
        color: !root.enabled ? ConnTheme.base
            : root.active ? ConnTheme.cardEdge
            : root.pressed ? ConnTheme.cardEdge
            : (root.hovered ? ConnTheme.cardBase
                : Qt.rgba(ConnTheme.base.r, ConnTheme.base.g, ConnTheme.base.b, 0.14))
        border.width: 1
        border.color: !root.enabled ? ConnTheme.cardEdge
            : root.active ? ConnTheme.cardTop
            : root.visualFocus ? ConnTheme.focusRing
            : root.hovered ? ConnTheme.cardTop : ConnTheme.raised
        Behavior on color { ColorAnimation { duration: 130 } }
        Behavior on border.color { ColorAnimation { duration: 130 } }
    }
    scale: root.pressed ? ConnTheme.pressScale : 1.0
    Behavior on scale { NumberAnimation { duration: 100; easing.type: Easing.OutCubic } }
}
