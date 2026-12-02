import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

import components

// Now-playing console bar: NOW PLAYING / waveform-progress / time / volume /
// output select / monitor+stream toggles / stop. All Cheremsha-styled.
Rectangle {
    id: root
    property string trackName: ""
    property string trackCategory: ""
    property bool active: false
    property double position: 0.0
    property double duration: 0.0
    property double volume: 0.78
    property var outputModel: []
    property int outputIndex: -1

    signal volumeRequested(double v)
    signal outputPicked(int idx)
    signal stopRequested()

    function fmt(sec) {
        var s = Math.max(0, Math.floor(Number(sec) || 0));
        return "00:" + (s < 10 ? "0" + s : s);
    }

    radius: ConnTheme.panelRadius
    color: ConnTheme.base
    border.width: 1
    border.color: root.active ? ConnTheme.cardTop : ConnTheme.cardEdge
    Behavior on border.color { ColorAnimation { duration: 160 } }
    implicitHeight: 68

    RowLayout {
        anchors.fill: parent
        anchors.leftMargin: 16
        anchors.rightMargin: 16
        anchors.topMargin: 10
        anchors.bottomMargin: 10
        spacing: 14

        // LEFT: status + title
        RowLayout {
            Layout.preferredWidth: 230
            spacing: 10
            Rectangle {
                width: 7; height: 7; radius: 3.5
                color: root.active ? ConnTheme.muted : ConnTheme.cardEdge
                Layout.alignment: Qt.AlignVCenter
            }
            ColumnLayout {
                Layout.fillWidth: true
                spacing: 2
                Text {
                    text: root.active ? (spApi.strings.np_playing || "Now playing")
                                      : (spApi.strings.np_idle || "SOUNDPAD IDLE")
                    color: root.active ? ConnTheme.muted : ConnTheme.muted
                    font.pixelSize: 10
                    font.weight: Font.Medium
                }
                Text {
                    text: root.trackName
                    visible: root.active
                    color: ConnTheme.ink
                    font.pixelSize: 13
                    font.weight: Font.Medium
                    elide: Text.ElideRight
                    Layout.fillWidth: true
                }
            }
        }

        // CENTER: progress + time
        ColumnLayout {
            Layout.fillWidth: true
            spacing: 4
            Item {
                Layout.fillWidth: true
                Layout.preferredHeight: 16
                // mini waveform-progress track
                Rectangle {
                    anchors.left: parent.left
                    anchors.right: parent.right
                    anchors.verticalCenter: parent.verticalCenter
                    height: 5
                    radius: 2.5
                    color: ConnTheme.cardBase
                    Rectangle {
                        anchors.left: parent.left
                        anchors.verticalCenter: parent.verticalCenter
                        width: parent.width * (root.duration > 0 ? Math.min(1, root.position / root.duration) : 0)
                        height: parent.height
                        radius: 2.5
                        color: root.active ? ConnTheme.accent : ConnTheme.cardTop
                    }
                    Rectangle {
                        visible: root.active
                        x: parent.width * (root.duration > 0 ? Math.min(1, root.position / root.duration) : 0) - 5
                        anchors.verticalCenter: parent.verticalCenter
                        width: 10; height: 10; radius: ConnTheme.keycapRadius
                        color: ConnTheme.ink
                        border.width: 2
                        border.color: root.active ? ConnTheme.accent : ConnTheme.cardTop
                    }
                }
            }
            RowLayout {
                spacing: 8
                Text {
                    visible: root.active
                    text: root.fmt(root.position) + " / " + root.fmt(root.duration)
                    color: ConnTheme.muted
                    font.pixelSize: 11
                }
                Text {
                    visible: root.active && root.trackCategory !== ""
                    text: "· " + root.trackCategory
                    color: ConnTheme.muted
                    font.pixelSize: 11
                }
                Item { Layout.fillWidth: true }
            }
        }

        // volume
        RowLayout {
            spacing: 7
            Image { source: Qt.resolvedUrl("../../assets/icons/web_volume.svg"); width: 15; height: 15 }
            CheremshaSlider {
                id: vol
                Layout.preferredWidth: 120
                from: 0; to: 1
                value: root.volume
                onValueChanged: root.volumeRequested(value)
            }
            Text { text: Math.round(vol.value * 100) + "%"; color: ConnTheme.muted; font.pixelSize: 11; Layout.preferredWidth: 34 }
        }

        // output select (Cheremsha styled)
        ComboBox {
            id: out
            Layout.preferredWidth: 200
            Layout.preferredHeight: 34
            model: root.outputModel
            currentIndex: root.outputIndex
            onActivated: root.outputPicked(currentIndex)
            font.pixelSize: 12
            delegate: ItemDelegate {
                width: ListView.view ? ListView.view.width : implicitWidth
                contentItem: Text {
                    text: modelData
                    color: parent.highlighted ? ConnTheme.ink : ConnTheme.ink2
                    font.pixelSize: 12
                    elide: Text.ElideRight
                    verticalAlignment: Text.AlignVCenter
                }
                background: Rectangle {
                    radius: ConnTheme.buttonRadius
                    color: parent.highlighted ? ConnTheme.btnHover : (parent.hovered ? ConnTheme.btnPress : "transparent")
                }
                highlighted: out.highlightedIndex === index
            }
            contentItem: Text {
                leftPadding: 10; rightPadding: 26
                text: out.displayText
                color: ConnTheme.ink2
                font: out.font
                elide: Text.ElideRight
                verticalAlignment: Text.AlignVCenter
            }
            background: Rectangle {
                radius: ConnTheme.cardRadius
                color: out.hovered ? ConnTheme.raised : ConnTheme.base
                border.width: 1
                border.color: out.hovered ? ConnTheme.cardTop : ConnTheme.raised
                Behavior on border.color { ColorAnimation { duration: 120 } }
            }
            indicator: Image {
                x: out.width - width - 10; y: (out.height - height) / 2
                source: Qt.resolvedUrl("../../assets/icons/chevron-down.svg")
                width: 13; height: 13
            }
            popup: Popup {
                y: out.height + 4
                width: out.width
                background: Rectangle { radius: ConnTheme.cardRadius; color: ConnTheme.base; border.width: 1; border.color: ConnTheme.cardEdge }
                contentItem: ListView {
                    clip: true
                    implicitHeight: Math.min(200, contentHeight)
                    model: out.popup.visible ? out.delegateModel : null
                }
            }
        }

        // stop
        Button {
            Layout.preferredWidth: 40
            Layout.preferredHeight: 34
            visible: root.active
            hoverEnabled: true
            focusPolicy: Qt.NoFocus
            contentItem: Image {
                source: Qt.resolvedUrl("../../assets/icons/stop.svg")
                width: 12; height: 12
                anchors.centerIn: parent
            }
            background: Rectangle {
                radius: ConnTheme.cardRadius
                color: parent.hovered ? ConnTheme.cardEdge : ConnTheme.cardBase
                border.width: 1
                border.color: parent.hovered ? ConnTheme.negative : ConnTheme.cardEdge
                Behavior on color { ColorAnimation { duration: 120 } }
            }
            onClicked: root.stopRequested()
        }
    }
}
