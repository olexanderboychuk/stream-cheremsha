import QtQuick

import components
Rectangle {
    id: root
    width: 640
    height: 360
    color: ConnTheme.base
    radius: ConnTheme.panelRadius
    clip: true

    // Startup phase text, set from Python via l10n (splash.* keys).
    property string statusText: "Завантаження…"
    property string tagline: "Live stream control desk"
    // 0.0–1.0 warm-up progress; -1 hides the bar (indeterminate state).
    property real progress: -1

    // Portrait studio scene in the right-hand panel. Its feathered left edge blends into
    // the graphite surface; the 2:3 source matches the frame without cropping the scene.
    Image {
        x: 400
        y: 0
        width: 240
        height: 360
        source: Qt.resolvedUrl("../assets/splash_scene.png")
        fillMode: Image.PreserveAspectCrop
        smooth: true
        mipmap: true
        visible: status === Image.Ready
    }

    // Quiet wordmark, high-left: the mark carries the identity, type carries the rest.
    Row {
        x: 44
        y: 44
        spacing: 14

        Image {
            source: Qt.resolvedUrl("../assets/mark.svg")
            width: 40
            height: 40
            smooth: true
            mipmap: true
        }
        Text {
            text: "Cheremsha"
            color: ConnTheme.ink
            font.pixelSize: 24
            font.weight: Font.Medium
            anchors.verticalCenter: parent.verticalCenter
        }
    }

    Text {
        x: 44
        y: 96
        width: 320
        text: root.tagline
        color: ConnTheme.muted
        font.pixelSize: 14
        wrapMode: Text.WordWrap
    }

    // Short hairline anchors the copy column without crossing the scene.
    Rectangle {
        x: 44
        y: 168
        width: 340
        height: 1
        color: ConnTheme.cardEdge
    }

    Column {
        x: 44
        y: 192
        width: 340
        spacing: 10

        Row {
            spacing: 10

            Rectangle {
                width: 8
                height: 8
                radius: 4
                anchors.verticalCenter: parent.verticalCenter
                color: ConnTheme.accent
            }

            Text {
                text: root.statusText
                color: ConnTheme.ink
                font.pixelSize: 13
                font.weight: Font.Medium
                anchors.verticalCenter: parent.verticalCenter
                elide: Text.ElideRight
                width: 322
            }
        }

        Rectangle {
            id: track
            width: parent.width
            height: 4
            radius: 2
            color: ConnTheme.raised
            visible: root.progress >= 0

            Rectangle {
                id: fill
                height: parent.height
                radius: parent.radius
                // The bar scales, it does not resize: a width animation reflows the splash on
                // every frame of the warm-up. `transformOrigin: Item.Left` keeps the fill anchored.
                width: parent.width
                color: ConnTheme.accent
                transformOrigin: Item.Left
                scale: Math.min(1, Math.max(0, root.progress))

                Behavior on scale { NumberAnimation { duration: 160; easing.type: Easing.OutCubic } }
            }
        }

        Text {
            visible: root.progress >= 0
            text: Math.round(root.progress * 100) + "%"
            color: ConnTheme.muted
            font.pixelSize: 12
            font.family: "JetBrains Mono, Cascadia Mono, Consolas, monospace"
        }
    }
}
