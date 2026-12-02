import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

import components

ColumnLayout {
    id: root
    property string title: ""
    default property alias content: body.data

    spacing: 8

    Rectangle {
        Layout.fillWidth: true
        Layout.preferredHeight: 38
        // Section band: tone step on the panel, no hairline.
        radius: ConnTheme.cardRadius
        color: ConnTheme.cardBase
        border.width: 0

        Text {
            anchors.verticalCenter: parent.verticalCenter
            anchors.left: parent.left
            anchors.leftMargin: 14
            text: root.title
            color: ConnTheme.ink
            font.pixelSize: 14
            font.weight: Font.Medium
        }
    }

    Rectangle {
        Layout.fillWidth: true
        Layout.fillHeight: true
        radius: ConnTheme.panelRadius
        color: ConnTheme.base
        border.width: 1
        border.color: ConnTheme.cardEdge
        clip: true

        Item {
            id: body
            anchors.fill: parent
            anchors.margins: 6
        }
    }
}
