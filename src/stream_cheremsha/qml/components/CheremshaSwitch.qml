import QtQuick
import QtQuick.Controls

import components

// CheremshaSwitch — the ONE switch language for the whole app.
// 40x22, radius 6. OFF is a surface step with a hairline; ON is the amber
// on-air fill with a dark knob. No state text, no amber borders, no pills.
Switch {
    id: sw
    padding: 0
    implicitWidth: ConnTheme.switchW
    implicitHeight: ConnTheme.switchH
    focusPolicy: Qt.NoFocus
    hoverEnabled: true

    indicator: Rectangle {
        width: ConnTheme.switchW
        height: ConnTheme.switchH
        radius: ConnTheme.fieldRadius
        color: !sw.enabled ? ConnTheme.raised
            : sw.checked ? ConnTheme.accentBtnRest
            : (sw.hovered ? ConnTheme.btnHover : ConnTheme.btnRest)
        border.width: 1
        border.color: !sw.enabled ? ConnTheme.divider
            : sw.checked ? ConnTheme.accentDeep
            : (sw.hovered ? ConnTheme.btnEdgeHover : ConnTheme.divider)
        opacity: sw.enabled ? 1.0 : 0.55
        Behavior on color { ColorAnimation { duration: 140; easing.type: Easing.OutCubic } }
        Behavior on border.color { ColorAnimation { duration: 140; easing.type: Easing.OutCubic } }

        Rectangle {
            width: ConnTheme.switchKnob
            height: ConnTheme.switchKnob
            radius: ConnTheme.switchKnobRadius
            y: (parent.height - height) / 2
            x: sw.checked ? (parent.width - width - 4) : 4
            color: !sw.enabled ? ConnTheme.muted : (sw.checked ? ConnTheme.accentFg : ConnTheme.ink)
            Behavior on x { NumberAnimation { duration: 140; easing.type: Easing.OutCubic } }
            Behavior on color { ColorAnimation { duration: 140; easing.type: Easing.OutCubic } }
        }
    }

    contentItem: Item {}
}
