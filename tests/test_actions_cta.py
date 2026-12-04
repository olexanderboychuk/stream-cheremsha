"""One accent per screen: the Actions view has a single amber CTA, the save is quiet.

The audit measured three amber buttons on one Actions screen (`Add rule`, `Add first action`,
`Save changes`). Amber marks the affirmative action of the screen, so the library toolbar and
the save confirmation go back to the secondary surface: fill step + hairline, no accent. The
buttons are the shared `ConnPillButton`, so the seam is which call site passes `primary: true`;
the fill-only / surface-step behaviour of the control itself is gated in `test_primary_button.py`.
"""

from __future__ import annotations

from stream_cheremsha.paths import stream_cheremsha_root

ACTIONS = stream_cheremsha_root() / "qml" / "ActionsView.qml"
LINES = ACTIONS.read_text().split("\n")

SECONDARY_KEYS = ("actions.add_rule", "actions.save_changes")
PRIMARY_KEYS = ("actions.then_empty_cta", "actions.add_action_short")


def _site(loc_key: str) -> str:
    """The block of a button that carries a localization key."""
    i = next(i for i, line in enumerate(LINES) if loc_key in line)
    return "\n".join(LINES[i - 9 : i + 4])


def test_add_rule_and_save_are_secondary():
    for key in SECONDARY_KEYS:
        site = _site(key)
        assert "ConnPillButton {" in site, key
        assert "primary: true" not in site, key


def test_the_amber_ctas_are_the_action_adders():
    for key in PRIMARY_KEYS:
        site = _site(key)
        assert "ConnPillButton {" in site, key
        assert "primary: true" in site, key


def test_the_view_composes_the_shared_control():
    """No local skin left in the view: the amber paint belongs to `ConnPillButton`."""
    text = ACTIONS.read_text()
    assert "accentBtnPress" not in text
    for name in ("CheremshaPrimaryButton", "CheremshaSecondaryButton", "CheremshaIconButton"):
        assert f"component {name}" not in text, name
