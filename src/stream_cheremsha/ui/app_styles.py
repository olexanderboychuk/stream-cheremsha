"""Shared Qt stylesheets for Cheremsha UI surfaces."""

from __future__ import annotations

from stream_cheremsha.paths import stream_cheremsha_root


def _icon_url(name: str) -> str:
    """Absolute path for a bundled SVG asset (stylesheet ``image: url(...)``)."""
    p = stream_cheremsha_root() / "assets" / "icons" / name
    if not p.is_file():
        return ""
    return str(p.resolve())


def settings_panel_stylesheet() -> str:
    """Dark settings-panel chrome (group boxes, inputs, buttons, scrollbars).

    Used by the main settings tab and modal settings dialogs so they share the
    same visual language: graphite ramp, one amber accent, 8px control radii.
    """
    chevron_url = _icon_url("chevron-down.svg")
    chevron_up_url = _icon_url("chevron-up.svg")
    return (
        "QWidget { background-color: transparent; color: #ededed; }"
        "QDialog#pointsSettingsDialog { background-color: #141415; }"
        "QGroupBox { border: 1px solid #2a2a2c; border-radius: 12px; margin-top: 16px; "
        "padding-top: 10px; padding-bottom: 12px; padding-left: 14px; padding-right: 14px; "
        "font-weight: 500; background-color: rgba(25, 25, 27, 210); }"
        "QGroupBox::title { subcontrol-origin: margin; subcontrol-position: top left; "
        "left: 12px; padding: 1px 8px; color: #a1a1a6; font-size: 12px; "
        "background: rgba(15, 15, 16, 170); border-radius: 6px; }"
        "QScrollArea { border: none; background: transparent; }"
        "QScrollBar:vertical { width: 10px; background: #141415; margin: 4px 2px 4px 0; "
        "border-radius: 5px; border: 1px solid #2a2a2c; }"
        "QScrollBar::handle:vertical { background: #2a2a2c; min-height: 32px; "
        "border-radius: 5px; margin: 2px; }"
        "QScrollBar::handle:vertical:hover { background: #3a3a3d; }"
        "QScrollBar::handle:vertical:pressed { background: #4a4a4d; }"
        "QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0; "
        "border: none; }"
        "QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical { "
        "background: transparent; }"
        "QLabel { color: #a1a1a6; }"
        "QLabel#mutedHint { color: #85858b; font-size: 11px; }"
        "QLabel#formFieldLabel { color: #a1a1a6; }"
        # Fields: one rule — #1a1a1c fill, hairline, focus ring #85858b (never amber).
        "QLineEdit, QComboBox, QSpinBox {"
        " background: #1a1a1c; color: #ededed; border: 1px solid #2a2a2c; "
        "border-radius: 6px; padding: 8px 10px; min-height: 36px; }"
        "QLineEdit:hover, QComboBox:hover, QSpinBox:hover { border-color: #3a3a3d; }"
        "QLineEdit:focus, QComboBox:focus, QSpinBox:focus { border: 1px solid #85858b; }"
        "QSpinBox { padding-right: 28px; }"
        "QSpinBox::up-button, QSpinBox::down-button {"
        " subcontrol-origin: border; width: 26px; border-left: 1px solid #2a2a2c; "
        "background: #232325; }"
        "QSpinBox::up-button { subcontrol-position: top right; border-top-right-radius: 5px; }"
        "QSpinBox::down-button { subcontrol-position: bottom right; "
        "border-bottom-right-radius: 5px; }"
        "QSpinBox::up-button:hover, QSpinBox::down-button:hover { background: #2a2a2c; "
        "border-color: #3a3a3d; }"
        "QSpinBox::up-button:pressed, QSpinBox::down-button:pressed { background: #19191b; "
        "border-color: #3a3a3d; }"
        # Chevron family for every native indicator, vertically centered in the column.
        'QSpinBox::up-arrow { image: url("' + chevron_up_url + '"); width: 14px; height: 14px; '
        "subcontrol-position: center; }"
        'QSpinBox::down-arrow { image: url("' + chevron_url + '"); width: 14px; height: 14px; '
        "subcontrol-position: center; }"
        "QComboBox::drop-down { border: none; width: 26px; }"
        'QComboBox::down-arrow { image: url("' + chevron_url + '"); width: 14px; height: 14px; '
        "subcontrol-position: center right; subcontrol-origin: padding; }"
        # One button rule: #232325 fill + #2a2a2c hairline + #ededed ink.
        "QPushButton { background-color: #232325; color: #ededed; "
        "border: 1px solid #2a2a2c; border-radius: 8px; padding: 8px 12px; min-height: 36px; }"
        "QPushButton:hover { background-color: #2a2a2c; border-color: #3a3a3d; }"
        "QPushButton:pressed { background-color: #19191b; border-color: #3a3a3d; }"
        "QPushButton:disabled { background-color: #232325; border-color: #2a2a2c; "
        "color: #85858b; }"
        "QPushButton:focus { outline: none; border: 1px solid #85858b; }"
        # The one accent: amber fill, dark ink, hairline #8f5216; hover is a surface
        # step (#c97a24), never a brighter amber.
        "QPushButton#primaryButton {"
        " background-color: #d9822b; border: 1px solid #8f5216; color: #1a1208; }"
        "QPushButton#primaryButton:hover {"
        " background-color: #c97a24; border-color: #8f5216; }"
        "QPushButton#primaryButton:pressed {"
        " background-color: #b8681f; border-color: #8f5216; color: #1a1208; }"
        "QPushButton#primaryButton:disabled { background-color: #232325; "
        "border-color: #2a2a2c; color: #85858b; }"
    )
