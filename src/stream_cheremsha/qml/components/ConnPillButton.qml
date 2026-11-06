import QtQuick
import QtQuick.Controls

import components

Button {
    id: pillCtl
    property int pillFontSize: 13
    property color colRest: "#19191b"
    property color colHover: "#3a3a3d"
    property color colPress: "#3a3a3d"
    property color borRest: ConnTheme.cardEdge
    property color borHover: "#4a4a4d"
    hoverEnabled: true
    focusPolicy: Qt.NoFocus
    font.pixelSize: pillFontSize
    contentItem: Text {
        text: pillCtl.text
        color: pillCtl.hovered ? "#ededed" : ConnTheme.ink
        font.pixelSize: pillCtl.pillFontSize
        horizontalAlignment: Text.AlignHCenter
        verticalAlignment: Text.AlignVCenter
        Behavior on color { ColorAnimation { duration: 120; easing.type: Easing.OutCubic } }
    }
    background: Rectangle {
        radius: 6
        color: pillCtl.pressed ? pillCtl.colPress : (pillCtl.hovered ? pillCtl.colHover : pillCtl.colRest)
        border.width: 1
        border.color: pillCtl.hovered ? pillCtl.borHover : pillCtl.borRest
        Behavior on color { ColorAnimation { duration: 120; easing.type: Easing.OutCubic } }
        Behavior on border.color { ColorAnimation { duration: 120; easing.type: Easing.OutCubic } }
    }
}
