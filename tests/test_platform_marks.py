"""The platform mark is the thing it represents: each chrome mark carries its own hue.

The four `platform_*.svg` icons in `assets/icons/` are the marks the desk uses (footer,
platform cards, analytics panels, widget badges, the chat row icons). Their fill is a
ConnTheme token value, so the identity reads without a second palette. The saturated brand
copies in `assets/` are the operator's overlay art and stay untouched.
"""

from __future__ import annotations

import re

from stream_cheremsha.paths import stream_cheremsha_root
from stream_cheremsha.ui.palette import palette

HEX = re.compile(r"#[0-9a-fA-F]{6}(?![0-9a-fA-F])")
ROOT = stream_cheremsha_root()

# chrome mark file -> the token its fill must be
CHROME_MARKS = {
    "platform_twitch.svg": "twBar",
    "platform_youtube.svg": "ytBar",
    "platform_tiktok.svg": "tkBar",
    "platform_kick.svg": "kkBar",
}

# The saturated brand copies: overlay/browser-source art, not app chrome.
BRAND_ASSETS = {
    "twitch.svg": ["#a970ff"],
    "youtube.svg": ["#ff0000"],
    "tiktok.svg": ["#00f2ea", "#ff004f"],
    "kick.svg": ["#53fc18"],
}

# file -> the identity tokens it must bind, with the minimum count per token
IDENTITY_BINDS = {
    "components/PlatformCardsPanel.qml": {"twBar": 2, "ytBar": 2, "tkBar": 2, "kkBar": 2},
    "components/AnalyticsPanel.qml": {"twBar": 1, "ytBar": 1, "tkBar": 2, "kkBar": 1},
    "WidgetsView.qml": {"twBar": 2, "ytBar": 2, "tkBar": 2, "kkBar": 2},
}


# The colour picker's preset swatches: hues the operator picks for their own overlays. Data,
# not chrome, so the picker keeps the brand hues it shows.
CHROME_EXEMPT = {"CheremshaColorPicker.qml"}


def test_chrome_marks_use_their_own_hue():
    p = palette()
    for name, token in CHROME_MARKS.items():
        text = (ROOT / "assets" / "icons" / name).read_text()
        fills = {h.lower() for h in HEX.findall(text)}
        assert fills == {p[token]}, (name, sorted(fills))


def test_brand_assets_keep_their_saturated_fills():
    for name, fills in BRAND_ASSETS.items():
        text = (ROOT / "assets" / name).read_text().lower()
        for fill in fills:
            assert fill in text, (name, fill)


def test_no_saturated_brand_hex_in_chrome():
    brand = [h for fills in BRAND_ASSETS.values() for h in fills]
    for path in sorted((ROOT / "qml").rglob("*.qml")):
        if path.name in CHROME_EXEMPT:
            continue
        text = path.read_text().lower()
        for fill in brand:
            assert fill not in text, (path.name, fill)


def test_identity_sites_bind_the_tokens():
    for rel, counts in IDENTITY_BINDS.items():
        text = (ROOT / "qml" / rel).read_text()
        for token, minimum in counts.items():
            assert text.count(f"ConnTheme.{token}") >= minimum, (rel, token)


def test_platform_tiles_use_the_tint_tokens():
    """A tile that IS a platform is the hue at 12% over raised: the literal that renders."""
    qml = "\n".join(p.read_text() for p in sorted((ROOT / "qml").rglob("*.qml")))
    for token in ("tkTint", "twTint", "ytTint", "kkTint"):
        assert f"ConnTheme.{token}" in qml, token
        assert token in palette(), token


def test_the_footer_marks_are_the_same_files_as_the_cards():
    """One SVG per platform: the footer, the cards, the badges and the chat rows share it."""
    icons = ROOT / "assets" / "icons"
    for name in CHROME_MARKS:
        assert (icons / name).is_file()
    qml = "\n".join(p.read_text() for p in sorted((ROOT / "qml").rglob("*.qml")))
    for name in CHROME_MARKS:
        assert f"icons/{name}" in qml, name
