"""Surfaces read apart by tone: the radius family is {5,6,8,12}, nothing above 12.

The audit measured radii 10, 13, 14, 15, 16 across the desk — five radius vocabularies in one
window. The family is keycap 5, control 6, card 8, panel 12, and the inner radius of a nested
surface is outer minus padding. Files that draw true circles (radius = size/2: swatches,
avatars, the switch knob, the font-preview rings) are allowlisted by file.
"""

from __future__ import annotations

import re

from stream_cheremsha.paths import stream_cheremsha_root

QML = stream_cheremsha_root() / "qml"
LITERAL = re.compile(r"radius:\s*([0-9]+(?:\.[0-9]+)?)\s*$")
FAMILY = {5, 6, 8, 12}
# Radius = size/2 geometry (swatches, avatars, knob, preview rings): circles, not surfaces.
CIRCLE_FILES = {
    "CheremshaSwitch.qml",
    "CheremshaColorPicker.qml",
    "CheremshaFontPicker.qml",
    "AnalyticsPanel.qml",
}


def _radii(path):
    for line in path.read_text().split("\n"):
        m = LITERAL.search(line.strip())
        if m:
            yield float(m.group(1))


def test_no_radius_above_the_family():
    for path in sorted(QML.rglob("*.qml")):
        if path.name in CIRCLE_FILES:
            continue
        for r in _radii(path):
            if r >= 5:
                assert int(r) in FAMILY, (path.name, r)


def test_small_marks_stay_small():
    """Dots and keycap marks are below the surface family; nothing sits between 8 and 12."""
    for path in sorted(QML.rglob("*.qml")):
        if path.name in CIRCLE_FILES:
            continue
        for r in _radii(path):
            assert not (8 < r < 12), (path.name, r)
            assert not (12 < r < 14), (path.name, r)


def test_the_family_is_exposed_as_tokens():
    from stream_cheremsha.ui.palette import metrics

    m = metrics()
    assert m["keycapRadius"] == 5
    assert m["buttonRadius"] == 6
    assert m["cardRadius"] == 8
    assert m["panelRadius"] == 12


def _rectangle_blocks(text: str):
    """The `Rectangle { ... }` blocks of the file, matched by brace depth."""
    blocks = []
    for m in re.finditer(r"Rectangle\s*\{", text):
        j = m.end()
        depth = 1
        while j < len(text) and depth:
            c = text[j]
            if c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
            j += 1
        blocks.append(text[m.start() : j])
    return blocks


def _own_lines(block: str):
    """Only the properties of the rectangle itself, not its children."""
    depth = 0
    containers = ("//", "Image", "Text", "Row", "Column", "MouseArea", "RowLayout", "ColumnLayout")
    for line in block.split("\n"):
        stripped = line.strip()
        if depth == 1 and stripped and not stripped.startswith(containers):
            yield stripped
        depth += line.count("{") - line.count("}")


def test_no_surface_has_both_a_tone_step_and_a_hairline():
    """Cards, sections and panels read apart by tone; the outline stays on controls.

    The rule is checked on the components that own the surfaces: a rectangle painted with a
    tone step (`cardBase` / `raised` / `base`) sits on a panel behind it, so a hairline on
    the same rectangle is decoration. Controls (buttons, fields) keep their ring.
    """
    surfaces = [
        "components/CheremshaServiceCard.qml",
        "components/CheremshaSourceCard.qml",
        "components/CheremshaWidgetRow.qml",
        "components/BpSection.qml",
        "components/CollapseHandle.qml",
        "components/SoundpadEmptyState.qml",
    ]
    for rel in surfaces:
        text = (QML / rel).read_text()
        for block in _rectangle_blocks(text):
            # `background: Rectangle {` is the control seam: a button ring marks
            # interactivity and stays. A plain rectangle painted as a surface does not.
            head = text[max(0, text.index(block) - 12) : text.index(block)]
            if head.rstrip().endswith("background:"):
                continue
            own = list(_own_lines(block))
            painted = any("color:" in line and "ConnTheme.cardBase" in line for line in own)
            ringed = any(re.match(r"border\.width:\s*1", line) for line in own)
            assert not (painted and ringed), (rel, "\n".join(own)[:200])
