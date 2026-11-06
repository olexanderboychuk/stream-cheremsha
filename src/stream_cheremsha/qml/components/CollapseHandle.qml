import QtQuick
import QtQuick.Controls

import components

Item {
    id: h
    property bool collapsed: false
    property color accent: ConnTheme.twBar
    signal toggled()

    implicitWidth: 26
    implicitHeight: 26

    readonly property color _bgRest: "#19191b"
    readonly property color _bgHover: "#232325"
    readonly property color _bgPress: "#2a2a2c"

    Rectangle {
        id: pill
        anchors.fill: parent
        radius: 6
        border.width: 1
        border.color: tap.containsMouse ? "#3a3a3d" : "#2a2a2c"
        color: tap.pressed ? h._bgPress : (tap.containsMouse ? h._bgHover : h._bgRest)
        Behavior on color { ColorAnimation { duration: 140 } }
        Behavior on border.color { ColorAnimation { duration: 140 } }
    }

    Item {
        id: chev
        width: 14
        height: 10
        anchors.centerIn: parent
        rotation: h.collapsed ? 0 : 180
        transformOrigin: Item.Center
        Behavior on rotation { NumberAnimation { duration: 180; easing.type: Easing.OutCubic } }
        Behavior on scale { NumberAnimation { duration: 120; easing.type: Easing.OutCubic } }

        Rectangle {
            width: 9
            height: 2
            radius: 1
            color: ConnTheme.ink
            anchors.verticalCenter: parent.verticalCenter
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.horizontalCenterOffset: -3
            rotation: 45
            antialiasing: true
        }
        Rectangle {
            width: 9
            height: 2
            radius: 1
            color: ConnTheme.ink
            anchors.verticalCenter: parent.verticalCenter
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.horizontalCenterOffset: 3
            rotation: -45
            antialiasing: true
        }
    }

    MouseArea {
        id: tap
        anchors.fill: parent
        hoverEnabled: true
        cursorShape: Qt.PointingHandCursor
        onClicked: h.toggled()
    }
}
