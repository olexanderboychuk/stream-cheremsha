import QtQuick
import QtQuick.Controls

import components

// Compact Cheremsha toggle: label + the shared CheremshaSwitch. No state text:
// the switch position is the state.
Item {
    id: root
    property string label: ""
    property bool checked: false
    signal toggled(bool isOn)
    implicitWidth: row.implicitWidth
    implicitHeight: ConnTheme.switchH

    Row {
        id: row
        spacing: ConnTheme.iconGap
        anchors.verticalCenter: parent.verticalCenter
        Text {
            text: root.label
            color: root.enabled ? ConnTheme.ink2 : ConnTheme.cardTop
            font.pixelSize: ConnTheme.secondaryPx
            anchors.verticalCenter: parent.verticalCenter
        }
        CheremshaSwitch {
            id: sw
            checked: root.checked
            enabled: root.enabled
            anchors.verticalCenter: parent.verticalCenter
            onToggled: { root.checked = checked; root.toggled(checked) }
        }
    }
}
