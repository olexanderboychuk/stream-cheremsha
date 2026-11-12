import QtQuick
import QtQuick.Layouts

import components

Rectangle {
    id: root
    property string title: ""
    property string description: ""
    property string icon: ""
    property bool collapsible: true
    property bool expanded: true
    property string validationState: "normal" // normal | warning | invalid
    property bool headerHovered: false
    default property alias content: contentColumn.data

    Layout.fillWidth: true
    implicitHeight: sectionColumn.implicitHeight + 36
    color: ConnTheme.cardBase
    border.width: 1
    border.color: root.headerHovered ? ConnTheme.cardTop : ConnTheme.cardEdge
    Behavior on border.color { ColorAnimation { duration: 160 } }
    radius: ConnTheme.cardRadius

    ColumnLayout {
        id: sectionColumn
        anchors.fill: parent
        anchors.margins: 18
        spacing: 12

        ColumnLayout {
            id: header
            Layout.fillWidth: true
            spacing: 3

            RowLayout {
                Layout.fillWidth: true
                spacing: 8
                Text {
                    Layout.fillWidth: true
                    text: root.title
                    color: ConnTheme.ink
                    font.pixelSize: ConnTheme.cardTitlePx - 1
                    font.weight: Font.Medium
                }
                Text {
                    visible: root.validationState !== "normal"
                    text: root.validationState === "invalid" ? "!" : "·"
                    color: root.validationState === "invalid" ? ConnTheme.negative : ConnTheme.ink2
                    font.weight: Font.Medium
                }

            }
            Text {
                visible: root.description !== ""
                Layout.fillWidth: true
                text: root.description
                color: ConnTheme.muted
                font.pixelSize: 11
                wrapMode: Text.WordWrap
            }
        }
        Item {
            id: body
            Layout.fillWidth: true
            implicitHeight: contentColumn.implicitHeight
            clip: true
            ColumnLayout {
                id: contentColumn
                anchors.left: parent.left
                anchors.right: parent.right
                anchors.top: parent.top
                spacing: 12
            }
        }
    }

    HoverHandler {
        id: headerHover
        onHoveredChanged: root.headerHovered = hovered
    }
}
