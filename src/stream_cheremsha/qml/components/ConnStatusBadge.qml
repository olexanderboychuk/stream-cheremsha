import QtQuick
import QtQuick.Layouts

import components

Item {
    id: badge
    property string kind: "disabled" // connected | attention | error | disabled | live
    property string label: ""

    readonly property color _dot: {
        if (kind === "live") return ConnTheme.negative
        if (kind === "connected") return ConnTheme.positive
        if (kind === "attention") return ConnTheme.muted
        if (kind === "error") return ConnTheme.negative
        return ConnTheme.muted
    }
    readonly property color _fg: {
        if (kind === "live") return ConnTheme.negative
        if (kind === "connected") return ConnTheme.positive
        if (kind === "attention") return ConnTheme.ink2
        if (kind === "error") return ConnTheme.negative
        return ConnTheme.muted
    }
    readonly property color _bg: {
        if (kind === "live") return ConnTheme.raised
        if (kind === "connected") return ConnTheme.cardBase
        if (kind === "attention") return ConnTheme.raised
        if (kind === "error") return ConnTheme.raised
        return ConnTheme.cardBase
    }
    readonly property color _bor: {
        if (kind === "live") return "#4a2527"
        if (kind === "connected") return ConnTheme.cardEdge
        if (kind === "attention") return ConnTheme.cardEdge
        if (kind === "error") return ConnTheme.cardEdge
        return ConnTheme.cardEdge
    }

    implicitWidth: row.implicitWidth + 12
    implicitHeight: 22

    Rectangle {
        anchors.fill: parent
        radius: 6
        color: badge._bg
        border.width: 1
        border.color: badge._bor
    }

    RowLayout {
        id: row
        anchors.centerIn: parent
        spacing: 6

        Rectangle {
            width: 7
            height: 7
            radius: 4
            color: badge._dot
            Layout.alignment: Qt.AlignVCenter

        }

        Text {
            text: badge.label
            color: badge._fg
            font.pixelSize: 11
            font.weight: Font.Medium
            Layout.alignment: Qt.AlignVCenter
        }
    }
}
