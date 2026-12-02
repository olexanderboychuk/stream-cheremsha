"""Chart data carries hue; the ink and graphite classes are the rest of the reading.

There is no line chart in the desk: the data elements are the sound waveform bars (the
progress of a sound), the mini progress track, the metric-tile accent stripe and the event dot
in the analytics feed. The rule is the same as everywhere else — a series is a ConnTheme token,
never a literal hex: the main series is `accent`, platform marks are the platform hue,
comparison/reference series are `muted`. Dots are hue on the row, and the frame rings (the
gridline colour) read at `cardEdge`.
"""

from __future__ import annotations

import re

from stream_cheremsha.paths import stream_cheremsha_root
from stream_cheremsha.ui.palette import palette

QML = stream_cheremsha_root() / "qml"
HEX = re.compile(r"#[0-9a-fA-F]{6}")
SERIES_TOKENS = ("accent", "positive", "muted", "ink", "tkBar", "twBar", "ytBar", "kkBar")


def _read(rel):
    return (QML / rel).read_text()


def test_the_event_palette_is_tokens():
    text = _read("components/AnalyticsPanel.qml")
    body = text[text.index("function _kindColor") : text.index("component MetricTile")]
    assert not HEX.search(body), body[:200]
    for token in ("positive", "muted", "accent"):
        assert f"ConnTheme.{token}" in body, token


def test_the_avatar_ramp_is_tokens():
    body = _read("components/AnalyticsPanel.qml")
    body = body[body.index("function _avatarColor") : body.index("function _kindColor")]
    assert not HEX.search(body), body[:200]


def test_waveform_series_is_tokens():
    for rel in ("components/CheremshaSoundRow.qml", "components/CheremshaSoundCard.qml"):
        text = _read(rel)
        start = text.index("delegate: Rectangle {")
        bar = text[start : text.index("Behavior on color", start)]
        assert not HEX.search(bar), (rel, bar[:200])
        assert "ConnTheme.accent" in bar, rel  # the played part is the lamp


def test_the_progress_track_is_tokens():
    text = _read("components/SoundpadNowPlaying.qml")
    start = text.index("mini waveform-progress track")
    track = text[start : text.index("}", text.index("border.color:", start)) + 1]
    assert "ConnTheme.accent" in track and "ConnTheme.cardBase" in track
    assert not HEX.search(track), track[:200]


def test_gridlines_and_frame_rings_are_card_edge():
    text = _read("components/AnalyticsPanel.qml")
    frames = re.findall(
        r"radius: ConnTheme\.cardRadius\s*\n\s*color: \"transparent\"\s*\n"
        r"\s*border\.width: 1\s*\n\s*border\.color: ([^\n]+)",
        text,
    )
    assert frames, "the chart frames vanished"
    for colour in frames:
        assert colour.strip() == "ConnTheme.cardEdge", colour


def test_platform_marks_use_the_platform_hues():
    qml = "\n".join(
        _read(p) for p in ("components/AnalyticsPanel.qml", "components/PlatformCardsPanel.qml")
    )
    for token in ("tkBar", "twBar", "ytBar", "kkBar"):
        assert f"ConnTheme.{token}" in qml, token


def test_no_single_series_legend():
    """A chart that draws one series has no legend: the label is on the series."""
    for rel in ("components/AnalyticsPanel.qml", "components/PlatformCardsPanel.qml"):
        text = _read(rel)
        assert "Legend" not in text, rel


def test_the_token_values_are_the_ones_the_charts_show():
    p = palette()
    assert p["accent"] == "#d9822b"
    assert p["positive"] == "#4cc38a"
    assert p["muted"] == "#8f8c8a"
