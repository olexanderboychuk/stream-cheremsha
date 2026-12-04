import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

import components

// Cheremsha — Platforms control center (config left ~35%, analytics right ~65%)
Item {
    id: root
    anchors.fill: parent

    property bool platformCardsHidden: false
    Component.onCompleted: if (api) platformCardsHidden = api.platformCardsHiddenGet()
    onPlatformCardsHiddenChanged: if (api) api.platformCardsHiddenSet(platformCardsHidden)

    // Micro entrance transition, retriggered by MainWindow (enterPulse toggle)
    // on every cached navigation. GPU-cheap root opacity only, 120ms.
    property bool enterPulse: false
    onEnterPulseChanged: enterFade.restart()
    NumberAnimation {
        id: enterFade
        target: root
        property: "opacity"
        from: 0.97
        to: 1.0
        duration: 120
        easing.type: Easing.OutCubic
    }

    // Lightweight stream clock for the reference header (single 1s timer, text only).
    property int _streamSecs: 0
    function _fmtClock(s) {
        var h = Math.floor(s / 3600)
        var m = Math.floor((s % 3600) / 60)
        var ss = s % 60
        function p(n) { return (n < 10 ? "0" : "") + n }
        return p(h) + ":" + p(m) + ":" + p(ss)
    }
    Timer {
        id: streamClock
        interval: 1000
        running: true
        repeat: true
        onTriggered: {
            var anyOn = analyticsSlot ? analyticsSlot._anyPanelEnabled : false
            if (anyOn) root._streamSecs += 1
            else if (root._streamSecs !== 0) root._streamSecs = 0
        }
    }

    Rectangle {
        anchors.fill: parent
        color: ConnTheme.base
    }

    ColumnLayout {
        id: pageCol
        anchors.fill: parent
        anchors.leftMargin: ConnTheme.pageOuter
        anchors.rightMargin: ConnTheme.pageOuter
        anchors.topMargin: 24
        anchors.bottomMargin: 16
        spacing: ConnTheme.colGap

        // ---- Dual page headers (left over platform column, right over analytics) ----
        RowLayout {
            id: headerRow
            Layout.fillWidth: true
            Layout.preferredHeight: 64
            spacing: 0

            // LEFT header — matches left pane width (gutter aligns with splitter)
            Item {
                id: leftHeader
                Layout.preferredWidth: leftPane._animW
                Layout.minimumWidth: 0
                Layout.maximumWidth: leftPane._animW
                Layout.preferredHeight: 64
                visible: !root.platformCardsHidden
                clip: true

                ColumnLayout {
                    anchors.left: parent.left
                    anchors.right: parent.right
                    anchors.verticalCenter: parent.verticalCenter
                    spacing: 4
                    Text {
                        text: {
                            if (!api) return "Підключення платформ"
                            api.refreshCounter
                            var v = api.loc("connections.page_title")
                            return v && v.length ? v : "Підключення платформ"
                        }
                        color: ConnTheme.ink
                        font.pixelSize: ConnTheme.titlePx
                        font.weight: Font.Medium
                        elide: Text.ElideRight
                        Layout.fillWidth: true
                    }
                    Text {
                        text: {
                            if (!api) return ""
                            api.refreshCounter
                            return api.loc("connections.page_subtitle")
                        }
                        color: ConnTheme.muted
                        font.pixelSize: 12
                        elide: Text.ElideRight
                        Layout.fillWidth: true
                    }
                }
            }

            // Splitter gutter alignment
            Item {
                Layout.preferredWidth: 20
                Layout.preferredHeight: 64
                visible: !root.platformCardsHidden
            }

            // RIGHT header
            RowLayout {
                Layout.fillWidth: true
                Layout.preferredHeight: 64
                spacing: 12

                ColumnLayout {
                    Layout.fillWidth: true
                    Layout.alignment: Qt.AlignVCenter
                    spacing: 2
                    Text {
                        text: {
                            if (!api) return "Аналітика в реальному часі"
                            api.refreshCounter
                            var v = api.loc("connections.analytics_title")
                            if (!v || !v.length) v = api.loc("connections.section_analytics")
                            return v && v.length ? v : "Аналітика в реальному часі"
                        }
                        color: ConnTheme.ink
                        font.pixelSize: ConnTheme.titlePx
                        font.weight: Font.Medium
                        elide: Text.ElideRight
                        Layout.fillWidth: true
                    }
                    Text {
                        text: {
                            if (!api) return ""
                            api.refreshCounter
                            return api.loc("connections.analytics_subtitle")
                        }
                        color: ConnTheme.muted
                        font.pixelSize: 12
                        elide: Text.ElideRight
                        Layout.fillWidth: true
                    }
                }

                // On-air signature: one amber dot that pulses only while a
                // platform is live, plus the word. No pill, no glow.
                RowLayout {
                    Layout.alignment: Qt.AlignVCenter
                    visible: analyticsSlot._anyPanelEnabled
                    spacing: 8
                    Rectangle {
                        width: 8
                        height: 8
                        radius: 4
                        color: ConnTheme.accent
                        Layout.alignment: Qt.AlignVCenter
                    }
                    Text {
                        text: {
                            if (!api) return "Live"
                            api.refreshCounter
                            var v = api.loc("connections.status_live")
                            return v && v.length ? v : "Live"
                        }
                        color: ConnTheme.accentInk
                        font.pixelSize: ConnTheme.statusPx
                        font.weight: Font.Medium
                    }
                }

                // Stream duration — visually secondary
                ColumnLayout {
                    Layout.alignment: Qt.AlignVCenter
                    spacing: 2
                    Text {
                        Layout.alignment: Qt.AlignRight
                        text: root._fmtClock(root._streamSecs)
                        color: ConnTheme.ink
                        font.pixelSize: ConnTheme.metricPx
                        font.weight: Font.Medium
                        font.family: ConnTheme.monoFont
                    }
                    Text {
                        Layout.alignment: Qt.AlignRight
                        text: {
                            if (!api) return "Час стріму"
                            api.refreshCounter
                            return api.loc("connections.stream_time")
                        }
                        color: ConnTheme.muted
                        font.pixelSize: ConnTheme.secondaryPx
                    }
                }
            }
        }

        // ---- Workspace ----
        Item {
            Layout.fillWidth: true
            Layout.fillHeight: true

            RowLayout {
                id: row
                anchors.fill: parent
                spacing: 0

                // LEFT: configuration ~37% (wide enough for the summary toggle row)
                Item {
                    id: leftPane
                    property real _targetW: Math.min(460, Math.max(330, row.width * 0.37))
                    property real _animW: root.platformCardsHidden ? 0 : _targetW
                    Layout.preferredWidth: _animW
                    Layout.minimumWidth: 0
                    Layout.maximumWidth: _animW
                    Layout.fillHeight: true
                    opacity: root.platformCardsHidden ? 0.0 : 1.0
                    clip: true
                    // The one layout-property animation in the chrome: collapsing the platform pane
                    // has to move the split, and a transform would squash the cards inside it. It
                    // sits at the top of the band and is named in `tests/test_motion.py`.
                    Behavior on _animW { NumberAnimation { duration: 200; easing.type: Easing.OutCubic } }
                    Behavior on opacity { NumberAnimation { duration: 140; easing.type: Easing.OutCubic } }

                    ScrollView {
                        id: leftScroll
                        anchors.fill: parent
                        // Right inset: breathing room between cards and divider.
                        anchors.rightMargin: 10
                        clip: true
                        contentWidth: availableWidth
                        background: Item {}
                        ScrollBar.vertical: ScrollBar {
                            width: 7
                            policy: ScrollBar.AsNeeded
                            background: Rectangle {
                                implicitWidth: 7
                                radius: 3
                                color: "transparent"
                            }
                            contentItem: Rectangle {
                                implicitWidth: 4
                                radius: 2
                                color: parent.pressed ? ConnTheme.cardTop : (parent.hovered ? ConnTheme.cardTop : ConnTheme.cardTop)
                            }
                        }

                        PlatformCardsPanel {
                            id: col
                            width: Math.max(1, leftScroll.availableWidth - 2)
                            compact: false
                            spacing: ConnTheme.cardGap
                        }
                    }
                }

                // Divider + collapse — 1px vertical divider with centered handle
                Item {
                    id: splitter
                    Layout.preferredWidth: 20
                    Layout.fillHeight: true
                    visible: true

                    Rectangle {
                        id: splitLine
                        anchors.horizontalCenter: parent.horizontalCenter
                        anchors.top: parent.top
                        anchors.bottom: parent.bottom
                        anchors.topMargin: 8
                        anchors.bottomMargin: 8
                        width: 1
                        color: splitHover.containsMouse ? ConnTheme.cardTop : ConnTheme.divider
                        Behavior on color { ColorAnimation { duration: 140 } }
                    }

                    MouseArea {
                        id: splitHover
                        anchors.fill: parent
                        hoverEnabled: true
                        acceptedButtons: Qt.NoButton
                    }

                    SideCollapseHandle {
                        anchors.centerIn: parent
                        collapsed: root.platformCardsHidden
                        accent: splitHover.containsMouse ? ConnTheme.ink2 : ConnTheme.cardTop
                        onToggled: root.platformCardsHidden = !root.platformCardsHidden
                    }
                }

                // RIGHT: analytics (~65%)
                Item {
                    Layout.fillWidth: true
                    Layout.fillHeight: true

                    AnalyticsPanel {
                        id: analyticsSlot
                        anchors.fill: parent
                        // Left inset: breathing room between divider and content.
                        anchors.leftMargin: 10
                        fillHeight: false
                        alwaysVisible: false
                        footerReserve: {
                            if (!root.platformCardsHidden) return 0
                            if (!api) return 0
                            api.refreshCounter
                            return Math.max(0, api.footerHeightPx || 0)
                        }
                        _visibilityWide: root.platformCardsHidden || (row.width > (leftPane._animW + 160))
                    }

                    Rectangle {
                        visible: !analyticsSlot._anyPanelEnabled
                        anchors.fill: parent
                        anchors.leftMargin: 10
                        radius: ConnTheme.cardRadius
                        color: ConnTheme.cardBase

                        Column {
                            anchors.centerIn: parent
                            spacing: 8
                            width: Math.min(320, parent.width - 40)

                            Image {
                                source: Qt.resolvedUrl("../assets/icons/activity.svg")
                                width: 24
                                height: 24
                                anchors.horizontalCenter: parent.horizontalCenter
                                opacity: 0.45
                            }
                            Text {
                                width: parent.width
                                horizontalAlignment: Text.AlignHCenter
                                text: {
                                    if (!api) return ""
                                    api.refreshCounter
                                    return api.loc("connections.events_empty")
                                }
                                color: ConnTheme.ink
                                font.pixelSize: 13
                                font.weight: Font.Medium
                                opacity: 0.85
                            }
                            Text {
                                width: parent.width
                                horizontalAlignment: Text.AlignHCenter
                                wrapMode: Text.Wrap
                                text: {
                                    if (!api) return ""
                                    api.refreshCounter
                                    return api.loc("connections.analytics_empty")
                                }
                                color: ConnTheme.muted
                                font.pixelSize: 11
                            }
                        }
                    }
                }
            }
        }
    }
}
