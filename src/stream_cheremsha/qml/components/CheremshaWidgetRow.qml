import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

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
    property color accentColor: "#4a4a4d"
    property string statusText: ""
    property color statusColor: "#85858b"
    property color statusDotColor: "#4a4a4d"
    property string platformBadgeText: ""
    property color platformBadgeColor: "#e0a45f"

    // ---- chrome options ----
    property bool showToggle: false
    property bool toggleOn: false
    property string toggleTipText: ""
    property string copyButtonText: "Копіювати URL"
    property string openButtonText: "Відкрити"
    property string copyIconSource: Qt.resolvedUrl("../../assets/icons/web_copy.svg")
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
        radius: 12
        color: clickMa.pressed ? "#232325" : (hoverMa.containsMouse ? "#232325" : "#19191b")
        border.width: 1
        border.color: hoverMa.containsMouse ? "#3a3a3d" : "#2a2a2c"
        Behavior on color { ColorAnimation { duration: 140; easing.type: Easing.OutCubic } }
        Behavior on border.color { ColorAnimation { duration: 140; easing.type: Easing.OutCubic } }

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
                    radius: 6
                    color: "#19191b"
                    border.width: 1
                    border.color: "#2a2a2c"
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
                    color: "#ededed"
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
                        color: "#85858b"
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
                radius: 10
                color: "#232325"
                border.width: 1
                border.color: "#6b4a22"
                Text {
                    id: badgeLabel
                    anchors.centerIn: parent
                    text: row.platformBadgeText
                    color: row.platformBadgeColor
                    font.pixelSize: 10
                    font.weight: Font.Medium
                }
            }

            // Enable/disable switch (same treatment as the card).
            Rectangle {
                visible: row.showToggle
                Layout.preferredWidth: 38
                Layout.preferredHeight: 22
                Layout.alignment: Qt.AlignVCenter
                radius: 11
                color: row.toggleOn ? (toggleMa.containsMouse ? "#4cc38a" : "#4a4a4d") : (toggleMa.containsMouse ? "#4a4a4d" : "#3a3a3d")
                border.width: 1
                border.color: row.toggleOn ? "#4cc38a" : (toggleMa.containsMouse ? "#85858b" : "#4a4a4d")
                Behavior on color { ColorAnimation { duration: 150; easing.type: Easing.OutCubic } }
                Behavior on border.color { ColorAnimation { duration: 150; easing.type: Easing.OutCubic } }
                ToolTip.visible: toggleMa.containsMouse
                ToolTip.text: row.toggleTipText !== "" ? row.toggleTipText : (row.toggleOn ? "Увімкнено" : "Вимкнено")
                Rectangle {
                    width: 16
                    height: 16
                    radius: 3
                    color: "#ededed"
                    anchors.verticalCenter: parent.verticalCenter
                    x: row.toggleOn ? parent.width - width - 3 : 3
                    Behavior on x { NumberAnimation { duration: 150; easing.type: Easing.OutCubic } }
                }
                MouseArea {
                    id: toggleMa
                    anchors.fill: parent
                    hoverEnabled: true
                    cursorShape: Qt.PointingHandCursor
                    onClicked: row.toggleClicked()
                }
            }

            // Copy URL — icon-only in list density, same amber fill.
            Button {
                id: copyBtn
                Layout.preferredWidth: 32
                Layout.preferredHeight: 32
                Layout.alignment: Qt.AlignVCenter
                hoverEnabled: true
                focusPolicy: Qt.NoFocus
                ToolTip.visible: copyBtn.hovered
                ToolTip.text: row.copyButtonText
                contentItem: Image {
                    source: row.copyIconSource
                    width: 14
                    height: 14
                    anchors.centerIn: parent
                }
                background: Rectangle {
                    radius: 6
                    color: copyBtn.pressed ? "#b8681f" : (copyBtn.hovered ? "#e0a45f" : "#d9822b")
                    border.width: 1
                    border.color: copyBtn.pressed ? "#8f5216" : "#b8681f"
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
                    radius: 8
                    color: openBtn.hovered ? "#232325" : "#141415"
                    border.width: 1
                    border.color: openBtn.hovered ? "#3a3a3d" : "#232325"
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
                radius: 8
                color: kebabMa.pressed ? "#3a3a3d" : (kebabMa.containsMouse ? "#3a3a3d" : "#2a2a2c")
                border.width: 1
                border.color: kebabMa.containsMouse ? "#4a4a4d" : "#3a3a3d"
                Behavior on color { ColorAnimation { duration: 150; easing.type: Easing.OutCubic } }
                Behavior on border.color { ColorAnimation { duration: 150; easing.type: Easing.OutCubic } }
                Column {
                    anchors.centerIn: parent
                    spacing: 2
                    Repeater {
                        model: 3
                        Rectangle { width: 4; height: 4; radius: 2; color: "#ededed" }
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
