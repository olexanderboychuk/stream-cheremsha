"""One-time edit: WidgetsView uses the shared ConnPillButton for its buttons.

The per-view button components duplicated the button language with their own states
(a ring on the primary), which is the drift the primary-button rule kills.
"""

from pathlib import Path

p = Path("src/stream_cheremsha/qml/WidgetsView.qml")
t = p.read_text()

# LayoutCardButton: text + icon + tooltip + primary, all of which ConnPillButton owns.
start = t.index("    component LayoutCardButton: Button {")
end = t.index("    component PillButton: Button {")
new_layout = (
    "    // One button language: the shared ConnPillButton. Primary is the amber fill with\n"
    "    // dark ink and no ring; secondary is the surface step with a hairline.\n"
    "    component LayoutCardButton: ConnPillButton {\n"
    "        id: lcb\n"
    "        property int buttonFontSize: 11\n"
    "        pillFontSize: buttonFontSize\n"
    "        implicitHeight: ConnTheme.compactH\n"
    "        leftPadding: 10\n"
    "        rightPadding: 10\n"
    '        ToolTip.visible: hovered && toolTipText !== ""\n'
    "        ToolTip.text: toolTipText\n"
    "        ToolTip.delay: 450\n"
    "    }\n\n"
)
t = t[:start] + new_layout + t[end:]

# PillButton: identical to ConnPillButton (same property names), so it is just the component.
start = t.index("    component PillButton: Button {")
end = t.index("    component StyledComboBox: ComboBox {")
new_pill = "    component PillButton: ConnPillButton {\n    }\n\n"
t = t[:start] + new_pill + t[end:]

p.write_text(t)
print("ok")
