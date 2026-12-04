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
    property bool danger: false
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
    // Writable so a consumer that owns a full URL (a card's `...IconSource`) can pass it
    // through; the default stays the bare `iconName` resolved against the icon folder.
    property url iconSource: iconName
        ? Qt.resolvedUrl("../../assets/icons/"
            + (primary ? iconName.replace(".svg", "_ink.svg") : iconName))
        : ""
    hoverEnabled: true
    // MouseArea-only buttons are Tab-reachable; the focus ring is the keyboard affordance.
    focusPolicy: Qt.TabFocus
    leftPadding: 12
    rightPadding: 12
    implicitHeight: ConnTheme.controlH
    font.pixelSize: pillFontSize
    font.weight: Font.Medium
    scale: pressed ? ConnTheme.pressScale : 1.0
    Behavior on scale { NumberAnimation { duration: 100; easing.type: Easing.OutCubic } }

    // The Control positions the contentItem itself; anchoring it to `parent` (the Control)
    // fights that placement and slides the label right, so the group centers inside a filler.
    contentItem: Item {
        // The Control sizes the button from the contentItem's implicit size, so the filler
        // must forward the row's, or a button without an explicit width collapses.
        implicitWidth: pillRow.implicitWidth
        implicitHeight: pillRow.implicitHeight
        Row {
            id: pillRow
            anchors.centerIn: parent
            spacing: ConnTheme.iconGap
            Image {
                source: pillCtl.iconSource
                visible: pillCtl.iconSource.toString() !== ""
                width: ConnTheme.iconPx
                height: ConnTheme.iconPx
                fillMode: Image.PreserveAspectFit
                anchors.verticalCenter: parent.verticalCenter
            }
            Text {
                text: pillCtl.text
                color: !pillCtl.enabled ? ConnTheme.muted
                    : (pillCtl.primary ? ConnTheme.accentFg
                        : (pillCtl.danger ? ConnTheme.negative : ConnTheme.ink))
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
    }

    background: Rectangle {
        radius: ConnTheme.buttonRadius
        color: pillCtl.fillColor
        border.width: pillCtl.primary ? (pillCtl.visualFocus ? 2 : 0) : pillCtl.ringWidth
        border.color: pillCtl.primary
            ? (pillCtl.visualFocus ? ConnTheme.accentFg : "transparent")
            : !pillCtl.enabled ? ConnTheme.divider
            : (pillCtl.visualFocus ? ConnTheme.focusRing
                : (pillCtl.hovered || pillCtl.pressed
                    ? (pillCtl.danger ? ConnTheme.negative : pillCtl.borHover)
                    : pillCtl.borRest))
        Behavior on color { ColorAnimation { duration: 120; easing.type: Easing.OutCubic } }
        Behavior on border.color { ColorAnimation { duration: 120; easing.type: Easing.OutCubic } }
    }

    ToolTip.visible: hovered && toolTipText !== ""
    ToolTip.text: toolTipText
    ToolTip.delay: 450
}
