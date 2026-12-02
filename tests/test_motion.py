"""Every transition in the desk sits in one band: 100-200 ms, `OutCubic`, feedback only.

Motion is the sound of a state change: colour, opacity, scale, the knob's slide. Nothing
animates when a page opens (no entrance), nothing animates forever, and the press is one
token (`ConnTheme.pressScale`) so every control compresses by the same amount. The native
switch's slide is in the band too: the two switches are one control.

The play button's loading spinner is the one exception the rule allows: 900 ms Linear is a
loader, not a transition — banding it would spin the loader at a strobe rate. It runs only
while audio is being resolved, never on load, and it never loops as a `Behavior`.
"""

from __future__ import annotations

import re

from stream_cheremsha.paths import stream_cheremsha_root
from stream_cheremsha.ui.cheremsha_switch import _SLIDE_MS
from stream_cheremsha.ui.palette import palette, reals
from tests.qml_fixture import child_by_type

QML = stream_cheremsha_root() / "qml"
BAND = (100, 200)

# The controls the band governs: the interactive surfaces the operator touches.
BAND_FILES = (
    "components/ConnPillButton.qml",
    "components/CheremshaSwitch.qml",
    "components/CheremshaKeycap.qml",
    "components/CheremshaPlayButton.qml",
    "components/ConnLinkButton.qml",
    "components/CollapseHandle.qml",
    "components/ConnStatusBadge.qml",
)

BEHAVIOR = re.compile(r"Behavior on (\w+) \{ (\w+) \{([^}]*)\} \}")


def _read(rel):
    return (QML / rel).read_text()


def test_every_transition_is_in_the_band_and_out_cubic():
    for rel in BAND_FILES:
        text = _read(rel)
        blocks = BEHAVIOR.findall(text)
        assert blocks, (rel, "no feedback motion at all")
        for prop, anim, body in blocks:
            ms = int(re.search(r"duration: (\d+)", body).group(1))
            assert BAND[0] <= ms <= BAND[1], (rel, prop, anim, ms)
            assert "Easing.OutCubic" in body, (rel, prop, anim, ms)


def test_the_press_is_one_token_across_the_controls():
    for rel in BAND_FILES:
        text = _read(rel)
        for scale in re.findall(r"scale: [^\n]+", text):
            assert "ConnTheme.pressScale" in scale, (rel, scale)
            assert not re.search(r"0\.\d", scale), (rel, scale)


def test_nothing_animates_when_a_page_opens():
    for rel in BAND_FILES:
        text = _read(rel)
        assert "Component.onCompleted" not in re.sub(r"//.*", "", text), (
            rel,
            "motion at load is decoration",
        )
        for _prop, anim, body in BEHAVIOR.findall(text):
            assert "Infinite" not in body, (rel, anim)
            assert "running: true" not in body, (rel, anim)


def test_the_badge_animates_its_state_change():
    """The pill has no motion today: the state has to arrive in the band."""
    text = _read("components/ConnStatusBadge.qml")
    blocks = BEHAVIOR.findall(text)
    assert len(blocks) >= 3, blocks
    props = {prop for prop, _anim, _body in blocks}
    assert {"color", "border.color"} <= props or "color" in props, props


def test_the_chevron_turns_with_the_toggle():
    text = _read("components/CollapseHandle.qml")
    assert "Rotation" in text and "Behavior on angle" in text
    angle = re.search(r"angle: [^\n]+", text).group(0)
    assert "collapsed" in angle, angle


def test_the_two_switches_slide_on_the_same_beat():
    """Native `_SLIDE_MS` is in the band, and the QML knob matches it exactly."""
    assert BAND[0] <= _SLIDE_MS <= BAND[1]
    qml = _read("components/CheremshaSwitch.qml")
    knob = re.search(r"Behavior on x \{ NumberAnimation \{ ([^}]*)\} \}", qml)
    assert knob, qml
    assert f"duration: {_SLIDE_MS}" in knob.group(1), knob.group(1)


def test_the_band_is_a_token_the_theme_publishes():
    assert reals()["pressScale"] == 0.98, "the press token is the only press scale"


HANDLE_SRC = (
    "import QtQuick\nimport components\nRectangle { color: ConnTheme.base;"
    " CollapseHandle { id: h; x: 4; y: 4; collapsed: %s } }"
)


def _chevron_direction(w):
    """`>` has more bright pixels in its leftmost columns (the two arm ends), `<` in its rightmost.

    The chevron rest opacity is 0.65, so the stroke reads ~93 on the dark handle: the
    threshold is above the fill, below the stroke.
    """
    img = w.grab().toImage()
    counts = {}
    for x in range(8, 32):
        n = sum(1 for y in range(8, 32) if img.pixelColor(x, y).red() > 70)
        if n:
            counts[x] = n
    xs = sorted(counts)
    assert len(xs) >= 4, "the chevron never rendered"
    left = sum(counts[x] for x in xs[:3])
    right = sum(counts[x] for x in xs[-3:])
    return "right" if left > right else "left"


def test_the_chevron_points_at_the_action_the_toggle_performs(qml_fixture):
    """Expanded: the handle points at the collapse; collapsed: it points at the expand.

    The rotation has to keep the old words, so the motion is feedback and not a new language.
    """
    expanded = qml_fixture.render(HANDLE_SRC % "false", (40, 40))
    collapsed = qml_fixture.render(HANDLE_SRC % "true", (40, 40))
    assert _chevron_direction(expanded) == "left", "an expanded panel must show the collapse"
    assert _chevron_direction(collapsed) == "right", "a collapsed panel must show the expand"


def test_the_pill_settles_on_the_new_state(qml_fixture):
    """A platform connecting moves the pill to the connected pair, ring off, in the band.

    The pill's painted colour is animated, so the test reads the component's own seam
    (`fillColor` / `textColor`): the value the transition drives toward.
    """
    w = qml_fixture.render(
        "import QtQuick\nimport components\nRectangle { color: ConnTheme.base;"
        ' ConnStatusBadge { kind: "disabled" } }',
        (180, 30),
    )
    badge = child_by_type(w.rootObject(), "ConnStatusBadge")
    assert badge is not None, "the badge never completed"
    badge.setProperty("kind", "connected")
    qml_fixture._pump(400)  # past the band: the state has arrived
    p = palette()
    assert badge.property("fillColor").name().lower() == p["pillPositiveBg"]
    assert badge.property("textColor").name().lower() == p["positive"]
    assert badge.property("ringWidth") == 0
