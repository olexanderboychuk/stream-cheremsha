import QtQuick
import QtQuick.Controls

import components

// Link-styled control: quiet muted text, ink on hover, a trailing arrow as the
// affordance. Underlines are not part of this control language.
Button {
    id: linkCtl
    property string trailingIcon: "arrow-right.svg"
    flat: true
    hoverEnabled: true
    focusPolicy: Qt.TabFocus
    padding: 0
    contentItem: Row {
        spacing: ConnTheme.iconGap
        Text {
            text: linkCtl.text
            color: !linkCtl.enabled ? ConnTheme.cardTop
                : (linkCtl.hovered || linkCtl.visualFocus) ? ConnTheme.ink : ConnTheme.muted
            font.pixelSize: 12
            verticalAlignment: Text.AlignVCenter
            Behavior on color { ColorAnimation { duration: 100; easing.type: Easing.OutCubic } }
        }
        Image {
            source: linkCtl.trailingIcon ? Qt.resolvedUrl("../../assets/icons/" + linkCtl.trailingIcon) : ""
            width: ConnTheme.iconPx
            height: ConnTheme.iconPx
            fillMode: Image.PreserveAspectFit
            anchors.verticalCenter: parent.verticalCenter
            opacity: !linkCtl.enabled ? 0.35 : (linkCtl.hovered || linkCtl.visualFocus) ? 1.0 : 0.7
            Behavior on opacity { NumberAnimation { duration: 100; easing.type: Easing.OutCubic } }
        }
    }
    background: Item {}
}
