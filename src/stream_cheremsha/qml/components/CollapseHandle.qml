import QtQuick
import QtQuick.Controls

import components

// Collapse handle: a compact square control with the shared chevron icon.
// States are surface steps (rest / hover / press) with a hairline; the press is
// darker, never brighter.
Item {
    id: h
    property bool collapsed: false
    property color accent: ConnTheme.twBar
    signal toggled()

    implicitWidth: ConnTheme.compactH
    implicitHeight: ConnTheme.compactH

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
        width: ConnTheme.iconPx
        height: ConnTheme.iconPx
        fillMode: Image.PreserveAspectFit
        mirror: !h.collapsed
        opacity: tap.containsMouse ? 1.0 : 0.65
        Behavior on opacity { NumberAnimation { duration: 140 } }
    }

    MouseArea {
        id: tap
        anchors.fill: parent
        hoverEnabled: true
        cursorShape: Qt.PointingHandCursor
        onClicked: h.toggled()
    }
}
