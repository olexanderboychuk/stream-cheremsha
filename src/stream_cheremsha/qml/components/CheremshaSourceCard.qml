import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

// CheremshaSourceCard — ONE reusable source card for the Docks and Widgets
// pages. Owns the shared Cheremsha card language: dark surface, hairline border,
// 44px icon tile, title/status header, description, preview container,
// display-only URL field, copy/open/menu actions, hover treatment.
//
// Consumers supply data + behavior; the component never hardcodes source
// types. Widget-specific UI (dropdown menus, timers, editors) stays in the
// consumer, anchored to the exposed menuButton alias when needed.
Item {
    id: card

    // ---- content ----
    property string title: ""
    property string description: ""
    property string iconSource: ""
    property color accentColor: "#4a4a4d"
    property string statusText: ""
    property color statusColor: "#85858b"
    property color statusDotColor: "#4a4a4d"
    property string url: ""
    property int previewHeight: 96
    // Optional single-root content instantiated inside the preview container.
    // Null hides the preview block entirely (no gap left behind).
    property Component previewContent
    // Optional corner badge overlaid top-right of the preview
    // (e.g. widget platforms). Empty hides it.
    property string previewBadgeText: ""
    property color previewBadgeColor: "#85858b"

    // ---- chrome options ----
    property bool showOpenButton: true
    // Compact 34px square open action (widget cards). False keeps the text
    // button (Docks cards).
    property bool openIconOnly: false
    property bool showMenuButton: false
    property bool showToggle: false
    property bool toggleOn: false
    property string toggleTipText: ""
    // Floor for the description block: keeps previews/URLs/actions aligned
    // across cards whose texts wrap differently. 0 disables (Docks).
    property real descriptionMinHeight: 0
    property string copyButtonText: "Копіювати URL"
    property string openButtonText: "Відкрити"
    property string copyIconSource: Qt.resolvedUrl("../../assets/icons/web_copy.svg")
    property string openIconSource: Qt.resolvedUrl("../../assets/icons/web_open.svg")
    // Whole-card click (widget edit affordance). Disabled for Docks.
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

    // Content-driven height: anchored children do not propagate implicit
    // size, so derive it from the internal column.
    implicitHeight: cardBody.implicitHeight + 28

    Rectangle {
        id: cardBg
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
            enabled: card.clickEnabled
            hoverEnabled: card.clickEnabled
            cursorShape: card.clickEnabled ? Qt.PointingHandCursor : Qt.ArrowCursor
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
            spacing: 8

            RowLayout {
                Layout.fillWidth: true
                spacing: 12

                Item {
                    Layout.preferredWidth: 44
                    Layout.preferredHeight: 44
                    Layout.alignment: Qt.AlignVCenter

                    Rectangle {
                        anchors.fill: parent
                        radius: 9
                        color: card.accentColor
                        opacity: 0.15
                    }
                    Rectangle {
                        anchors.fill: parent
                        radius: 9
                        color: "transparent"
                        border.width: 1
                        border.color: card.accentColor
                        opacity: 0.5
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
                    spacing: 3

                    Text {
                        text: card.title
                        color: "#ededed"
                        font.pixelSize: 17
                        font.weight: Font.Medium
                        Layout.fillWidth: true
                        maximumLineCount: 1
                        elide: Text.ElideRight
                    }

                    RowLayout {
                        visible: card.statusText !== ""
                        spacing: 6

                        Rectangle {
                            Layout.alignment: Qt.AlignVCenter
                            width: 7
                            height: 7
                            radius: 3.5
                            color: card.statusDotColor
                        }

                        Text {
                            text: card.statusText
                            color: card.statusColor
                            font.pixelSize: 11
                            Layout.alignment: Qt.AlignVCenter
                        }
                    }
                }

                // Enable/disable switch (widgets). Hidden for Docks.
                Rectangle {
                    visible: card.showToggle
                    Layout.preferredWidth: 38
                    Layout.preferredHeight: 22
                    Layout.alignment: Qt.AlignVCenter
                    radius: 11
                    color: card.toggleOn ? (toggleMa.containsMouse ? "#4cc38a" : "#4a4a4d") : (toggleMa.containsMouse ? "#4a4a4d" : "#3a3a3d")
                    border.width: 1
                    border.color: card.toggleOn ? "#4cc38a" : (toggleMa.containsMouse ? "#85858b" : "#4a4a4d")
                    Behavior on color { ColorAnimation { duration: 150; easing.type: Easing.OutCubic } }
                    Behavior on border.color { ColorAnimation { duration: 150; easing.type: Easing.OutCubic } }
                    ToolTip.visible: toggleMa.containsMouse
                    ToolTip.text: card.toggleTipText !== "" ? card.toggleTipText : (card.toggleOn ? "Увімкнено" : "Вимкнено")
                    Rectangle {
                        width: 16
                        height: 16
                        radius: 8
                        color: "#1a1208"
                        anchors.verticalCenter: parent.verticalCenter
                        x: card.toggleOn ? parent.width - width - 3 : 3
                        Behavior on x { NumberAnimation { duration: 150; easing.type: Easing.OutCubic } }
                    }
                    MouseArea {
                        id: toggleMa
                        anchors.fill: parent
                        hoverEnabled: true
                        cursorShape: Qt.PointingHandCursor
                        onClicked: card.toggleClicked()
                    }
                }
            }

            Text {
                text: card.description
                color: "#85858b"
                font.pixelSize: 13
                Layout.fillWidth: true
                Layout.minimumHeight: card.descriptionMinHeight
                wrapMode: Text.Wrap
                elide: Text.ElideRight
            }

            Item { Layout.fillHeight: true }

            Loader {
                id: previewLoader
                Layout.fillWidth: true
                Layout.preferredHeight: card.previewHeight
                visible: card.previewContent !== null && card.previewContent !== undefined
                active: visible
                sourceComponent: card.previewContent

                // Corner badge overlaid top-right of the preview content.
                // A Loader child (not a layout item) so it adds no height.
                // Raised above the dynamically loaded preview item.
                Rectangle {
                    visible: card.previewBadgeText !== ""
                    z: 5
                    anchors.top: parent.top
                    anchors.right: parent.right
                    anchors.topMargin: 6
                    anchors.rightMargin: 6
                    implicitHeight: 20
                    implicitWidth: badgeLabel.implicitWidth + 14
                    radius: 10
                    color: "#232325"
                    border.width: 1
                    border.color: "#6b4a22"
                    Text {
                        id: badgeLabel
                        anchors.centerIn: parent
                        text: card.previewBadgeText
                        color: card.previewBadgeColor
                        font.pixelSize: 10
                        font.weight: Font.Medium
                    }
                }
            }

            Rectangle {
                Layout.fillWidth: true
                Layout.preferredHeight: 32
                radius: 8
                color: "#141415"
                border.width: 1
                border.color: "#2a2a2c"

                Text {
                    text: card.url
                    color: "#85858b"
                    font.pixelSize: 11
                    font.family: "monospace"
                    horizontalAlignment: Text.AlignLeft
                    verticalAlignment: Text.AlignVCenter
                    anchors.left: parent.left
                    anchors.right: parent.right
                    anchors.verticalCenter: parent.verticalCenter
                    anchors.leftMargin: 10
                    anchors.rightMargin: 10
                    elide: Text.ElideRight
                }
            }

            RowLayout {
                Layout.fillWidth: true
                spacing: 8

                Button {
                    id: copyBtn
                    Layout.fillWidth: true
                    Layout.maximumWidth: 140
                    hoverEnabled: true
                    focusPolicy: Qt.NoFocus
                    font.pixelSize: 13
                    font.weight: Font.Medium
                    contentItem: Row {
                        anchors.centerIn: parent
                        spacing: 6
                        Image {
                            source: card.copyIconSource
                            visible: card.copyIconSource !== ""
                            width: 14
                            height: 14
                            anchors.verticalCenter: parent.verticalCenter
                        }
                        Text {
                            text: copyBtn.text
                            color: "#ededed"
                            font: copyBtn.font
                            horizontalAlignment: Text.AlignHCenter
                            verticalAlignment: Text.AlignVCenter
                            anchors.verticalCenter: parent.verticalCenter
                        }
                    }
                    background: Rectangle {
                        radius: 6
                        color: copyBtn.pressed ? "#19191b" : (copyBtn.hovered ? "#2a2a2c" : "#232325")
                        border.width: 1
                        border.color: copyBtn.hovered ? "#4a4a4d" : "#3a3a3d"
                        Behavior on color { ColorAnimation { duration: 120; easing.type: Easing.OutCubic } }
                    }
                    text: card.copyButtonText
                    onClicked: card.copyClicked()
                }

                Button {
                    id: openBtn
                    visible: card.showOpenButton
                    Layout.fillWidth: !card.openIconOnly
                    Layout.maximumWidth: card.openIconOnly ? 34 : 100
                    Layout.preferredWidth: card.openIconOnly ? 34 : -1
                    Layout.preferredHeight: card.openIconOnly ? 32 : -1
                    Layout.alignment: Qt.AlignVCenter
                    hoverEnabled: true
                    focusPolicy: Qt.NoFocus
                    font.pixelSize: 13
                    ToolTip.visible: card.openIconOnly && openBtn.hovered
                    ToolTip.text: card.openButtonText
                    contentItem: card.openIconOnly ? openIconGlyph : openTextRow
                    Row {
                        id: openTextRow
                        visible: !card.openIconOnly
                        anchors.centerIn: parent
                        spacing: 6
                        Image {
                            source: card.openIconSource
                            visible: card.openIconSource !== ""
                            width: 14
                            height: 14
                            anchors.verticalCenter: parent.verticalCenter
                        }
                        Text {
                            text: openBtn.text
                            color: "#a1a1a6"
                            font: openBtn.font
                            horizontalAlignment: Text.AlignHCenter
                            verticalAlignment: Text.AlignVCenter
                            anchors.verticalCenter: parent.verticalCenter
                        }
                    }
                    Image {
                        id: openIconGlyph
                        visible: card.openIconOnly
                        source: card.openIconSource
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
                    text: card.openButtonText
                    onClicked: card.openClicked()
                }

                Rectangle {
                    id: kebabBtn
                    visible: card.showMenuButton
                    Layout.preferredWidth: 34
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
                        onClicked: card.menuClicked()
                    }
                }
            }
        }
    }
}
