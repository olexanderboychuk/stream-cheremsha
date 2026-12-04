import QtQuick
import QtQuick.Layouts

import components

// CheremshaServiceCard — ONE data-driven service card for the Donations
// page (and any future provider). Owns the shared Cheremsha card language
// from CheremshaSourceCard: dark surface, hairline border, 44px icon tile,
// compact status badge, optional Live/TTS toggles, single action button,
// hover treatment, subtle accent flow.
//
// Consumers supply data + behavior only; the component never hardcodes
// service types. Extra provider-specific UI stays in the consumer.
Item {
    id: card

    // ---- content (data-driven, no per-service conditionals) ----
    property string title: ""
    property string description: ""
    property string iconSource: ""
    property color accentColor: ConnTheme.cardTop
    property bool connected: false
    property string statusConnectedText: ""
    property string statusDisconnectedText: ""
    property string actionText: ""
    // Single primary action per card (e.g. "Налаштувати"). The shared amber
    // primary pill (`ConnPillButton`), left-aligned, hugging its label.
    property bool actionPrimary: true
    // Subtle living accent shimmer (same treatment as widget cards).
    // Optional Live/TTS quick toggles (mirror of the detail-page toggles).
    property bool showToggles: false
    property bool liveOn: false
    property bool ttsOn: false
    property string liveLabel: "Live"
    property string ttsLabel: "TTS"
    // Floor for the description block: keeps toggle/action rows aligned
    // across cards whose texts wrap differently.
    property real descriptionMinHeight: 0

    signal actionClicked()
    signal cardClicked()
    signal liveToggled(bool on)
    signal ttsToggled(bool on)

    // Content-driven height: anchored children do not propagate implicit
    // size, so derive it from the internal column.
    implicitHeight: cardBody.implicitHeight + 28

    Rectangle {
        id: cardBg
        anchors.fill: parent
        // A card on the panel is already a tone step: no hairline, hover is the step up.
        radius: ConnTheme.cardRadius
        color: clickMa.pressed ? ConnTheme.raised : (hoverMa.containsMouse ? ConnTheme.raised : ConnTheme.cardBase)
        border.width: 0
        Behavior on color { ColorAnimation { duration: 120; easing.type: Easing.OutCubic } }

        // Below the action button so it keeps click priority.
        MouseArea {
            id: clickMa
            anchors.fill: parent
            hoverEnabled: true
            cursorShape: Qt.PointingHandCursor
            onClicked: card.cardClicked()
        }
        // Pure hover observer, never consumes clicks.
        MouseArea {
            id: hoverMa
            anchors.fill: parent
            hoverEnabled: true
            acceptedButtons: Qt.NoButton
        }

        ColumnLayout {
            id: cardBody
            anchors.fill: parent
            anchors.margins: 14
            spacing: 0

            RowLayout {
                Layout.fillWidth: true
                spacing: 12

                Item {
                    Layout.preferredWidth: 44
                    Layout.preferredHeight: 44
                    Layout.alignment: Qt.AlignVCenter

                    Rectangle {
                        anchors.fill: parent
                        // The icon tile is one tone step below the card, so it needs no ring.
                        radius: ConnTheme.buttonRadius
                        color: ConnTheme.base
                        border.width: 0
                    }
                    Image {
                        anchors.centerIn: parent
                        source: card.iconSource
                        width: 22
                        height: 22
                    }
                }

                ColumnLayout {
                    Layout.fillWidth: true
                    Layout.alignment: Qt.AlignVCenter
                    spacing: 5

                    Text {
                        text: card.title
                        color: ConnTheme.ink
                        font.pixelSize: 17
                        font.weight: Font.Medium
                        Layout.fillWidth: true
                        maximumLineCount: 1
                        elide: Text.ElideRight
                    }

                    ConnStatusBadge {
                        Layout.alignment: Qt.AlignLeft
                        kind: card.connected ? "connected" : "disabled"
                        label: card.connected ? card.statusConnectedText : card.statusDisconnectedText
                    }
                }
            }

            Text {
                text: card.description
                color: ConnTheme.muted
                font.pixelSize: 13
                Layout.fillWidth: true
                Layout.topMargin: 10
                Layout.minimumHeight: card.descriptionMinHeight
                wrapMode: Text.Wrap
                maximumLineCount: 2
                elide: Text.ElideRight
            }

            RowLayout {
                visible: card.showToggles
                Layout.fillWidth: true
                Layout.topMargin: 14
                spacing: 8

                Text {
                    text: card.liveLabel
                    color: ConnTheme.ink2
                    font.pixelSize: 11
                    font.weight: Font.Medium
                    Layout.alignment: Qt.AlignVCenter
                }
                ConnPrefSwitch {
                    Layout.alignment: Qt.AlignVCenter
                    checked: card.liveOn
                    onToggled: card.liveToggled(checked)
                }
                Text {
                    text: card.ttsLabel
                    color: ConnTheme.ink2
                    font.pixelSize: 11
                    font.weight: Font.Medium
                    Layout.leftMargin: 12
                    Layout.alignment: Qt.AlignVCenter
                }
                ConnPrefSwitch {
                    Layout.alignment: Qt.AlignVCenter
                    checked: card.ttsOn
                    onToggled: card.ttsToggled(checked)
                }
                Item { Layout.fillWidth: true }
            }

            Item { Layout.fillHeight: true }

            ConnPillButton {
                id: actionPill
                Layout.alignment: Qt.AlignLeft
                Layout.topMargin: 14
                // The action hugs its label: a fixed 132px amber block reads as a slab.
                Layout.preferredWidth: Math.max(120, implicitWidth)
                primary: card.actionPrimary
                text: card.actionText
                onClicked: card.actionClicked()
            }
        }
    }
}
