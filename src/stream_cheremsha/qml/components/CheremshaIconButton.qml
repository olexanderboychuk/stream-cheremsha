import QtQuick
import QtQuick.Controls

/*
Icon-only button of the same language as ConnPillButton: the surface steps under it
(`btnHover` / `btnPress`), the 6 px radius, the hairline that appears on hover, focus
and the selected state, the 100 ms press, and `focusRing` for the keyboard.

Quiet by design: no frame at rest, so a toolbar of them reads as glyphs, not as tiles.
`danger` puts the negative hairline on it; `active` is the selected state.
*/
Button {
    id: iconBtn

    property string iconName: ""
    property url iconSource: iconName ? Qt.resolvedUrl("../../assets/icons/" + iconName) : ""
    property int buttonSize: 32
    property int iconPx: 15
    property bool active: false
    property bool danger: false
    property string toolTipText: ""

    hoverEnabled: true
    focusPolicy: Qt.TabFocus
    padding: 0
    implicitWidth: buttonSize
    implicitHeight: buttonSize
    scale: pressed ? ConnTheme.pressScale : 1.0
    Behavior on scale { NumberAnimation { duration: 100; easing.type: Easing.OutCubic } }

    // The Control places the contentItem; anchoring the glyph to `parent` (the Control)
    // fights that, so it centers inside a filler.
    contentItem: Item {
        implicitWidth: iconBtn.iconPx
        implicitHeight: iconBtn.iconPx
        Image {
            source: iconBtn.iconSource
            width: iconBtn.iconPx
            height: iconBtn.iconPx
            anchors.centerIn: parent
            fillMode: Image.PreserveAspectFit
            opacity: !iconBtn.enabled ? 0.4 : (iconBtn.active || iconBtn.hovered || iconBtn.visualFocus) ? 1.0 : 0.75
            Behavior on opacity { NumberAnimation { duration: 100; easing.type: Easing.OutCubic } }
        }
    }

    background: Rectangle {
        radius: ConnTheme.buttonRadius
        color: !iconBtn.enabled ? ConnTheme.raised
            : iconBtn.pressed ? ConnTheme.btnPress
            : (iconBtn.active || iconBtn.hovered ? ConnTheme.btnHover : "transparent")
        border.width: (iconBtn.active || iconBtn.hovered || iconBtn.visualFocus) ? 1 : 0
        border.color: iconBtn.danger && (iconBtn.hovered || iconBtn.pressed) ? ConnTheme.negative
            : iconBtn.visualFocus ? ConnTheme.focusRing
            : iconBtn.active ? ConnTheme.cardTop : ConnTheme.btnEdgeHover
        Behavior on color { ColorAnimation { duration: 120; easing.type: Easing.OutCubic } }
        Behavior on border.color { ColorAnimation { duration: 120; easing.type: Easing.OutCubic } }
    }

    ToolTip.visible: hovered && toolTipText !== ""
    ToolTip.text: toolTipText
    ToolTip.delay: 450
}
