import QtQuick
import QtQuick.Layouts

import components
// Generic centered modal overlay for Cheremsha desktop UI.
// Lightweight: plain opacity/scale NumberAnimations (~160ms), no effects,
// no blur, no shaders. Body/footer injected via Components; Loaders report
// the loaded item's implicitHeight so the dialog sizes to its content and
// nothing collapses or overlaps.
Item {
    id: modal
    anchors.fill: parent
    visible: false
    focus: true
    z: 1000

    property string title: ""
    property string subtitle: ""
    property bool opened: false
    property real preferredWidth: 560
    // Backdrop target: rgba(0,0,0,0.45-0.55). Pure black at 0.5 keeps the
    // page recognizable instead of hiding it.
    property real dimOpacity: 0.5
    property Component body: null
    property Component footer: null
    property bool closeOnBackdropClick: true

    signal closeRequested()

    function open() {
        visible = true;
        bodyScope.forceActiveFocus();
        backdrop.opacity = modal.dimOpacity;
        dialog.opacity = 1.0;
        dialog.scale = 1.0;
    }

    function close() {
        backdrop.opacity = 0.0;
        dialog.opacity = 0.0;
        dialog.scale = 0.99;
        hideTimer.restart();
    }

    onOpenedChanged: {
        if (opened) open();
        else if (visible) close();
    }

    Timer {
        id: hideTimer
        interval: 180
        repeat: false
        onTriggered: {
            if (!modal.opened) modal.visible = false;
        }
    }

    Rectangle {
        id: backdrop
        anchors.fill: parent
        color: ConnTheme.scrim
        opacity: 0.0
        Behavior on opacity { NumberAnimation { duration: 160; easing.type: Easing.OutCubic } }
        MouseArea {
            anchors.fill: parent
            hoverEnabled: true
            onClicked: if (modal.closeOnBackdropClick) modal.closeRequested()
            onWheel: function (wheel) { wheel.accepted = true; }
        }
    }

    Rectangle {
        id: dialog
        Accessible.role: Accessible.Dialog
        Accessible.name: modal.title
        anchors.centerIn: parent
        width: Math.min(modal.preferredWidth, parent.width - 64)
        // Content-driven height: never a tiny strip, never overflowing.
        height: Math.max(260, Math.min(parent.height - 48, bodyCol.implicitHeight + 44))
        opacity: 0.0
        scale: 0.98
        transformOrigin: Item.Center
        radius: ConnTheme.panelRadius
        color: ConnTheme.base
        border.width: 1
        border.color: ConnTheme.cardEdge
        Behavior on opacity { NumberAnimation { duration: 170; easing.type: Easing.OutCubic } }
        Behavior on scale { NumberAnimation { duration: 170; easing.type: Easing.OutCubic } }

        // Top hairline: surface step that reads the dialog off the page.
        Rectangle {
            anchors.top: parent.top
            anchors.left: parent.left
            anchors.right: parent.right
            anchors.topMargin: 1
            anchors.leftMargin: 13
            anchors.rightMargin: 13
            height: 1
            radius: 0
            color: ConnTheme.cardTop
        }

        MouseArea {
            anchors.fill: parent
            onClicked: function (mouse) { mouse.accepted = true; }
        }

        FocusScope {
            id: bodyScope
            anchors.left: parent.left
            anchors.right: parent.right
            anchors.top: parent.top
            anchors.leftMargin: 24
            anchors.rightMargin: 24
            anchors.topMargin: 20
            // Tab stays inside the dialog: the scope is the traversal root.
            activeFocusOnTab: true
            focus: true

            ColumnLayout {
                id: bodyCol
                anchors.fill: parent
                spacing: 0

            RowLayout {
                id: headerRow
                Layout.fillWidth: true
                Layout.preferredHeight: 60
                spacing: 12
                ColumnLayout {
                    Layout.fillWidth: true
                    Layout.alignment: Qt.AlignVCenter
                    spacing: 4
                    Text {
                        text: modal.title
                        color: ConnTheme.ink
                        font.pixelSize: 18
                        font.weight: Font.Medium
                        elide: Text.ElideRight
                        Layout.fillWidth: true
                    }
                    Text {
                        visible: modal.subtitle !== ""
                        text: modal.subtitle
                        color: ConnTheme.muted
                        font.pixelSize: 12
                        wrapMode: Text.Wrap
                        Layout.fillWidth: true
                    }
                }
                Rectangle {
                    id: closeBtn
                    Layout.preferredWidth: 36
                    Layout.preferredHeight: 36
                    Layout.alignment: Qt.AlignTop
                    Accessible.role: Accessible.Button
                    Accessible.name: "Close"
                    Accessible.onPressAction: modal.closeRequested()
                    focus: true
                    activeFocusOnTab: true
                    radius: ConnTheme.cardRadius
                    color: closeMa.containsMouse ? ConnTheme.cardEdge : ConnTheme.raised
                    border.width: 1
                    border.color: (closeBtn.visualFocus ? ConnTheme.focusRing
                        : closeMa.containsMouse ? ConnTheme.cardTop : ConnTheme.cardEdge)
                    Behavior on color { ColorAnimation { duration: 120 } }
                    Behavior on border.color { ColorAnimation { duration: 120 } }
                    scale: closeMa.pressed ? ConnTheme.pressScale : 1.0
                    Behavior on scale { NumberAnimation { duration: 120; easing.type: Easing.OutCubic } }
                    Image {
                        anchors.centerIn: parent
                        width: 15
                        height: 15
                        source: Qt.resolvedUrl("../../assets/icons/x.svg")
                    }
                    MouseArea {
                        id: closeMa
                        anchors.fill: parent
                        hoverEnabled: true
                        cursorShape: Qt.PointingHandCursor
                        focus: true
                        Keys.onReturnPressed: modal.closeRequested()
                        Keys.onSpacePressed: modal.closeRequested()
                        onClicked: modal.closeRequested()
                    }
                }
            }

            Item { Layout.preferredHeight: 20 }

            Loader {
                id: bodyLoader
                Layout.fillWidth: true
                Layout.preferredHeight: item ? item.implicitHeight : 0
                sourceComponent: modal.body
                active: modal.body !== null
            }

            Item { Layout.preferredHeight: 16 }

            Rectangle {
                Layout.fillWidth: true
                Layout.preferredHeight: 1
                color: ConnTheme.cardBase
            }

            Loader {
                id: footerLoader
                Layout.fillWidth: true
                Layout.topMargin: 16
                Layout.bottomMargin: 6
                Layout.preferredHeight: item ? item.implicitHeight : 0
                sourceComponent: modal.footer
                active: modal.footer !== null
            }
            }
        }

        Keys.onEscapePressed: modal.closeRequested()
    }

    Keys.onEscapePressed: modal.closeRequested()
}
