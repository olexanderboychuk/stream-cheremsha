import QtQuick
import QtQuick.Controls

import components

// Collapse handle: a compact square control with the shared chevron icon.
// States are surface steps (rest / hover / press) with a hairline; the press is
// darker, never brighter.
Item {
    Accessible.role: Accessible.Button
    Accessible.name: h.title
    Accessible.onPressAction: h.toggled()
    id: h
    property bool collapsed: false
    // The platform rail colour this handle belongs to; callers set it per platform.
    property color accent: ConnTheme.twBar
    property string title: ""
    signal toggled()
    focus: true
    activeFocusOnTab: true
    Keys.onReturnPressed: h.toggled()
    Keys.onEnterPressed: h.toggled()
    Keys.onSpacePressed: h.toggled()

    implicitWidth: ConnTheme.compactH
    implicitHeight: ConnTheme.compactH

    Rectangle {
        anchors.fill: parent
        radius: ConnTheme.buttonRadius
        border.width: 1
        border.color: tap.containsMouse ? ConnTheme.btnEdgeHover : ConnTheme.btnEdge
        color: tap.pressed ? ConnTheme.btnPress
            : (tap.containsMouse ? ConnTheme.btnHover : ConnTheme.btnRest)
        Behavior on color { ColorAnimation { duration: 140; easing.type: Easing.OutCubic } }
        Behavior on border.color { ColorAnimation { duration: 140; easing.type: Easing.OutCubic } }
    }

    Image {
        anchors.centerIn: parent
        source: Qt.resolvedUrl("../../assets/icons/chevron-right.svg")
        width: ConnTheme.iconPx
        height: ConnTheme.iconPx
        fillMode: Image.PreserveAspectFit
        // The chevron glyph is vertically symmetric, so the turn is a rotation, not a mirror:
        // the handle shows where the panel goes, and the turn is the feedback of the toggle.
        transform: Rotation {
            origin: Qt.point(ConnTheme.iconPx / 2, ConnTheme.iconPx / 2)
            angle: h.collapsed ? 0 : 180
            Behavior on angle { NumberAnimation { duration: 140; easing.type: Easing.OutCubic } }
        }
        opacity: (tap.containsMouse || tap.visualFocus) ? 1.0 : 0.65
        Behavior on opacity { NumberAnimation { duration: 140; easing.type: Easing.OutCubic } }
    }

    MouseArea {
        id: tap
        anchors.fill: parent
        hoverEnabled: true
        cursorShape: Qt.PointingHandCursor
        focus: true
        Keys.onReturnPressed: h.toggled()
        Keys.onEnterPressed: h.toggled()
        Keys.onSpacePressed: h.toggled()
        onClicked: h.toggled()
    }
    Rectangle {
        anchors.fill: parent
        radius: ConnTheme.cardRadius
        color: "transparent"
        border.width: tap.visualFocus ? 1 : 0
        border.color: ConnTheme.focusRing
    }
}
