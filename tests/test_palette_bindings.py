"""Chrome colours are bindings, not values that happen to match.

A hex equal to a token passes `test_palette_drift.py` (its value is in the palette) but it still
freezes the token: when the ramp moves, the literal stays. In the files below a raw hex that
equals a palette value is allowed only inside a `// data:start` .. `// data:end` region — the
places where the colour is data the operator picks (category tags, viewer-facing defaults), each
region saying what it is.
"""

from __future__ import annotations

import re

from stream_cheremsha.paths import stream_cheremsha_root
from stream_cheremsha.ui.palette import palette

QML = stream_cheremsha_root() / "qml"
HEX = re.compile(r"#([0-9a-fA-F]{6})(?![0-9a-fA-F])")
START, END = "// data:start", "// data:end"

# The chrome that must bind every colour.
BINDING_FILES = (
    "components/PlatformCardsPanel.qml",
    "components/CheremshaSourceCard.qml",
    "components/CheremshaServiceCard.qml",
    "components/CheremshaSoundCard.qml",
    "components/CheremshaSoundRow.qml",
    "components/CheremshaModal.qml",
    "components/ConnStatusBadge.qml",
    "components/ConnPillButton.qml",
    "components/CheremshaKeycap.qml",
    "components/AnalyticsPanel.qml",
    "ConnectionsView.qml",
    "DonationsView.qml",
    "SplashScreen.qml",
    "ActionsView.qml",
    "SoundpadView.qml",
)


def _data_lines(text: str) -> set[int]:
    """The line numbers inside a `// data:start` .. `// data:end` region."""
    inside, allowed = False, set()
    for i, line in enumerate(text.splitlines(), start=1):
        if START in line:
            inside = True
        if inside:
            allowed.add(i)
        if END in line:
            inside = False
    return allowed


def test_chrome_binds_its_colours():
    values = {v.lower() for v in palette().values()}
    offenders = []
    for rel in BINDING_FILES:
        text = (QML / rel).read_text()
        allowed = _data_lines(text)
        for n, line in enumerate(text.splitlines(), start=1):
            for h in HEX.findall(line):
                if f"#{h.lower()}" in values and n not in allowed:
                    offenders.append((rel, n, h, line.strip()[:70]))
    assert not offenders, offenders


def test_the_data_regions_say_what_they_are():
    """A `data:start` marker names the data it exempts; an empty marker is a hole in the rule."""
    for rel in BINDING_FILES:
        text = (QML / rel).read_text()
        for line in text.splitlines():
            if START in line:
                assert line.split(START)[1].strip().startswith((" ", ":", "-")), (rel, line)
                assert len(line.split(START)[1].strip()) > 3, (rel, line)


def test_the_positive_status_binds_the_token():
    """The live/connected status is the semantic green, written as a binding, not `#4cc38a`."""
    text = (QML / "components/PlatformCardsPanel.qml").read_text()
    assert "#4cc38a" not in text
    assert "ConnTheme.positive" in text
