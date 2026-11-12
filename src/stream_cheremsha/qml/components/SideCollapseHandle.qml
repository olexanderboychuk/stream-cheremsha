import QtQuick
import QtQuick.Controls

import components

Item {
    id: sh
    property bool collapsed: false
    property color accent: ConnTheme.cardEdge
    signal toggled()

    implicitWidth: ConnTheme.compactH
    implicitHeight: 88

    Rectangle {
        anchors.fill: parent
        radius: ConnTheme.buttonRadius
        border.width: 1
        border.color: tap.containsMouse ? ConnTheme.btnEdgeHover : ConnTheme.btnEdge
        color: tap.pressed ? ConnTheme.btnPress
            : (tap.containsMouse ? ConnTheme.btnHover : ConnTheme.btnRest)
        Behavior on color { ColorAnimation { duration: 140 } }
        Behavior on border.color { ColorAnimation { duration: 140 } }
    }

    Image {
        anchors.centerIn: parent
        source: Qt.resolvedUrl("../../assets/icons/chevron-right.svg")
        mirror: !sh.collapsed
        width: ConnTheme.iconPx
        height: ConnTheme.iconPx
        fillMode: Image.PreserveAspectFit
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
