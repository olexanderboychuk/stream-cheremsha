"""The primary button: the amber fill carries it, the ring is off, the glyph is dark ink.

The rule is that a primary control changes fill only: rest `accent`, hover `accentHover`,
press `accentDeep`, no border in any state, scale 0.98. The test seam is the three readonly
properties `ConnPillButton` exposes (`ringWidth`, `fillColor`, `iconInk`), so the rule is
checked on the real component, not on a screenshot.
"""

from __future__ import annotations

from tests.qml_fixture import child_by_type

PRIMARY = (
    "import QtQuick\nimport components\nRectangle { color: ConnTheme.base;"
    ' ConnPillButton { primary: true; text: "Go live"; y: 40 } }'
)
SECONDARY = (
    "import QtQuick\nimport components\nRectangle { color: ConnTheme.base;"
    ' ConnPillButton { text: "Open"; y: 40 } }'
)


def _button(qml_fixture, source):
    w = qml_fixture.render(source, (220, 60))
    btn = child_by_type(w.rootObject(), "ConnPillButton")
    assert btn is not None, "the component never completed"
    return btn


def test_primary_button_has_no_ring(qml_fixture):
    btn = _button(qml_fixture, PRIMARY)
    assert btn.property("ringWidth") == 0
    assert btn.property("fillColor").name().lower() == "#d9822b"
    assert btn.property("iconInk").name().lower() == "#1a1208"


def test_secondary_button_state(qml_fixture):
    btn = _button(qml_fixture, SECONDARY)
    assert btn.property("ringWidth") == 1
    assert btn.property("fillColor").name().lower() == "#262423"
    assert btn.property("iconInk").name().lower() == "#ededed"


def test_primary_glyph_is_the_ink_variant(qml_fixture):
    """A glyph on the amber fill reads as dark ink: the icon source is the `_ink.svg` variant."""
    source = (
        "import QtQuick\nimport components\nRectangle { color: ConnTheme.base;"
        ' ConnPillButton { primary: true; iconName: "web_plus.svg"; text: "Add"; y: 40 } }'
    )
    btn = _button(qml_fixture, source)
    icon = btn.property("iconSource")
    assert "web_plus_ink.svg" in str(icon), icon


AMBER_GLYPHS = (
    "web_plus",
    "web_copy",
    "check",
    "editor_grid",
    "editor_fit",
    "edit",
    "arrow-right",
    "play",
    "stop",
    "plus",
)


def test_the_ink_variants_exist_for_every_amber_glyph():
    """Every icon the primary button can carry has its ink twin: a missing file renders nothing."""
    from stream_cheremsha.paths import stream_cheremsha_root

    icons = stream_cheremsha_root() / "assets" / "icons"
    for name in AMBER_GLYPHS:
        assert (icons / f"{name}.svg").is_file(), name
        assert (icons / f"{name}_ink.svg").is_file(), name


def test_ink_variants_are_the_accent_ink():
    from stream_cheremsha.paths import stream_cheremsha_root

    icons = stream_cheremsha_root() / "assets" / "icons"
    for name in AMBER_GLYPHS:
        text = (icons / f"{name}_ink.svg").read_text()
        assert "#1a1208" in text, name



def test_every_glyph_a_primary_button_carries_has_its_ink_twin():
    """A glyph on the amber fill is drawn from `name_ink.svg`; a missing file renders nothing.

    The set is derived from the sources: any `iconName` inside a `primary: true` block.
    """
    import re

    from stream_cheremsha.paths import stream_cheremsha_root

    qml = stream_cheremsha_root() / "qml"
    icons = stream_cheremsha_root() / "assets" / "icons"
    missing = []
    for path in sorted(qml.rglob("*.qml")):
        lines = path.read_text().split("\n")
        for i, line in enumerate(lines):
            if "primary: true" not in line:
                continue
            window = lines[max(0, i - 9) : i + 10]
            for row in window:
                hit = re.search(r'iconName:\s*"([^"]+\.svg)"', row)
                if hit:
                    twin = icons / hit.group(1).replace(".svg", "_ink.svg")
                    if not twin.exists():
                        missing.append(f"{path.relative_to(qml)}:{i + 1} {hit.group(1)}")
    assert not missing, "\\n".join(missing)

def test_native_primary_button_has_no_ring():
    from stream_cheremsha.ui.app_styles import chrome_qss

    qss = chrome_qss("a", "b", "c", "d")
    rule = qss[qss.index("QPushButton#cheremshaPrimaryButton {") :]
    head = rule[: rule.index("}") + 1]
    assert "border: none" in head, head


CHROME_AMBER_PAINT_ALLOWLIST = {
    # The control language itself owns the amber paint; everything else composes it.
    "components/ConnTheme.qml",
    "components/ConnPillButton.qml",
    "components/CheremshaSwitch.qml",
    "components/CheremshaPlayButton.qml",
}


def test_views_compose_the_button_and_never_redraw_it():
    """No view repaints the amber fill or declares its own `Button` skin.

    The local copies (`component PrimaryButton: Button {...}` with a `contentItem: Row`
    anchored in the background) are what made labels sit off-centre, added a dark edge to
    the amber slab and dropped keyboard focus. Views use `ConnPillButton`; the red
    destructive button (`DangerButton`) is the one named exception.
    """
    import re

    from stream_cheremsha.paths import stream_cheremsha_root

    qml = stream_cheremsha_root() / "qml"
    offenders = []
    for path in sorted(qml.rglob("*.qml")):
        rel = path.relative_to(qml).as_posix()
        if rel in CHROME_AMBER_PAINT_ALLOWLIST:
            continue
        text = path.read_text()
        if "accentBtnPress" in text:
            offenders.append(f"{rel}: paints the amber press itself")
        for name in re.findall(r"component\s+(\w*Button)\s*:\s*Button\s*\{", text):
            if name != "DangerButton":
                offenders.append(f"{rel}: declares {name}")
    assert not offenders, "\n".join(offenders)
