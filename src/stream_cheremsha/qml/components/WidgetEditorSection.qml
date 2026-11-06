import QtQuick
import QtQuick.Layouts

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
    color: "#19191b"
    border.width: 1
    border.color: root.headerHovered ? "#2a2a2c" : "#2a2a2c"
    Behavior on border.color { ColorAnimation { duration: 160 } }
    radius: 9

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
                    color: "#ededed"
                    font.pixelSize: 14
                    font.weight: Font.Medium
                }
                Text {
                    visible: root.validationState !== "normal"
                    text: root.validationState === "invalid" ? "!" : "·"
                    color: root.validationState === "invalid" ? "#e08585" : "#d9822b"
                    font.weight: Font.Medium
                }

            }
            Text {
                visible: root.description !== ""
                Layout.fillWidth: true
                text: root.description
                color: "#85858b"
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
