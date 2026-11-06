import QtQuick
import QtQuick.Controls

import components

Item {
    id: sh
    property bool collapsed: false
    property color accent: ConnTheme.twBar
    signal toggled()

    implicitWidth: 22
    implicitHeight: 88

    Rectangle {
        anchors.fill: parent
        radius: 6
        border.width: 1
        border.color: tap.containsMouse ? "#3a3a3d" : "#2a2a2c"
        color: tap.pressed ? "#232325" : (tap.containsMouse ? "#232325" : "#19191b")
        Behavior on color { ColorAnimation { duration: 140 } }
        Behavior on border.color { ColorAnimation { duration: 140 } }
    }

    Image {
        anchors.centerIn: parent
        source: Qt.resolvedUrl("../../assets/icons/chevron-right.svg")
        mirror: !sh.collapsed
        width: 14
        height: 14
        opacity: tap.containsMouse ? 1.0 : 0.65
        Behavior on opacity { NumberAnimation { duration: 140 } }
    }

    MouseArea {
        id: tap
        anchors.fill: parent
        hoverEnabled: true
        cursorShape: Qt.PointingHandCursor
        onClicked: sh.toggled()
    }
}
