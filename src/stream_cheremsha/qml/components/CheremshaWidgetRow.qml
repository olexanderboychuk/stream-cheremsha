import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

import components

// CheremshaWidgetRow — LIST-density sibling of CheremshaSourceCard for the
// Widgets gallery. Same card language (dark surface, hairline border, icon tile,
// title/status header, toggle, copy/open/menu actions, hover treatment) in a
// compact 72px row. No preview block and no URL field: list mode is density,
// the grid card remains the full-fidelity surface.
//
// Consumers supply data + behavior; the component never hardcodes widget
// types. Widget-specific UI (dropdown menus, timers, editors) stays in the
// consumer, anchored to the exposed menuButton alias when needed.
Item {
    id: row

    // ---- content (same names/semantics as CheremshaSourceCard) ----
    property string title: ""
    property string description: ""
    property string iconSource: ""
    property color accentColor: ConnTheme.cardTop
    property string statusText: ""
    property color statusColor: ConnTheme.muted
    property color statusDotColor: ConnTheme.cardTop
    property string platformBadgeText: ""
    property color platformBadgeColor: ConnTheme.ink2
    // The badge is the platform: its hue on its own tint, ring off (the pair rule the pills use).
    property color platformBadgeTint: ConnTheme.raised

    // ---- chrome options ----
    property bool showToggle: false
    property bool toggleOn: false
    property string toggleTipText: ""
    property string copyButtonText: "Копіювати URL"
    property string openButtonText: "Відкрити"
    property string copyIconSource: Qt.resolvedUrl("../../assets/icons/web_copy.svg")
    // The same glyph for the amber fill: dark ink so it reads on the lamp.
    property string copyInkIconSource: Qt.resolvedUrl("../../assets/icons/web_copy_ink.svg")
    property string openIconSource: Qt.resolvedUrl("../../assets/icons/web_open.svg")
    // Whole-row click (widget edit affordance).
    property bool clickEnabled: false

    signal copyClicked()
    signal openClicked()
    signal menuClicked()
    signal toggleClicked()
    signal cardClicked()

    // Anchor target for consumer-owned overlays (e.g. widget menu dropdown).
    property alias menuButton: kebabBtn

    // Mix two colors in sRGB. Used to inherit a whisper of the accent
    // into the neutral border.
    function mix(a, b, t) {
        return Qt.rgba(
            a.r + (b.r - a.r) * t,
            a.g + (b.g - a.g) * t,
            a.b + (b.b - a.b) * t,
            a.a + (b.a - a.a) * t)
    }

    implicitHeight: 72

    Rectangle {
        id: rowBg
        anchors.fill: parent
        // The row is a tone step on the panel: no hairline, hover is the step up.
        radius: ConnTheme.cardRadius
        color: clickMa.pressed ? ConnTheme.raised : (hoverMa.containsMouse ? ConnTheme.raised : ConnTheme.cardBase)
        border.width: 0
        Behavior on color { ColorAnimation { duration: 120; easing.type: Easing.OutCubic } }

        // Below the action buttons so they keep click priority.
        MouseArea {
            id: clickMa
            anchors.fill: parent
            enabled: row.clickEnabled
            hoverEnabled: row.clickEnabled
            cursorShape: row.clickEnabled ? Qt.PointingHandCursor : Qt.ArrowCursor
            onClicked: row.cardClicked()
        }
        // Pure hover observer, never consumes clicks.
        MouseArea {
            id: hoverMa
            anchors.fill: parent
            hoverEnabled: true
            acceptedButtons: Qt.NoButton
        }

        RowLayout {
            anchors.fill: parent
            anchors.leftMargin: 12
            anchors.rightMargin: 12
            anchors.topMargin: 10
            anchors.bottomMargin: 10
            spacing: 12

            Item {
                Layout.preferredWidth: 40
                Layout.preferredHeight: 40
                Layout.alignment: Qt.AlignVCenter

                Rectangle {
                    anchors.fill: parent
                    // Icon tile: one tone step below the row, no ring.
                    radius: ConnTheme.buttonRadius
                    color: ConnTheme.base
                    border.width: 0
                }
                Image {
                    anchors.centerIn: parent
                    source: row.iconSource
                    width: 20
                    height: 20
                }
            }

            ColumnLayout {
                Layout.fillWidth: true
                Layout.alignment: Qt.AlignVCenter
                spacing: 3

                Text {
                    text: row.title
                    color: ConnTheme.ink
                    font.pixelSize: 15
                    font.weight: Font.Medium
                    Layout.fillWidth: true
                    maximumLineCount: 1
                    elide: Text.ElideRight
                }

                RowLayout {
                    Layout.fillWidth: true
                    spacing: 6

                    Rectangle {
                        visible: row.statusText !== ""
                        Layout.alignment: Qt.AlignVCenter
                        width: 7
                        height: 7
                        radius: 3.5
                        color: row.statusDotColor
                    }
                    Text {
                        visible: row.statusText !== ""
                        text: row.statusText
                        color: row.statusColor
                        font.pixelSize: 11
                        Layout.alignment: Qt.AlignVCenter
                    }
                    Text {
                        visible: row.description !== ""
                        text: "· " + row.description
                        color: ConnTheme.muted
                        font.pixelSize: 11
                        Layout.fillWidth: true
                        Layout.alignment: Qt.AlignVCenter
                        maximumLineCount: 1
                        elide: Text.ElideRight
                    }
                }
            }

            // Platform badge (same pill as the card preview corner badge).
            Rectangle {
                visible: row.platformBadgeText !== ""
                Layout.alignment: Qt.AlignVCenter
                implicitHeight: 20
                implicitWidth: badgeLabel.implicitWidth + 14
                radius: ConnTheme.cardRadius
                color: row.platformBadgeTint
                border.width: 0
                Text {
                    id: badgeLabel
                    anchors.centerIn: parent
                    text: row.platformBadgeText
                    color: row.platformBadgeColor
                    font.pixelSize: 10
                    font.weight: Font.Medium
                }
            }

            // Enable/disable switch — the shared CheremshaSwitch, no state text.
            CheremshaSwitch {
                visible: row.showToggle
                checked: row.toggleOn
                Layout.alignment: Qt.AlignVCenter
                ToolTip.visible: toggleMa.containsMouse
                ToolTip.text: row.toggleTipText !== "" ? row.toggleTipText : (row.toggleOn ? "Увімкнено" : "Вимкнено")
                MouseArea {
                    id: toggleMa
                    anchors.fill: parent
                    hoverEnabled: true
                    cursorShape: Qt.PointingHandCursor
                    onClicked: row.toggleClicked()
                }
            }

            // Copy URL — icon-only in list density, the primary amber control.
            Button {
                id: copyBtn
                Layout.preferredWidth: ConnTheme.compactH
                Layout.preferredHeight: ConnTheme.compactH
                Layout.alignment: Qt.AlignVCenter
                hoverEnabled: true
                focusPolicy: Qt.NoFocus
                ToolTip.visible: copyBtn.hovered
                ToolTip.text: row.copyButtonText
                contentItem: Image {
                    // Amber fill takes the ink glyph.
                    source: row.copyInkIconSource
                    width: 14
                    height: 14
                    anchors.centerIn: parent
                }
                background: Rectangle {
                    radius: ConnTheme.buttonRadius
                    color: copyBtn.pressed ? ConnTheme.accentBtnPress
                        : (copyBtn.hovered ? ConnTheme.accentBtnHover : ConnTheme.accent)
                    // Ring off on the amber fill.
                    border.width: 0
                    Behavior on color { ColorAnimation { duration: 120; easing.type: Easing.OutCubic } }
                }
                onClicked: row.copyClicked()
            }

            // Open — icon-only in list density, same outline treatment.
            Button {
                id: openBtn
                Layout.preferredWidth: 32
                Layout.preferredHeight: 32
                Layout.alignment: Qt.AlignVCenter
                hoverEnabled: true
                focusPolicy: Qt.NoFocus
                ToolTip.visible: openBtn.hovered
                ToolTip.text: row.openButtonText
                contentItem: Image {
                    source: row.openIconSource
                    width: 15
                    height: 15
                    anchors.centerIn: parent
                }
                background: Rectangle {
                    radius: ConnTheme.buttonRadius
                    color: openBtn.pressed ? ConnTheme.btnPress
                        : (openBtn.hovered ? ConnTheme.btnHover : ConnTheme.btnRest)
                    border.width: 1
                    border.color: openBtn.hovered ? ConnTheme.btnEdgeHover : ConnTheme.btnEdge
                    Behavior on color { ColorAnimation { duration: 120; easing.type: Easing.OutCubic } }
                    Behavior on border.color { ColorAnimation { duration: 120; easing.type: Easing.OutCubic } }
                }
                onClicked: row.openClicked()
            }

            Rectangle {
                id: kebabBtn
                Layout.preferredWidth: 32
                Layout.preferredHeight: 32
                Layout.alignment: Qt.AlignVCenter
                radius: ConnTheme.buttonRadius
                color: kebabMa.pressed ? ConnTheme.btnPress
                    : (kebabMa.containsMouse ? ConnTheme.btnHover : ConnTheme.btnRest)
                border.width: 1
                border.color: kebabMa.containsMouse ? ConnTheme.btnEdgeHover : ConnTheme.btnEdge
                Behavior on color { ColorAnimation { duration: 150; easing.type: Easing.OutCubic } }
                Behavior on border.color { ColorAnimation { duration: 150; easing.type: Easing.OutCubic } }
                Column {
                    anchors.centerIn: parent
                    spacing: 2
                    Repeater {
                        model: 3
                        Rectangle { width: 4; height: 4; radius: 2; color: ConnTheme.ink }
                    }
                }
                MouseArea {
                    id: kebabMa
                    anchors.fill: parent
                    hoverEnabled: true
                    cursorShape: Qt.PointingHandCursor
                    onClicked: row.menuClicked()
                }
            }
        }
    }
}
