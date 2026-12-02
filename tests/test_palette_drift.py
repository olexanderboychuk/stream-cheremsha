"""The chrome QML must not invent its own hexes.

Every colour a chrome QML file uses is a `ConnTheme.*` binding, so the value lives in one file.
The exemptions below are **data**, not chrome: viewer-facing widget defaults written as `c(...)`
presets, colour-picker presets the operator picks for their overlays, and demo html strings that
show what a viewer-facing widget renders. They keep raw hexes on purpose, one line per file with
the reason.
"""

from __future__ import annotations

import re
from pathlib import Path

from stream_cheremsha.paths import stream_cheremsha_root
from stream_cheremsha.ui.palette import palette

HEX = re.compile(r"#[0-9a-fA-F]{6}(?![0-9a-fA-F])")
QML_DIR = stream_cheremsha_root() / "qml"

# file name -> raw hexes that are data (viewer-facing output / user-picked colours), not chrome.
ALLOWLIST: dict[str, list[str]] = {
    # Viewer-facing widget style defaults (the `c("...", "key", "color", ...)` presets the operator
    # picks for OBS overlay styling; the app renders them in the browser source, not in the desk).
    "WidgetsView.qml": [
        "#000000",
        "#242424",
        "#111827",
        "#0b0e14",
        "#10141a",
        "#14b8a6",
        "#32c3a6",
        "#ffffff",
        "#e8eaed",
        "#e5e7eb",
        "#f4f4f5",
        "#d9d9d9",
        "#c4b5fd",
        "#ff69b4",
        "#ffd700",
        "#93c5fd",
        "#a78bfa",
        "#fbbf24",
        "#f59e0b",
        "#ef4444",
        "#fef3c7",
        "#00ffff",
    ],
    # The colour picker's own preset swatches: brand hues the operator can pick for their overlays.
    "CheremshaColorPicker.qml": ["#a970ff", "#4c8fd6"],
    # Demo chat preview in the dock editor: a sample of what the viewer-facing widget shows.
    "DocksView.qml": ["#e08585"],
}


def _files() -> list[Path]:
    return sorted(QML_DIR.rglob("*.qml"))


def test_every_chrome_hex_is_a_token():
    allowed = {v.lower() for v in palette().values()}
    offenders = []
    for path in _files():
        if path.name == "ConnTheme.qml":
            continue
        exempt = set(x.lower() for x in ALLOWLIST.get(path.name, []))
        for hex_value in HEX.findall(path.read_text()):
            low = hex_value.lower()
            if low not in allowed and low not in exempt:
                offenders.append((path.name, low))
    assert offenders == [], offenders


def test_the_allowlist_does_not_grow_silently():
    """A new file on the allowlist is a design decision, not a test fix: the count is pinned."""
    assert len(ALLOWLIST) == 3
    assert sum(len(v) for v in ALLOWLIST.values()) <= 26


def test_no_chrome_file_binds_a_literal_surface_hex():
    """The old cold ramp must not survive anywhere in chrome, allowlisted files included."""
    cold = {
        "#141415",
        "#0f0f10",
        "#19191b",
        "#232325",
        "#1a1a1c",
        "#2a2a2c",
        "#3a3a3d",
        "#4a4a4d",
        "#a1a1a6",
        "#85858b",
        "#8f5216",
    }
    for path in _files():
        text = path.read_text().lower()
        for hex_value in cold:
            assert hex_value not in text, f"{path.name}: {hex_value}"


def test_the_platform_hues_reach_the_chrome_files_that_need_them():
    qml = "\n".join(p.read_text() for p in _files())
    for token in ("tkBar", "twBar", "ytBar", "kkBar"):
        assert f"ConnTheme.{token}" in qml, token


def test_chrome_alpha_comes_from_a_token_not_a_raw_triple():
    """A raw `rgba()` triple in chrome is a colour outside the palette: the alpha of a token is
    fine, the triple must be one. Only the `c(...)` presets the operator picks for their
    browser-source widgets write raw colours, so they are exempt."""
    allowed = {tuple(int(v[i : i + 2], 16) for i in (1, 3, 5)) for v in palette().values()}
    rgba = re.compile(r"rgba\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*[\d.]+\s*\)")
    for path in _files():
        if path.name in ALLOWLIST:
            continue
        for match in rgba.findall(path.read_text()):
            triple = tuple(int(v) for v in match)
            assert triple in allowed, f"{path.name}: rgba{triple}"


