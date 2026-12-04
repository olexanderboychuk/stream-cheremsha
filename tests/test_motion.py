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

# The band governs the rest of the chrome too: the views and panels the operator touches carry
# their own `Behavior`s, and a 60 ms hover reads as a snap while a 260 ms border fade reads as
# lag. Same rule, same curve, same press token as the shared controls.
CHROME_BAND_FILES = (
    "WidgetsView.qml",
    "SoundpadView.qml",
    "ActionsView.qml",
    "ConnectionsView.qml",
    "SplashScreen.qml",
    "components/CheremshaModal.qml",
    "components/CheremshaCategoryChip.qml",
    "components/CheremshaSoundCard.qml",
    "components/CheremshaSoundRow.qml",
    "components/SoundpadLibraryPanel.qml",
    "components/PlatformCardsPanel.qml",
)

# Not chrome feedback, so the band does not govern them. Each is named with the reason, and the
# test fails for any out-of-band duration that is not on this list.
NON_FEEDBACK = {
    (
        "components/CheremshaPlayButton.qml",
        900,
    ): "loader: spins while audio resolves, banding it strobes",
    (
        "components/SoundpadLibraryPanel.qml",
        900,
    ): "loader: the retry spinner while a track resolves",
    ("WidgetsView.qml", 250): "camera: the layout canvas pan/zoom easing, not a control transition",
}
# Beats inside a flash sequence (a state-change pulse) are timing, not a transition duration.
FLASH_BEATS = {
    ("components/CheremshaSoundCard.qml", 220),
    ("components/CheremshaSoundRow.qml", 220),
}

# Layout properties do not animate: width/height animation reflows every frame and stutters. Three
# structural exceptions exist, each named here and commented at the site, and each at the top of
# the band: the platform pane collapse (the split has to move), a collapsed service card in a
# column (its siblings have to move), and the drag insertion line (an overlay that reflows nothing).
LAYOUT_ANIMATION_EXCEPTIONS = {
    ("ConnectionsView.qml", "_animW"),
    ("components/PlatformCardsPanel.qml", "Layout.preferredHeight"),
    ("ActionsView.qml", "width"),
}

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


def test_the_views_keep_the_same_band_as_the_controls():
    """Hover, focus, press and selection all arrive in 100-200 ms; anything slower is a named
    loader or the canvas camera, and a flash beat is timing inside a sequence."""
    for rel in CHROME_BAND_FILES:
        text = _read(rel)
        assert "Behavior on" in text, (rel, "no feedback motion at all")
        for ms in (int(m) for m in re.findall(r"duration:\s*(\d+)", text)):
            if (rel, ms) in FLASH_BEATS or (rel, ms) in NON_FEEDBACK:
                continue
            assert BAND[0] <= ms <= BAND[1], (rel, ms, "outside the feedback band")


def test_the_named_exceptions_are_still_there():
    """An exception list rots silently if the animation it names is gone: assert each one exists."""
    for (rel, ms), why in NON_FEEDBACK.items():
        assert why, rel
        assert f"duration: {ms}" in _read(rel) or f"duration:{ms}" in _read(rel), (rel, ms)


def test_the_views_use_one_curve_outside_the_loaders():
    """`OutCubic` everywhere; the loaders are the only `Linear` animations in the chrome."""
    for rel in CHROME_BAND_FILES:
        text = _read(rel)
        for anim in re.findall(r"(?:Behavior on \w+ \{ )?\w*Animation \{([^}]*)\}", text):
            if "duration: 900" in anim:
                continue
            assert "Easing.Linear" not in anim, (rel, anim)


def test_the_views_press_with_the_one_token():
    for rel in CHROME_BAND_FILES:
        for scale in re.findall(r"scale:\s*([^\n]+)", _read(rel)):
            if "pressed" in scale or "pressMa" in scale:
                assert "ConnTheme.pressScale" in scale, (rel, scale)
                assert not re.search(r"0\.\d", scale), (rel, scale)


def test_layout_properties_do_not_animate():
    """A `Behavior on width/height/Layout.preferredHeight` reflows every frame; only the named
    structural exceptions (a pane collapse, a collapsed card in a column) may animate layout."""
    for rel in CHROME_BAND_FILES:
        text = _read(rel)
        layout = r"Behavior on (width|height|preferredHeight|Layout\.preferredHeight) \{"
        for prop in re.findall(layout, text):
            assert (rel, prop) in LAYOUT_ANIMATION_EXCEPTIONS, (rel, prop)
        # The pane collapse animates `_animW`, a property that feeds `Layout.preferredWidth`.
        for prop in re.findall(r"Behavior on (\w*[aA]nim\w*) \{", text):
            assert (rel, prop) in LAYOUT_ANIMATION_EXCEPTIONS, (rel, prop)


def test_the_drag_animation_is_in_the_band():
    """`ActionsView` drives its drag motion from one property; it has to sit in the band."""
    text = _read("ActionsView.qml")
    ms = int(re.search(r"dndAnimationDuration:\s*reducedMotion \? 0 : (\d+)", text).group(1))
    assert BAND[0] <= ms <= BAND[1], ms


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
