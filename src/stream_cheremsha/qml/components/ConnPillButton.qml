import QtQuick
import QtQuick.Controls

import components

// ConnPillButton — the shared button language. Secondary (default): raised surface,
// hairline, primary ink, radius 6 (never a pill). primary: the amber on-air fill with dark
// ink and no ring — colour is the whole feedback, so hover/press change the fill only.
// States are surface steps: `btnRest` at rest, `btnHover` with the `btnEdgeHover` outline,
// `btnPress` under the finger; the accent never gets brighter on hover. A glyph on the amber fill is the `_ink.svg`
// variant, so it reads as dark ink. `ringWidth` / `fillColor` / `iconInk` are the test seam.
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
    property string toolTipText: ""
    readonly property int ringWidth: primary ? 0 : 1
    readonly property color fillColor: !enabled ? ConnTheme.raised
        : primary ? (pressed ? ConnTheme.accentBtnPress
            : (hovered ? ConnTheme.accentBtnHover : ConnTheme.accent))
        : (pressed ? colPress : (hovered ? colHover : colRest))
    readonly property color iconInk: primary ? ConnTheme.iconOnAccent : ConnTheme.iconInk
    readonly property url iconSource: iconName
        ? Qt.resolvedUrl("../../assets/icons/"
            + (primary ? iconName.replace(".svg", "_ink.svg") : iconName))
        : ""
    hoverEnabled: true
    focusPolicy: Qt.NoFocus
    leftPadding: 12
    rightPadding: 12
    implicitHeight: ConnTheme.controlH
    font.pixelSize: pillFontSize
    font.weight: Font.Medium
    scale: pressed ? ConnTheme.pressScale : 1.0
    Behavior on scale { NumberAnimation { duration: 100; easing.type: Easing.OutCubic } }

    contentItem: Row {
        anchors.centerIn: parent
        spacing: ConnTheme.iconGap
        Image {
            source: pillCtl.iconSource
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
            source: pillCtl.trailingArrow
                ? Qt.resolvedUrl("../../assets/icons/"
                    + (pillCtl.primary ? "arrow-right_ink.svg" : "arrow-right.svg"))
                : ""
            visible: pillCtl.trailingArrow
            width: ConnTheme.iconPx
            height: ConnTheme.iconPx
            fillMode: Image.PreserveAspectFit
            anchors.verticalCenter: parent.verticalCenter
        }
    }

    background: Rectangle {
        radius: ConnTheme.buttonRadius
        color: pillCtl.fillColor
        border.width: pillCtl.ringWidth
        border.color: pillCtl.ringWidth === 0 ? "transparent"
            : !pillCtl.enabled ? ConnTheme.divider
            : (pillCtl.visualFocus ? ConnTheme.focusRing
                : (pillCtl.hovered || pillCtl.pressed ? pillCtl.borHover : pillCtl.borRest))
        Behavior on color { ColorAnimation { duration: 120; easing.type: Easing.OutCubic } }
        Behavior on border.color { ColorAnimation { duration: 120; easing.type: Easing.OutCubic } }
    }

    ToolTip.visible: hovered && toolTipText !== ""
    ToolTip.text: toolTipText
    ToolTip.delay: 450
}
