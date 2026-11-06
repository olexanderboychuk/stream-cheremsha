import QtQuick
import QtQuick.Layouts

import components

Item {
    id: badge
    property string kind: "disabled" // connected | attention | error | disabled | live
    property string label: ""

    readonly property color _dot: {
        if (kind === "live") return "#e5484d"
        if (kind === "connected") return "#4cc38a"
        if (kind === "attention") return "#85858b"
        if (kind === "error") return "#e5484d"
        return "#85858b"
    }
    readonly property color _fg: {
        if (kind === "live") return "#e08585"
        if (kind === "connected") return "#4cc38a"
        if (kind === "attention") return "#a1a1a6"
        if (kind === "error") return "#e08585"
        return "#85858b"
    }
    readonly property color _bg: {
        if (kind === "live") return "#232325"
        if (kind === "connected") return "#19191b"
        if (kind === "attention") return "#232325"
        if (kind === "error") return "#232325"
        return "#19191b"
    }
    readonly property color _bor: {
        if (kind === "live") return "#4a2527"
        if (kind === "connected") return "#2a2a2c"
        if (kind === "attention") return "#2a2a2c"
        if (kind === "error") return "#2a2a2c"
        return "#2a2a2c"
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
