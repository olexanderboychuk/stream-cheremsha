"""Status pills: the hue sits on its own dark tint, never a saturated fill with light text.

The audit measured pills with a saturated fill under light text (the live pill was a red
fill) and a 7 px dot in a 22 px pill. The pair rule is: hue text on the tint of that hue,
ring off, height 20-24, radius 6, weight 500. `fillColor` / `textColor` / `pillHeight`
are the test seam on the real component.
"""

from __future__ import annotations

from stream_cheremsha.ui.palette import palette
from tests.qml_fixture import child_by_type

P = palette()
PILL_QML = (
    "import QtQuick\nimport components\nRectangle { color: ConnTheme.base;"
    ' ConnStatusBadge { kind: "%s"; label: "%s" } }'
)


def _badge(qml_fixture, kind: str, label: str = "Live"):
    w = qml_fixture.render(PILL_QML % (kind, label), (180, 40))
    b = child_by_type(w.rootObject(), "ConnStatusBadge")
    assert b is not None, "the badge never completed"
    return b


def test_live_pill_is_amber_on_its_own_tint(qml_fixture):
    b = _badge(qml_fixture, "live")
    assert b.property("fillColor").name().lower() == P["pillLiveBg"]
    assert b.property("textColor").name().lower() == P["accentInk"]
    assert 20 <= b.property("pillHeight") <= 24


def test_connected_pill_is_green_on_its_own_tint(qml_fixture):
    b = _badge(qml_fixture, "connected", "Connected")
    assert b.property("fillColor").name().lower() == P["pillPositiveBg"]
    assert b.property("textColor").name().lower() == P["positive"]


def test_error_pill_is_red_on_its_own_tint(qml_fixture):
    b = _badge(qml_fixture, "error", "Needs attention")
    assert b.property("fillColor").name().lower() == P["pillNegativeBg"]
    assert b.property("textColor").name().lower() == P["negativeOnTint"]


def test_neutral_states_stay_neutral(qml_fixture):
    """State is colour; a pill that means nothing carries no hue."""
    b = _badge(qml_fixture, "disabled", "Disabled")
    assert b.property("fillColor").name().lower() == P["cardBase"]
    assert b.property("textColor").name().lower() == P["muted"]
    b = _badge(qml_fixture, "attention", "Attention")
    assert b.property("fillColor").name().lower() == P["raised"]
    assert b.property("textColor").name().lower() == P["ink2"]


def test_no_pill_is_a_saturated_fill(qml_fixture):
    """A saturated fill under light text is the slop this pass removes."""
    for kind in ("live", "connected", "error"):
        b = _badge(qml_fixture, kind)
        fill = b.property("fillColor").name().lower()
        assert fill not in (P["accent"], P["positive"], P["negative"]), (kind, fill)


def test_the_pill_ring_is_off(qml_fixture):
    b = _badge(qml_fixture, "live")
    assert b.property("ringWidth") == 0


def test_pill_geometry(qml_fixture):
    """Radius 6, dot 8, text 11 weight 500 — the measured family, exposed as properties."""
    b = _badge(qml_fixture, "live")
    assert b.property("pillRadius") == 6
    assert 7 <= b.property("statusPx") <= 10
    assert b.property("fontSize") == 11
