"""One accent per screen: the Actions view has a single amber CTA, the save is quiet.

The audit measured three amber buttons on one Actions screen (`Add rule`, `Add first action`,
`Save changes`). Amber marks the affirmative action of the screen, so the library toolbar and
the save confirmation go back to the secondary surface: fill step + hairline, no accent. The
components are local to `ActionsView.qml`, so the seam is the component definition text.
"""

from __future__ import annotations

from stream_cheremsha.paths import stream_cheremsha_root

ACTIONS = stream_cheremsha_root() / "qml" / "ActionsView.qml"
LINES = ACTIONS.read_text().split("\n")


def _component(name: str) -> str:
    """The text of `component <name>: ...` up to the next component at the same indent."""
    start = next(i for i, line in enumerate(LINES) if line.startswith(f"    component {name}"))
    end = next(
        i
        for i, line in enumerate(LINES[start + 1 :], start + 1)
        if line.startswith("    component ")
    )
    return "\n".join(LINES[start:end])


def _site(loc_key: str) -> str:
    """The 4 lines around a button that carries a localization key."""
    i = next(i for i, line in enumerate(LINES) if loc_key in line)
    return "\n".join(LINES[i - 3 : i + 2])


def test_add_rule_and_save_are_secondary():
    for key in ("actions.add_rule", "actions.save_changes"):
        assert "CheremshaSecondaryButton {" in _site(key), key


def test_the_amber_ctas_are_the_action_adders():
    for key in ("actions.then_empty_cta", "actions.add_action_short"):
        assert "CheremshaPrimaryButton {" in _site(key), key


def test_primary_component_is_fill_only():
    comp = _component("CheremshaPrimaryButton")
    assert "border.width: 0" in comp
    assert "ConnTheme.accent" in comp  # the amber fill is the whole feedback


def test_secondary_component_is_the_surface_step():
    comp = _component("CheremshaSecondaryButton")
    assert "radius: ConnTheme.buttonRadius" in comp
    assert "ConnTheme.accent" not in comp
    assert "scale: pressed ? ConnTheme.pressScale : 1.0" in comp
    assert "0.98" not in comp, "the press compresses by the token, not by a literal"
