pragma ComponentBehavior: Bound
import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "components"
import components

Rectangle {
    id: root
    objectName: "universalEditorShell"
    property string instanceName: "Widget instance"
    property string instanceId: ""
    property string typeName: "Widget type"
    property string typeId: ""
    property string saveState: "saved" // saved | dirty | invalid
    property var sections: []
    readonly property color cardBase: ConnTheme.cardBase
    readonly property color cardEdge: ConnTheme.cardEdge
    readonly property color cardEdgeStrong: ConnTheme.cardTop
    readonly property color ink: ConnTheme.ink
    readonly property color accent: ConnTheme.accent
    readonly property color accentHover: ConnTheme.accentBtnHover
    readonly property color accentPress: ConnTheme.accentBtnPress
    signal backRequested()
    signal saveRequested()
    signal resetRequested()
    signal copyRequested()
    signal settingChanged(string field, var value)

    // Adaptive breakpoints driven by the editor root width.
    readonly property bool narrowMode: root.width < 1100
    readonly property bool twoColumnSections: root.width >= 1500

    component EditorButton: Button {
        id: buttonRoot
        property bool primary: false
        hoverEnabled: true
        implicitHeight: 36
        leftPadding: 14
        rightPadding: 14
        contentItem: Text {
            text: buttonRoot.text
            color: buttonRoot.primary ? ConnTheme.accentFg : ConnTheme.ink
            font.pixelSize: 12
            font.weight: buttonRoot.primary ? Font.DemiBold : Font.Normal
            horizontalAlignment: Text.AlignHCenter
            verticalAlignment: Text.AlignVCenter
        }
        background: Rectangle {
            radius: ConnTheme.buttonRadius
            color: !buttonRoot.enabled ? ConnTheme.raised
                : buttonRoot.pressed ? (buttonRoot.primary ? root.accentPress : ConnTheme.btnPress)
                : (buttonRoot.hovered ? (buttonRoot.primary ? root.accentHover : ConnTheme.btnHover)
                    : (buttonRoot.primary ? ConnTheme.accent : ConnTheme.btnRest))
            border.width: buttonRoot.primary ? 0 : 1
            border.color: buttonRoot.primary ? "transparent"
                : (buttonRoot.hovered ? ConnTheme.btnEdgeHover : ConnTheme.btnEdge)
            Behavior on color { ColorAnimation { duration: 120; easing.type: Easing.OutCubic } }
            Behavior on border.color { ColorAnimation { duration: 120; easing.type: Easing.OutCubic } }
        }
    }

    color: ConnTheme.base
    border.color: ConnTheme.cardEdge
    border.width: 1
    radius: ConnTheme.panelRadius

    ColumnLayout {
        anchors.fill: parent
        spacing: 0

        Control {
            id: editorHeader
            Layout.fillWidth: true
            Layout.preferredHeight: 64
            Layout.minimumHeight: 64
            Layout.maximumHeight: 64
            leftPadding: 32
            rightPadding: 32
            background: Rectangle {
                color: ConnTheme.cardBase
                border.color: ConnTheme.cardEdge
            }
            contentItem: RowLayout {
                spacing: 16

                EditorButton {
                    text: api ? api.loc("widgets.common.back") : "Back"
                    Layout.alignment: Qt.AlignVCenter
                    Layout.preferredWidth: 96
                    Layout.minimumWidth: 96
                    Layout.maximumWidth: 96
                    implicitHeight: 34
                    leftPadding: 12
                    rightPadding: 12
                    onClicked: root.backRequested()
                }

                Rectangle {
                    Layout.alignment: Qt.AlignVCenter
                    Layout.preferredWidth: 1
                    Layout.minimumWidth: 1
                    Layout.maximumWidth: 1
                    Layout.preferredHeight: 26
                    Layout.minimumHeight: 26
                    Layout.maximumHeight: 26
                    color: ConnTheme.divider
                }

                ColumnLayout {
                    Layout.alignment: Qt.AlignVCenter
                    Layout.fillWidth: true
                    Layout.minimumWidth: 0
                    spacing: 3
                    Text {
                        Layout.fillWidth: true
                        text: root.instanceName
                        color: ConnTheme.ink
                        font.pixelSize: 17
                        font.weight: Font.Medium
                        elide: Text.ElideRight
                    }
                    Text {
                        Layout.fillWidth: true
                        text: root.typeName + " · Instance"
                        color: ConnTheme.muted
                        font.pixelSize: 11
                        elide: Text.ElideRight
                    }
                }

                Item {
                    Layout.fillWidth: true
                    Layout.minimumWidth: 0
                }

                Text {
                    Layout.alignment: Qt.AlignVCenter
                    Layout.preferredWidth: 160
                    Layout.minimumWidth: 140
                    Layout.maximumWidth: 190
                    text: root.saveState === "dirty" ? "Є незбережені зміни" : root.saveState === "invalid" ? "Перевірте поля" : "Усі зміни збережено"
                    color: root.saveState === "dirty" ? ConnTheme.accent
                        : root.saveState === "invalid" ? ConnTheme.negative : ConnTheme.positive
                    font.pixelSize: 11
                    horizontalAlignment: Text.AlignRight
                    elide: Text.ElideRight
                }
            }
        }

        Item {
            Layout.fillWidth: true
            Layout.fillHeight: true

            GridLayout {
                id: contentGrid
                anchors.fill: parent
                anchors.leftMargin: 40
                anchors.rightMargin: 40
                anchors.topMargin: 28
                anchors.bottomMargin: 28
                columns: root.narrowMode ? 1 : 2
                columnSpacing: 40
                rowSpacing: 24

                Item {
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                    Layout.minimumWidth: 420
                    Layout.columnSpan: 1
                    ScrollView {
                        id: settingsScroll
                        anchors.fill: parent
                        clip: true
                        ColumnLayout {
                            // Full viewport width — no 720px cap, so the grid below
                            // can actually spread into 2 columns on wide screens.
                            width: settingsScroll.availableWidth
                            spacing: 0
                            Text { text: "Settings"; color: ConnTheme.ink; font.pixelSize: 14; font.weight: Font.Medium; Layout.bottomMargin: 6 }
                            Text { text: "Only the capabilities provided by this widget type appear here."; color: ConnTheme.muted; font.pixelSize: 11; Layout.bottomMargin: 20 }
                            GridLayout {
                                id: sectionsGrid
                                Layout.fillWidth: true
                                columns: root.twoColumnSections ? 2 : 1
                                columnSpacing: 20
                                rowSpacing: 24
                                Repeater {
                                    model: root.sections
                                    delegate: WidgetEditorSection {
                                        id: sectionDelegate
                                        required property var modelData
                                        required property int index
                                        title: modelData.title
                                        description: modelData.description || ""
                                        icon: modelData.icon || ""
                                        expanded: modelData.expanded !== false
                                        validationState: modelData.validationState || "normal"
                                        // No width bindings here on purpose: in a
                                        // GridLayout, fillWidth items share the
                                        // column width automatically. Binding
                                        // preferredWidth to sectionsGrid.width is
                                        // circular (grid starts at 0) and collapses
                                        // the layout back to one column.
                                        Layout.fillWidth: true
                                        Layout.alignment: Qt.AlignTop
                                        Layout.minimumWidth: 320
                                        Layout.columnSpan: (root.twoColumnSections && (modelData.fullWidth === true || (modelData.controls || []).length > 6)) ? 2 : 1
                                        Repeater {
                                            model: sectionDelegate.modelData.controls || []
                                            delegate: WidgetEditorControl {
                                                required property var modelData
                                                label: modelData.label
                                                description: modelData.description || ""
                                                type: modelData.type || "text"
                                                field: modelData.field || ""
                                                 value: modelData.value
                                                 options: modelData.options || []
                                                 optionLabels: modelData.optionLabels || []
                                                 minimum: modelData.minimum || 0
                                                maximum: modelData.maximum || 100
                                                 wide: modelData.wide !== undefined ? modelData.wide : ["slider", "textarea", "url", "list", "social_platforms", "leaderboard_sequence", "repeater", "draggable", "file", "image"].indexOf(type) >= 0
                                                onChanged: function(field, value) { root.settingChanged(field, value); root.saveState = "dirty" }
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }

                ColumnLayout {
                    Layout.alignment: root.narrowMode ? Qt.AlignLeft : Qt.AlignTop
                    Layout.fillWidth: root.narrowMode
                    Layout.preferredWidth: root.narrowMode ? contentGrid.width : 360
                    Layout.minimumWidth: 300
                    Layout.maximumWidth: root.narrowMode ? contentGrid.width : 440
                    spacing: 12
                    Text { text: "Preview"; color: ConnTheme.ink; font.pixelSize: 14; font.weight: Font.Medium }
                     Rectangle {
                         Layout.fillWidth: true
                         Layout.preferredHeight: 280
                         Layout.minimumHeight: 240
                         Layout.maximumHeight: 360
                         color: ConnTheme.cardBase
                         border.color: ConnTheme.cardEdge
                         border.width: 1
                         radius: 12

                         ColumnLayout {
                             anchors.centerIn: parent
                             width: Math.min(parent.width - 48, 300)
                             spacing: 10

                             Rectangle {
                                 Layout.alignment: Qt.AlignHCenter
                                 implicitWidth: 52
                                 implicitHeight: 52
                                 radius: 6
                                 color: ConnTheme.raised
                                 border.color: ConnTheme.cardTop
                                 border.width: 1
                                 Image {
                                     anchors.centerIn: parent
                                     source: Qt.resolvedUrl("../assets/icons/web_layout.svg")
                                     width: 22
                                     height: 22
                                     smooth: true
                                 }
                             }

                             Text {
                                 Layout.fillWidth: true
                                 text: "Прев'ю віджета"
                                 color: root.ink
                                 font.pixelSize: 16
                                 font.weight: Font.Medium
                                 horizontalAlignment: Text.AlignHCenter
                             }

                             Text {
                                 Layout.fillWidth: true
                                 text: "Відкрити віджет у браузері"
                                 color: ConnTheme.muted
                                 font.pixelSize: 11
                                 horizontalAlignment: Text.AlignHCenter
                                 wrapMode: Text.WordWrap
                             }

                             EditorButton {
                                 Layout.alignment: Qt.AlignHCenter
                                 primary: true
                                 text: "Показати прев'ю"
                                 implicitHeight: 40
                                 leftPadding: 20
                                 rightPadding: 20
                                 onClicked: if (api) api.openWidgetInstanceUrl(root.instanceId)
                             }
                         }
                     }
                }
            }
        }

        Rectangle {
            Layout.fillWidth: true
            implicitHeight: 58
            color: ConnTheme.cardBase
            border.color: ConnTheme.cardEdge
            RowLayout {
                anchors.fill: parent; anchors.leftMargin: 32; anchors.rightMargin: 32; spacing: 10
                Item { Layout.fillWidth: true }
                EditorButton { text: "Скинути"; onClicked: root.resetRequested() }
                EditorButton { text: "Скопіювати URL"; onClicked: root.copyRequested() }
                EditorButton { primary: true; text: "Зберегти й застосувати"; enabled: root.saveState !== "invalid"; leftPadding: 16; rightPadding: 16; onClicked: { root.saveRequested(); root.saveState = "saved" } }
            }
        }
    }
}
