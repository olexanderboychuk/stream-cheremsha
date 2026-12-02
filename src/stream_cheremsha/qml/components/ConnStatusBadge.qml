import QtQuick
import QtQuick.Layouts

import components

// ConnStatusBadge — the status pill. The hue sits on its own dark tint (the pair rule),
// ring off, height 22, radius 6, text 11 / weight 500, dot 8. Neutral states carry no
// hue: state is colour, so a pill that means nothing stays neutral. `fillColor` /
// `textColor` / `pillHeight` / `pillRadius` / `statusPx` / `ringWidth` are the test seam.
Item {
    id: badge
    property string kind: "disabled" // connected | attention | error | disabled | live

    property string label: ""

    readonly property color fillColor: {
        if (kind === "live") return ConnTheme.pillLiveBg
        if (kind === "connected") return ConnTheme.pillPositiveBg
        if (kind === "error") return ConnTheme.pillNegativeBg
        if (kind === "attention") return ConnTheme.raised
        return ConnTheme.cardBase
    }
    readonly property color textColor: {
        if (kind === "live") return ConnTheme.accentInk
        if (kind === "connected") return ConnTheme.positive
        if (kind === "error") return ConnTheme.negativeOnTint
        if (kind === "attention") return ConnTheme.ink2
        return ConnTheme.muted
    }
    readonly property int pillHeight: 22
    readonly property int pillRadius: ConnTheme.buttonRadius
    readonly property int statusPx: 8
    readonly property int fontSize: 11
    readonly property int ringWidth: 0

    implicitWidth: row.implicitWidth + 14
    implicitHeight: pillHeight

    Rectangle {
        anchors.fill: parent
        radius: badge.pillRadius
        color: badge.fillColor
        border.width: badge.ringWidth
        // The state arrives in the band: the pill does not snap when a platform connects.
        Behavior on color { ColorAnimation { duration: 140; easing.type: Easing.OutCubic } }
    }

    RowLayout {
        id: row
        anchors.centerIn: parent
        spacing: 6

        Rectangle {
            Layout.preferredWidth: badge.statusPx
            Layout.preferredHeight: badge.statusPx
            radius: badge.statusPx / 2
            // The dot is the same mark as the text: one hue per pill.
            color: badge.textColor
            Behavior on color { ColorAnimation { duration: 140; easing.type: Easing.OutCubic } }
            Layout.alignment: Qt.AlignVCenter
        }

        Text {
            text: badge.label
            color: badge.textColor
            Behavior on color { ColorAnimation { duration: 140; easing.type: Easing.OutCubic } }
            font.pixelSize: badge.fontSize
            font.weight: Font.Medium
            Layout.alignment: Qt.AlignVCenter
        }
    }
}
