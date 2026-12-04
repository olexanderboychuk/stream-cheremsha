import QtQuick
import QtQuick.Controls

import components
// Cheremsha circular play/stop button — SVG only, no unicode glyphs.
// States: default / hover (accent hairline) / pressed (compress) / playing / loading / disabled.
// `accented` highlights the button while its parent row is hovered, so the
// whole row reads as one interactive surface.
Button {
    id: root
    property bool playing: false
    property bool accented: false
    // Audio is being resolved/downloaded/cached — shows a spinner; clicking cancels.
    property bool loading: false
    property int diameter: 38
    implicitWidth: diameter
    implicitHeight: diameter
    hoverEnabled: true
    focusPolicy: Qt.TabFocus

    contentItem: Item {
        Image {
            anchors.centerIn: parent
            // Amber fill (playing) takes the ink glyph; the dark fill keeps the muted glyph.
            source: Qt.resolvedUrl("../../assets/icons/"
                + (root.playing ? "stop_ink.svg" : "play_cyan.svg"))
            width: root.playing ? 13 : 14
            height: root.playing ? 13 : 14
            anchors.horizontalCenterOffset: (!root.playing && !root.loading) ? 1 : 0
            visible: !root.loading
            opacity: root.enabled ? 1.0 : 0.4
        }
        Image {
            id: loadSpinner
            anchors.centerIn: parent
            width: 16; height: 16
            source: Qt.resolvedUrl("../../assets/icons/spinner.svg")
            visible: root.loading
            RotationAnimation {
                target: loadSpinner
                from: 0; to: 360
                duration: 900
                easing.type: Easing.Linear
                running: root.loading
            }
        }
    }
    background: Rectangle {
        radius: diameter / 2
        // Loading keeps the dark fill so the spinner stays readable. Ring off on the
        // amber fill: colour is the whole feedback.
        color: !root.enabled ? ConnTheme.raised
            : root.playing ? ConnTheme.accent
            : root.pressed ? ConnTheme.accentBtnPress
            : (root.loading || root.hovered || root.accented) ? ConnTheme.btnHover : ConnTheme.btnRest
        border.width: root.playing ? (root.visualFocus ? 2 : 0) : 1
        border.color: root.visualFocus
            ? (root.playing ? ConnTheme.accentFg : ConnTheme.focusRing)
            : !root.enabled ? ConnTheme.cardEdge
            : (root.loading || root.hovered || root.accented) ? ConnTheme.btnEdgeHover : ConnTheme.btnEdge
        Behavior on color { ColorAnimation { duration: 120; easing.type: Easing.OutCubic } }
        Behavior on border.color { ColorAnimation { duration: 120; easing.type: Easing.OutCubic } }
    }
    scale: root.pressed ? ConnTheme.pressScale : 1.0
    Behavior on scale { NumberAnimation { duration: 110; easing.type: Easing.OutCubic } }
}
