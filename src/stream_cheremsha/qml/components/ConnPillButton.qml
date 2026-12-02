import QtQuick
import QtQuick.Controls

import components

// ConnPillButton — the shared button language. Secondary (default): raised
// surface, hairline, primary ink, radius 8 (never a pill). primary: the amber
// on-air fill with dark text and an amber hairline. States are surface steps:
// rest #232325, hover #2a2a2c + #3a3a3d, press #19191b — the accent never gets
// brighter on hover. Optional leading line icon and trailing arrow.
Button {
    id: pillCtl
    property int pillFontSize: 13
    property bool primary: false
    property color colRest: ConnTheme.btnRest
    property color colHover: ConnTheme.btnHover
    property color colPress: ConnTheme.btnPress
    property color borRest: ConnTheme.btnEdge
    property color borHover: ConnTheme.btnEdgeHover
    property string iconName: ""
    property bool trailingArrow: false
    hoverEnabled: true
    focusPolicy: Qt.NoFocus
    leftPadding: 12
    rightPadding: 12
    implicitHeight: ConnTheme.controlH
    font.pixelSize: pillFontSize
    font.weight: Font.Medium
    scale: pressed ? 0.98 : 1.0
    Behavior on scale { NumberAnimation { duration: 100; easing.type: Easing.OutCubic } }

    contentItem: Row {
        anchors.centerIn: parent
        spacing: ConnTheme.iconGap
        Image {
            source: pillCtl.iconName ? Qt.resolvedUrl("../../assets/icons/" + pillCtl.iconName) : ""
            visible: pillCtl.iconName !== ""
            width: ConnTheme.iconPx
            height: ConnTheme.iconPx
            fillMode: Image.PreserveAspectFit
            anchors.verticalCenter: parent.verticalCenter
        }
        Text {
            text: pillCtl.text
            color: !pillCtl.enabled ? ConnTheme.muted
                : (pillCtl.primary ? ConnTheme.accentFg : ConnTheme.ink)
            font.pixelSize: pillCtl.pillFontSize
            font.weight: Font.Medium
            anchors.verticalCenter: parent.verticalCenter
        }
        Image {
            source: pillCtl.trailingArrow ? Qt.resolvedUrl("../../assets/icons/arrow-right.svg") : ""
            visible: pillCtl.trailingArrow
            width: ConnTheme.iconPx
            height: ConnTheme.iconPx
            fillMode: Image.PreserveAspectFit
            anchors.verticalCenter: parent.verticalCenter
        }
    }

    background: Rectangle {
        radius: ConnTheme.buttonRadius
        color: !pillCtl.enabled ? ConnTheme.raised
            : pillCtl.primary ? (pillCtl.pressed ? ConnTheme.accentBtnPress
                : (pillCtl.hovered ? ConnTheme.accentBtnHover : ConnTheme.accentBtnRest))
            : pillCtl.pressed ? pillCtl.colPress
            : (pillCtl.hovered ? pillCtl.colHover : pillCtl.colRest)
        border.width: 1
        border.color: !pillCtl.enabled ? ConnTheme.divider
            : (pillCtl.visualFocus ? ConnTheme.focusRing
                : (pillCtl.primary ? ConnTheme.accentDeep
                    : (pillCtl.hovered || pillCtl.pressed ? pillCtl.borHover : pillCtl.borRest)))
        Behavior on color { ColorAnimation { duration: 120; easing.type: Easing.OutCubic } }
        Behavior on border.color { ColorAnimation { duration: 120; easing.type: Easing.OutCubic } }
    }
}
