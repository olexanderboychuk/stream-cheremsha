import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

import components

// Content-area empty state: connected to the grid, with drag drop-zone feedback.
Rectangle {
    id: root
    signal addRequested()
    property bool dragHover: false
    implicitWidth: 500
    implicitHeight: 260
    radius: ConnTheme.cardRadius
    color: ConnTheme.raised
    border.width: 1
    border.color: dragHover ? ConnTheme.focusRing : ConnTheme.btnEdge
    Behavior on color { ColorAnimation { duration: 150 } }
    Behavior on border.color { ColorAnimation { duration: 150 } }

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 28
        spacing: 10
        Item {
            Layout.alignment: Qt.AlignHCenter
            Layout.preferredWidth: 56
            Layout.preferredHeight: 56
            Rectangle {
                anchors.fill: parent
                radius: 14
                color: ConnTheme.checkEdge
                opacity: 0.14
            }
            Image {
                id: emptyIcon
                anchors.centerIn: parent
                source: Qt.resolvedUrl("../../assets/icons/web_music.svg")
                width: 28; height: 28
            }
        }
        Text {
            Layout.alignment: Qt.AlignHCenter
            text: spApi.strings.empty_title || "Soundpad порожній"
            color: ConnTheme.ink
            font.pixelSize: 19
            font.weight: Font.Medium
        }
        Text {
            Layout.alignment: Qt.AlignHCenter
            text: root.dragHover ? (spApi.strings.empty_drag || "Перетягніть файл сюди")
                                : (spApi.strings.empty_hint || "Додайте перший звук або перетягніть аудіофайл сюди")
            color: root.dragHover ? ConnTheme.ink : ConnTheme.muted
            font.pixelSize: 13
            font.weight: root.dragHover ? Font.DemiBold : Font.Normal
            horizontalAlignment: Text.AlignHCenter
            Behavior on color { ColorAnimation { duration: 150 } }
        }
        Button {
            Layout.alignment: Qt.AlignHCenter
            text: spApi.strings.add_button || "+ Додати звук"
            hoverEnabled: true
            focusPolicy: Qt.TabFocus
            font.pixelSize: 13
            font.weight: Font.Medium
            implicitWidth: 170
            implicitHeight: 38
            contentItem: Text {
                text: parent.text
                color: "#1a1208"
                font: parent.font
                horizontalAlignment: Text.AlignHCenter
                verticalAlignment: Text.AlignVCenter
            }
            background: Rectangle {
                radius: ConnTheme.buttonRadius
                color: parent.pressed ? ConnTheme.accentBtnPress
                    : (parent.hovered ? ConnTheme.accentBtnHover : ConnTheme.accent)
                border.width: 1
                border.color: ConnTheme.accentHair
                Behavior on color { ColorAnimation { duration: 120; easing.type: Easing.OutCubic } }
            }
            onClicked: root.addRequested()
        }
    }
}
