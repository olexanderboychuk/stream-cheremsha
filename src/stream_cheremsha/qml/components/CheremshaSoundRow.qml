import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

import components

// LIST row variant of the premium sound surface — same contract, palette,
// category colors, waveform, keycap, play button and menu as CheremshaSoundCard.
// Contract preserved: soundId/soundName/category/peaks/durationSec/hotkey/
// playing/broken/cooldownLeft/progress + play/stop/hotkey/edit/duplicate/
// remove/retry/relink signals.
Rectangle {
    id: root
    property string soundId: ""
    property string soundName: "AIRHORN"
    property string category: "Меми"
    property var peaks: []
    property double durationSec: 1.2
    property string hotkey: "F2"
    property bool playing: false
    property double progress: 0.0
    property double cooldownLeft: 0.0
    property bool broken: false

    signal playRequested()
    signal stopRequested()
    signal hotkeyClicked()
    signal editRequested()
    signal duplicateRequested()
    signal removeRequested()
    signal retryRequested()
    signal relinkRequested()
    signal menuOpened()

    implicitWidth: 600
    implicitHeight: 72
    radius: ConnTheme.cardRadius
    color: ConnTheme.raised
    border.width: 1
    border.color: root.activeFocus ? ConnTheme.focusRing
        : root.playing ? ConnTheme.accentDeep
        : root.broken ? ConnTheme.pillNegativeBg
        : hoverMa.containsMouse ? ConnTheme.btnEdgeHover : ConnTheme.btnEdge
    Behavior on color { ColorAnimation { duration: 150 } }
    Behavior on border.color { ColorAnimation { duration: 150 } }

    // left accent hairline when playing
    Rectangle {
        visible: root.playing
        anchors.left: parent.left
        anchors.top: parent.top
        anchors.bottom: parent.bottom
        anchors.leftMargin: 1
        anchors.topMargin: 11
        anchors.bottomMargin: 11
        width: 2
        radius: 1
        color: root.playing ? ConnTheme.accent : ConnTheme.cardTop
    }

    Accessible.role: Accessible.Button
    Accessible.name: root.soundName + " " + (root.hotkey !== "" ? root.hotkey : "")
    activeFocusOnTab: true
    Keys.onReturnPressed: if (!root.broken) root.playRequested()
    Keys.onSpacePressed: if (!root.broken) root.playRequested()

    property bool menuOpen: false

    function openMenu() {
        root.menuOpen = true;
        root.menuOpened();
    }
    function closeMenu() { root.menuOpen = false; }

    function fmtDur(sec) {
        var s = Math.max(0, Math.floor(Number(sec) || 0));
        var m = Math.floor(s / 60);
        var r = s % 60;
        if (m > 0) return "0" + m + ":" + (r < 10 ? "0" + r : r);
        return "0:0" + r;
    }
    function catColor(c) {
        // data:start: category tag colours - data labels on a card, not chrome accent. The pair is
        // a surface step with one hairline and ink, and it is read back as strings.
        switch (c) {
        case "Меми": return ["#262423", "#b9b6b4"];
        case "Реакції": return ["#262423", "#8f8c8a"];
        case "Голоси": return ["#262423", "#b9b6b4"];
        case "Музика": return ["#262423", "#8f8c8a"];
        case "Ігри": return ["#262423", "#b9b6b4"];
        case "Alerts": return ["#262423", "#8f8c8a"];
        case "Атмосфера": return ["#262423", "#b9b6b4"];
        default: return ["#262423", "#8f8c8a"];
        }
    }
    // data:end

    // Click-through layer FIRST (below content): controls on top receive
    // their clicks; empty row areas fall through here and toggle playback.
    MouseArea {
        id: pressMa
        anchors.fill: parent
        acceptedButtons: Qt.LeftButton | Qt.RightButton
        hoverEnabled: false
        onClicked: function (mouse) {
            if (mouse.button === Qt.RightButton) {
                root.menuOpen ? root.closeMenu() : root.openMenu();
                return;
            }
            if (root.menuOpen) { root.closeMenu(); return; }
            if (!root.broken) { root.playing ? root.stopRequested() : root.playRequested(); }
        }
        onPressAndHold: root.menuOpen ? root.closeMenu() : root.openMenu()
    }
    MouseArea {
        id: hoverMa
        anchors.fill: parent
        hoverEnabled: true
        acceptedButtons: Qt.NoButton
        cursorShape: Qt.PointingHandCursor
    }

    RowLayout {
        anchors.fill: parent
        anchors.leftMargin: 12
        anchors.rightMargin: 12
        anchors.topMargin: 10
        anchors.bottomMargin: 10
        spacing: 12

        CheremshaPlayButton {
            playing: root.playing
            enabled: !root.broken && !(root.cooldownLeft > 0.05 && !root.playing)
            Layout.alignment: Qt.AlignVCenter
            onClicked: root.playing ? root.stopRequested() : root.playRequested()
        }

        ColumnLayout {
            Layout.preferredWidth: 210
            Layout.alignment: Qt.AlignVCenter
            spacing: 4
            Text {
                text: root.soundName
                color: ConnTheme.ink
                font.pixelSize: 14
                font.weight: Font.Medium
                elide: Text.ElideRight
                Layout.fillWidth: true
            }
            RowLayout {
                spacing: 6
                Rectangle {
                    Layout.preferredWidth: Math.min(120, catLbl.implicitWidth + 14)
                    Layout.preferredHeight: 18
                    radius: 4
                    color: root.catColor(root.category)[0]
                    border.width: 1
                    border.color: "#55" + root.catColor(root.category)[1].slice(1)
                    Text {
                        id: catLbl
                        anchors.centerIn: parent
                        text: root.category
                        color: root.catColor(root.category)[1]
                        font.pixelSize: 10
                        font.weight: Font.Medium
                    }
                }
                RowLayout {
                    spacing: 4
                    visible: root.playing
                    Rectangle {
                        width: 6; height: 6; radius: 3
                        color: ConnTheme.muted
                        Layout.alignment: Qt.AlignVCenter
                    }
                    Text { text: spApi.strings.card_playing || "PLAYING"; color: ConnTheme.muted; font.pixelSize: 9; font.weight: Font.Medium }
                }
                Text {
                    visible: root.cooldownLeft > 0.05 && !root.playing
                    text: Number(root.cooldownLeft).toFixed(1) + "s"
                    color: ConnTheme.muted
                    font.pixelSize: 10
                }
            }
        }

        // waveform: flexible middle band, progress fill + playhead
        Item {
            Layout.fillWidth: true
            Layout.fillHeight: true
            Layout.minimumWidth: 80
            clip: true
            Repeater {
                id: peaksRep
                model: (root.peaks && root.peaks.length > 0) ? root.peaks : [0.25, 0.5, 0.35, 0.65, 0.45, 0.7, 0.3, 0.55, 0.4, 0.6, 0.28, 0.5]
                property real barGap: peaksRep.count > 24 ? 1 : 3
                property real barW: Math.max(1, (parent.width - (peaksRep.count - 1) * peaksRep.barGap) / Math.max(1, peaksRep.count))
                delegate: Rectangle {
                    property bool filled: (index / Math.max(1, peaksRep.count)) < root.progress
                    width: peaksRep.barW
                    x: index * (peaksRep.barW + peaksRep.barGap)
                    height: Math.max(3, modelData * parent.height)
                    anchors.bottom: parent.bottom
                    radius: 1.5
                    color: root.playing
                        ? (filled ? ConnTheme.accent : ConnTheme.muted)
                        : (filled ? ConnTheme.muted : ConnTheme.cardTop)
                    Behavior on color { ColorAnimation { duration: 150 } }
                }
            }
            Rectangle {
                visible: root.playing
                x: parent.width * Math.min(1, root.progress) - 1
                width: 2
                anchors.top: parent.top
                anchors.bottom: parent.bottom
                radius: 1
                color: ConnTheme.ink
            }
            Text {
                visible: root.broken
                anchors.verticalCenter: parent.verticalCenter
                text: spApi.strings.file_missing || "Файл не знайдено"
                color: ConnTheme.negative
                font.pixelSize: 11
            }
        }

        CheremshaKeycap {
            id: rowKey
            keyText: root.hotkey
            emptyLabel: spApi.strings.hotkey_assign || "Призначити"
            Layout.alignment: Qt.AlignVCenter
            onClicked: root.hotkeyClicked()
        }
        Text {
            text: root.fmtDur(root.durationSec)
            color: ConnTheme.muted
            font.pixelSize: 11
            Layout.alignment: Qt.AlignVCenter
            Layout.preferredWidth: 36
            horizontalAlignment: Text.AlignRight
        }
        Rectangle {
            id: menuBtn
            Layout.preferredWidth: 28
            Layout.preferredHeight: 28
            Layout.alignment: Qt.AlignVCenter
            radius: ConnTheme.buttonRadius
            color: root.menuOpen || menuMa.containsMouse ? ConnTheme.cardBase : "transparent"
            border.width: 1
            border.color: root.menuOpen ? ConnTheme.cardEdge : "transparent"
            opacity: hoverMa.containsMouse || root.menuOpen ? 1.0 : 0.55
            Behavior on opacity { NumberAnimation { duration: 140 } }
            Image {
                anchors.centerIn: parent
                width: 15; height: 15
                source: Qt.resolvedUrl("../../assets/icons/web_more.svg")
            }
            MouseArea {
                id: menuMa
                anchors.fill: parent
                hoverEnabled: true
                cursorShape: Qt.PointingHandCursor
                onClicked: root.menuOpen ? root.closeMenu() : root.openMenu()
            }
        }
    }

    // global-hotkey flash: row accent pulse + keycap highlight
    function flashHotkey() {
        hotFlash.restart();
        rowKey.flash();
    }
    // The hotkey flash is a state-change pulse: three beats, all inside the band, so the pulse
    // reads as one gesture (120 on, 200 hold, 160 off) and never as a strobe.
    SequentialAnimation {
        id: hotFlash
        PropertyAnimation { target: root; property: "border.color"; to: ConnTheme.accent; duration: 120 }
        PauseAnimation { duration: 200 }
        PropertyAnimation { target: root; property: "border.color";
            to: root.playing ? ConnTheme.accentDeep : ConnTheme.btnEdge; duration: 160 }
    }

    // Row dropdown — rendered in-scene, full Cheremsha theme, no native look.
    component MenuRow: Rectangle {
        id: mrow
        property alias label: lbl.text
        property bool danger: false
        property bool rowEnabled: true
        signal clicked()
        implicitWidth: 198
        implicitHeight: 32
        radius: ConnTheme.buttonRadius
        color: !mrow.rowEnabled ? "transparent"
            : rowMa.pressed ? ConnTheme.cardEdge
            : (rowMa.containsMouse ? ConnTheme.cardBase : "transparent")
        border.width: 1
        border.color: rowMa.containsMouse && mrow.rowEnabled ? ConnTheme.cardEdge : "transparent"
        Behavior on color { ColorAnimation { duration: 110 } }
        Text {
            id: lbl
            anchors.fill: parent
            anchors.leftMargin: 12
            anchors.rightMargin: 12
            verticalAlignment: Text.AlignVCenter
            elide: Text.ElideRight
            font.pixelSize: 13
            color: !mrow.rowEnabled ? ConnTheme.cardTop
                : mrow.danger ? (rowMa.containsMouse ? ConnTheme.negative : ConnTheme.negative)
                : (rowMa.containsMouse ? ConnTheme.ink : ConnTheme.ink2)
        }
        MouseArea {
            id: rowMa
            anchors.fill: parent
            hoverEnabled: true
            cursorShape: mrow.rowEnabled ? Qt.PointingHandCursor : Qt.ArrowCursor
            onClicked: if (mrow.rowEnabled) { root.closeMenu(); mrow.clicked(); }
        }
    }

    Rectangle {
        id: menuPanel
        visible: root.menuOpen
        anchors.top: parent.top
        anchors.right: parent.right
        anchors.topMargin: 44
        anchors.rightMargin: 10
        width: 210
        height: menuCol.implicitHeight + 12
        radius: ConnTheme.cardRadius
        color: ConnTheme.fieldBg
        border.width: 1
        border.color: ConnTheme.raised
        z: 50

        Column {
            id: menuCol
            anchors.fill: parent
            anchors.margins: 6
            spacing: 2
            MenuRow {
                label: root.playing ? (spApi.strings.menu_stop || "Стоп") : (spApi.strings.menu_play || "Відтворити")
                rowEnabled: !root.broken
                onClicked: root.playing ? root.stopRequested() : root.playRequested()
            }
            MenuRow {
                label: spApi.strings.menu_retry || "Спробувати знову"
                visible: root.broken
                onClicked: root.retryRequested()
            }
            MenuRow {
                label: spApi.strings.menu_relink || "Змінити файл…"
                visible: root.broken
                onClicked: root.relinkRequested()
            }
            MenuRow { label: spApi.strings.menu_hotkey || "Хоткей…"; onClicked: root.hotkeyClicked() }
            MenuRow { label: spApi.strings.menu_edit || "Редагувати…"; onClicked: root.editRequested() }
            MenuRow { label: spApi.strings.menu_duplicate || "Дублювати"; onClicked: root.duplicateRequested() }
            Rectangle {
                width: 198
                height: 9
                color: "transparent"
                Rectangle {
                    anchors.centerIn: parent
                    width: parent.width - 16
                    height: 1
                    color: ConnTheme.cardBase
                }
            }
            MenuRow { label: spApi.strings.menu_remove || "Видалити"; danger: true; onClicked: root.removeRequested() }
        }
    }

    Keys.onEscapePressed: root.closeMenu()
}
