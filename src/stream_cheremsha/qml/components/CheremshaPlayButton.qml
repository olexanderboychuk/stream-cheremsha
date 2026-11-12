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
    focusPolicy: Qt.NoFocus

    contentItem: Item {
        Image {
            anchors.centerIn: parent
            source: Qt.resolvedUrl("../../assets/icons/"
                + (root.playing ? "stop_onair.svg" : "play_cyan.svg"))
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
        // Loading keeps the dark fill so the spinner stays readable.
        color: !root.enabled ? ConnTheme.raised
            : root.playing ? "#d9822b"
            : root.pressed ? "#8f5216"
            : (root.loading || root.hovered || root.accented) ? "#2a2a2c" : "#19191b"
        border.width: 1
        border.color: !root.enabled ? ConnTheme.cardEdge
            : root.playing ? "#8f5216"
            : (root.loading || root.hovered || root.accented) ? "#4a4a4d" : "#2a2a2c"
        Behavior on color { ColorAnimation { duration: 140 } }
        Behavior on border.color { ColorAnimation { duration: 140 } }
    }
    scale: root.pressed ? 0.96 : 1.0
    Behavior on scale { NumberAnimation { duration: 110; easing.type: Easing.OutCubic } }
}
