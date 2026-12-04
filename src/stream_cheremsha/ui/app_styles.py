"""Shared Qt stylesheets for Cheremsha UI surfaces.

Every colour here comes from `ui/palette.py` (the parsed `qml/components/ConnTheme.qml`), so the
native widgets and the QML views cannot drift to two palettes. The rule is gated by
`tests/test_palette.py`. Radii follow the token family: panels 12, cards 8, controls 6.
"""

from __future__ import annotations

from PySide6.QtGui import QColor, QPalette

from stream_cheremsha.paths import stream_cheremsha_root
from stream_cheremsha.ui.palette import metrics, palette, qss_font_family, rgba

P = palette()
METRICS = metrics()
INK = P["ink"]
INK2 = P["ink2"]
MUTED = P["muted"]
BASE = P["base"]
SIDEBAR = P["sidebar"]
CARD = P["cardBase"]
RAISED = P["raised"]
FIELD = P["fieldBg"]
EDGE = P["cardEdge"]
TOP = P["cardTop"]
FOCUS = P["focusRing"]
ACCENT = P["accent"]
ACCENT_HOVER = P["accentHover"]
ACCENT_PRESS = P["accentDeep"]
ACCENT_FG = P["accentFg"]
POSITIVE = P["positive"]
NEGATIVE = P["negative"]

# The bundled face is registered at startup; DejaVu is the fallback on a machine without it.
UI_FONT_STACK = qss_font_family("uiFont")
MONO_FONT_STACK = qss_font_family("monoFont")


def _icon_url(name: str) -> str:
    """Absolute path for a bundled SVG asset (stylesheet ``image: url(...)``)."""
    p = stream_cheremsha_root() / "assets" / "icons" / name
    if not p.is_file():
        return ""
    return str(p.resolve())


def settings_panel_stylesheet() -> str:
    """Dark settings-panel chrome (group boxes, inputs, buttons, scrollbars).

    Used by the main settings tab and modal settings dialogs so they share the same visual
    language: the warm graphite ramp, one amber accent, radius 12 panels / 6 controls.
    """
    chevron_url = _icon_url("chevron-down.svg")
    chevron_up_url = _icon_url("chevron-up.svg")
    check_url = _icon_url("check.svg")
    dot_url = _icon_url("radio_dot.svg")
    return (
        f"QWidget {{ background-color: transparent; color: {INK}; }}"
        f"QDialog#pointsSettingsDialog {{ background-color: {BASE}; }}"
        f"QGroupBox {{ border: 1px solid {EDGE}; border-radius: 12px; margin-top: 16px; "
        f"padding-top: 10px; padding-bottom: 12px; padding-left: 14px; padding-right: 14px; "
        f"font-weight: 500; background-color: {rgba('cardBase', 210)}; }}"
        f"QGroupBox::title {{ subcontrol-origin: margin; subcontrol-position: top left; "
        f"left: 12px; padding: 1px 8px; color: {INK2}; font-size: 12px; "
        f"background: {rgba('sidebar', 170)}; border-radius: 6px; }}"
        "QScrollArea { border: none; background: transparent; }"
        "QAbstractScrollArea::corner { background: transparent; border: none; }"
        f"QScrollBar:vertical {{ width: 10px; background: {BASE}; margin: 4px 2px 4px 0; "
        f"border-radius: 5px; border: 1px solid {EDGE}; }}"
        f"QScrollBar::handle:vertical {{ background: {EDGE}; min-height: 32px; "
        f"border-radius: 5px; margin: 2px; }}"
        f"QScrollBar::handle:vertical:hover {{ background: {TOP}; }}"
        f"QScrollBar::handle:vertical:pressed {{ background: {TOP}; }}"
        "QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0; "
        "border: none; }"
        "QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical { "
        "background: transparent; }"
        f"QLabel {{ color: {INK2}; }}"
        f"QLabel#mutedHint {{ color: {MUTED}; font-size: 11px; }}"
        f"QLabel#formFieldLabel {{ color: {INK2}; }}"
        # Fields: one rule — field fill, hairline, focus ring (never amber).
        f"QLineEdit, QComboBox, QSpinBox {{ background: {FIELD}; color: {INK}; "
        f"border: 1px solid {EDGE}; border-radius: 6px; padding: 8px 10px; min-height: 34px; "
        f"selection-background-color: {rgba('accent', 0.38)}; selection-color: {INK}; }}"
        f"QLineEdit:hover, QComboBox:hover, QSpinBox:hover {{ border-color: {TOP}; }}"
        # Focus is the interactive outline itself: the border carries the ring, the text
        # never shifts and the ring is always the muted ink (never amber).
        f"QLineEdit:focus, QComboBox:focus, QSpinBox:focus {{ border: 1px solid {FOCUS}; }}"
        f"QLineEdit:disabled, QComboBox:disabled, QSpinBox:disabled {{ background: {RAISED}; "
        f"border-color: {EDGE}; color: {MUTED}; }}"
        f"QSpinBox {{ padding-right: 28px; }}"
        f"QSpinBox::up-button, QSpinBox::down-button {{ subcontrol-origin: border; width: 26px; "
        f"border-left: 1px solid {EDGE}; background: {RAISED}; }}"
        "QSpinBox::up-button { subcontrol-position: top right; border-top-right-radius: 5px; }"
        "QSpinBox::down-button { subcontrol-position: bottom right; "
        "border-bottom-right-radius: 5px; }"
        f"QSpinBox::up-button:hover, QSpinBox::down-button:hover {{ background: {EDGE}; "
        f"border-color: {TOP}; }}"
        f"QSpinBox::up-button:pressed, QSpinBox::down-button:pressed {{ background: {CARD}; "
        f"border-color: {TOP}; }}"
        # Chevron family for every native indicator, vertically centered in the column.
        f'QSpinBox::up-arrow {{ image: url("{chevron_up_url}"); width: 14px; height: 14px; '
        "subcontrol-position: center; }"
        f'QSpinBox::down-arrow {{ image: url("{chevron_url}"); width: 14px; height: 14px; '
        "subcontrol-position: center; }"
        "QComboBox::drop-down { border: none; width: 26px; }"
        f'QComboBox::down-arrow {{ image: url("{chevron_url}"); width: 14px; height: 14px; '
        "subcontrol-position: center right; subcontrol-origin: padding; }"
        # One button rule: raised fill, hairline, ink; press is a surface step.
        f"QPushButton {{ background-color: {RAISED}; color: {INK}; "
        f"border: 1px solid {EDGE}; border-radius: 6px; padding: 8px 12px; min-height: 34px; }}"
        f"QPushButton:hover {{ background-color: {EDGE}; border-color: {TOP}; }}"
        f"QPushButton:pressed {{ background-color: {CARD}; border-color: {TOP}; }}"
        f"QPushButton:disabled {{ background-color: {RAISED}; border-color: {EDGE}; "
        f"color: {MUTED}; }}"
        f"QPushButton:focus {{ border-color: {FOCUS}; }}"
        # The one accent: amber fill, dark ink, ring off; hover is a surface step.
        f"QPushButton#primaryButton {{ background-color: {ACCENT}; border: none; "
        f"color: {ACCENT_FG}; }}"
        f"QPushButton#primaryButton:hover {{ background-color: {ACCENT_HOVER}; "
        f"color: {ACCENT_FG}; }}"
        f"QPushButton#primaryButton:pressed {{ background-color: {ACCENT_PRESS}; "
        f"color: {ACCENT_FG}; }}"
        f"QPushButton#primaryButton:disabled {{ background-color: {RAISED}; border: none; "
        f"color: {MUTED}; }}"
        # Checkboxes and radios share the indicator language: 18px box, hairline, glyph.
        f"QCheckBox, QRadioButton {{ color: {INK}; spacing: 10px; font-size: 14px; "
        "min-height: 28px; }"
        f"QCheckBox:disabled, QRadioButton:disabled {{ color: {MUTED}; }}"
        f"QCheckBox::indicator {{ width: 18px; height: 18px; border-radius: 5px; "
        f"border: 1px solid {TOP}; background: {FIELD}; }}"
        f"QCheckBox::indicator:hover, QCheckBox::indicator:focus {{ border-color: {FOCUS}; }}"
        f"QCheckBox::indicator:checked {{ background: {RAISED}; border: 1px solid {TOP}; "
        f'image: url("{check_url}"); }}'
        f"QCheckBox::indicator:checked:hover {{ background: {EDGE}; border-color: {TOP}; }}"
        f"QCheckBox::indicator:disabled {{ border: 1px solid {EDGE}; background: {RAISED}; }}"
        f"QCheckBox::indicator:checked:disabled {{ background: {TOP}; border: 1px solid {EDGE}; }}"
        f"QRadioButton::indicator {{ width: 18px; height: 18px; border-radius: 9px; "
        f"border: 1px solid {TOP}; background: {FIELD}; }}"
        f"QRadioButton::indicator:hover, QRadioButton::indicator:focus {{ border-color: {FOCUS}; }}"
        f"QRadioButton::indicator:checked {{ background: {RAISED}; border: 1px solid {TOP}; "
        f'image: url("{dot_url}"); }}'
        f"QRadioButton::indicator:disabled {{ border: 1px solid {EDGE}; background: {RAISED}; }}"
        # The list a combo opens is a floating surface: card, hairline, amber selection.
        f"QComboBox QAbstractItemView {{ background: {CARD}; color: {INK}; "
        f"border: 1px solid {TOP}; border-radius: 8px; padding: 6px; outline: none; "
        f"selection-background-color: {rgba('accent', 0.38)}; selection-color: {INK}; }}"
        f"QComboBox QAbstractItemView::item {{ min-height: 30px; padding: 6px 10px; "
        f"border-radius: 6px; color: {INK2}; background: transparent; }}"
        f"QComboBox QAbstractItemView::item:hover {{ background: {RAISED}; color: {INK}; }}"
        f"QComboBox QAbstractItemView::item:selected {{ background: {rgba('accent', 0.38)}; "
        f"color: {INK}; }}"
        f"QComboBox QAbstractItemView::item:disabled {{ color: {MUTED}; }}"
    )


def title_bar_qss(object_name: str) -> str:
    """The custom title bar: deepest surface, hairline bottom, controls as steps.

    Shared by the frameless `StandardTitleBar` and `_CheremshaTitleBar` so both read the same.
    """
    return (
        f"QWidget#{object_name} {{ background: {CARD}; border-bottom: 1px solid {EDGE}; }}"
        f"QLabel#titleBarTitle {{ color: {INK}; font-size: 13px; font-weight: 500; }}"
        f"QToolButton#titleBarBtn, QToolButton#titleBarBtnDanger {{ background: {CARD}; "
        f"border: 1px solid {EDGE}; border-radius: 6px; color: {INK}; padding: 0px; }}"
        f"QToolButton#titleBarBtn:hover, QToolButton#titleBarBtn[ncHover='true'] {{ "
        f"background: {RAISED}; border-color: {EDGE}; }}"
        f"QToolButton#titleBarBtn:pressed, QToolButton#titleBarBtn[ncPressed='true'] {{ "
        f"background: {TOP}; }}"
        f"QToolButton#titleBarBtnDanger:hover, QToolButton#titleBarBtnDanger[ncHover='true'] {{ "
        f"background: {TOP}; border-color: {EDGE}; }}"
        f"QToolButton#titleBarBtnDanger:pressed, QToolButton#titleBarBtnDanger[ncPressed='true'] "
        f"{{ background: {P['pillNegativeBg']}; }}"
    )


def chrome_qss(chevron_url: str, chevron_up_url: str, clear_url: str, check_url: str) -> str:
    """The whole MainWindow stylesheet. Every hex here is a ConnTheme token via `palette()`.

    The warm graphite ramp: deepest sidebar, page and card tone steps, one amber accent for the
    primary action, controls with one interactive outline, focus ring as the muted ink.
    """
    dot_url = _icon_url("radio_dot.svg")
    return (
        f"QWidget {{ background-color: transparent; color: {INK}; "
        f"font-family: {UI_FONT_STACK}; }}"
        f"MainWindow {{ background-color: {CARD}; }}"
        # Page roots: flat page surface, never a hue gradient.
        "QWidget#connectionsPageRoot, QWidget#settingsPageRoot, QWidget#chatPageRoot, "
        f"QWidget#musicPageRoot, QWidget#audioPageRoot {{ background-color: {CARD}; }}"
        "QWidget#settingsScrollBody { background-color: transparent; }"
        f"QFrame#appSidebar {{ background-color: {SIDEBAR}; border: none; "
        f"border-right: 1px solid {EDGE}; }}"
        f"QLabel#sidebarBrandName {{ color: {INK}; font-size: 17px; font-weight: 500; }}"
        f"QLabel#sidebarBrandTagline {{ color: {MUTED}; font-size: 12px; font-weight: 400; }}"
        # Section labels: sentence case, normal tracking.
        f"QLabel#sideNavGroup {{ color: {MUTED}; font-size: 12px; font-weight: 400; "
        "background: transparent; }"
        f"QToolButton#sideNav {{ background: transparent; color: {INK2}; "
        f"border: 1px solid transparent; border-radius: 6px; font-weight: 500; font-size: 14px; "
        f"text-align: left; padding: 0px 10px; min-height: 34px; max-height: 34px; }}"
        f"QToolButton#sideNav:hover {{ color: {INK}; background: {RAISED}; }}"
        f"QToolButton#sideNav:pressed {{ background: {CARD}; color: {INK}; }}"
        f"QToolButton#sideNav:focus {{ border-color: {FOCUS}; }}"
        # Active row: surface step + one brighter outline; selection stays neutral ink.
        f"QToolButton#sideNav[activeNav='on'] {{ background-color: {RAISED}; "
        f"border: 1px solid {TOP}; border-left: 2px solid {MUTED}; color: {INK}; "
        f"font-weight: 500; border-radius: 6px; padding: 0px 10px; "
        f"min-height: 34px; max-height: 34px; }}"
        f"QToolButton#sideUtil {{ background: transparent; color: {MUTED}; "
        f"border: 1px solid transparent; border-radius: 6px; font-weight: 400; font-size: 13px; "
        f"text-align: left; padding: 0px 10px; min-height: 32px; }}"
        f"QToolButton#sideUtil:hover {{ color: {INK}; background: {RAISED}; }}"
        f"QToolButton#sideUtil:pressed {{ background: {CARD}; color: {INK}; }}"
        f"QToolButton#sideUtil:focus {{ border-color: {FOCUS}; }}"
        f"QLabel#sideVersion {{ color: {MUTED}; font-size: 12px; }}"
        # The on-air strip: the desk states the stream in words. Tone step on the sidebar,
        # no hairline; the dot is the only hue, the title carries it when live.
        f"QFrame#onAirStrip {{ background-color: {RAISED}; border: none; "
        f"border-radius: {METRICS['cardRadius']}px; }}"
        f"QLabel#onAirTitle {{ color: {INK}; font-size: 12px; font-weight: 500; "
        "background: transparent; }"
        f"QLabel#onAirTitle[live='on'] {{ color: {ACCENT}; }}"
        f"QLabel#onAirSub {{ color: {MUTED}; font-size: 12px; background: transparent; }}"
        f"QLabel#onAirKeycap {{ color: {MUTED}; background-color: {RAISED}; "
        f"border: 1px solid {EDGE}; border-radius: {METRICS['keycapRadius']}px; "
        "padding: 0 9px; font-size: 10px; font-family: " + UI_FONT_STACK + "; }"
        f"QLabel#onAirKeycap[keycap='key'] {{ color: {INK}; background-color: {CARD}; "
        "font-size: 12px; font-weight: 500; font-family: " + MONO_FONT_STACK + "; }"
        f"QFrame#appFooter {{ background-color: {CARD}; border: none; "
        f"border-top: 1px solid {EDGE}; padding: 4px; }}"
        # The footer cards are a tone step above the footer: no hairline as well.
        f"QFrame#footCard {{ background-color: {RAISED}; border: none; border-radius: 8px; }}"
        # One dot carries the live state; the words stay neutral.
        f"QLabel#footSysDot {{ color: {MUTED}; font-size: 12px; background: transparent; }}"
        f"QLabel#footSysTitle {{ color: {INK}; font-size: 13px; font-weight: 500; "
        "background: transparent; }"
        f"QLabel#footSysSub {{ color: {MUTED}; font-size: 12px; background: transparent; }}"
        "QLabel#footLogo { background: transparent; }"
        f"QLabel#footPlatName {{ color: {INK2}; font-size: 13px; font-weight: 500; "
        "background: transparent; }"
        f"QLabel#footPlatSt {{ color: {MUTED}; font-size: 12px; background: transparent; }}"
        f"QLabel#footCntIco {{ color: {MUTED}; font-size: 14px; background: transparent; }}"
        f"QLabel#footCntName {{ color: {MUTED}; font-size: 12px; background: transparent; }}"
        f"QLabel#footCntVal {{ color: {INK}; font-size: 14px; font-weight: 500; "
        f"font-family: {MONO_FONT_STACK}; background: transparent; }}"
        f"QLabel#footerStatus {{ color: {INK2}; font-size: 13px; }}"
        f"QGroupBox {{ border: 1px solid {EDGE}; border-radius: 12px; margin-top: 24px; "
        f"padding-top: 12px; padding-bottom: 12px; padding-left: 16px; padding-right: 16px; "
        f"font-weight: 500; background-color: {RAISED}; }}"
        f"QGroupBox::title {{ subcontrol-origin: margin; subcontrol-position: top left; "
        f"left: 12px; padding: 2px 8px; color: {INK2}; font-size: 12px; font-weight: 500; "
        f"background: {CARD}; border-radius: 6px; }}"
        f"QGroupBox:disabled {{ border-color: {EDGE}; background-color: {CARD}; "
        f"color: {MUTED}; }}"
        f"QGroupBox::title:disabled {{ color: {MUTED}; }}"
        "QScrollArea { border: none; background: transparent; }"
        "QAbstractScrollArea::corner { background: transparent; border: none; }"
        "QScrollBar:vertical { width: 10px; background: transparent; margin: 4px 2px 4px 0; }"
        f"QScrollBar::handle:vertical {{ background: {EDGE}; min-height: 32px; "
        "border-radius: 5px; margin: 2px; }"
        f"QScrollBar::handle:vertical:hover {{ background: {TOP}; }}"
        f"QScrollBar::handle:vertical:pressed {{ background: {TOP}; }}"
        "QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0; "
        "border: none; }"
        "QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical { "
        "background: transparent; }"
        "QScrollBar:horizontal { height: 10px; background: transparent; "
        "margin: 0 4px 2px 4px; }"
        f"QScrollBar::handle:horizontal {{ background: {EDGE}; min-width: 32px; "
        "border-radius: 5px; margin: 2px; }"
        f"QScrollBar::handle:horizontal:hover {{ background: {TOP}; }}"
        f"QScrollBar::handle:horizontal:pressed {{ background: {TOP}; }}"
        "QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal { width: 0; "
        "border: none; }"
        "QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal { "
        "background: transparent; }"
        f"QFrame#audioCard {{ background-color: {RAISED}; border: none; border-radius: 12px; }}"
        f"QLabel#audioCardTitle {{ color: {INK}; font-size: 15px; font-weight: 500; }}"
        "QLabel#audioCardIcon { background: transparent; }"
        f"QLabel#audioCardSub {{ color: {MUTED}; font-size: 12px; }}"
        f"QLabel#audioMutedCaption {{ color: {MUTED}; font-size: 12px; }}"
        f"QLabel#audioFieldLabel {{ color: {INK2}; font-size: 13px; }}"
        f"QLabel#audioPageTitle {{ color: {INK}; font-size: 28px; font-weight: 500; }}"
        f"QLabel#audioPageSub {{ color: {INK2}; font-size: 14px; }}"
        f"QLabel#audioStatusBadge {{ color: {MUTED}; font-size: 12px; font-weight: 500; "
        f"background-color: transparent; border: 1px solid {EDGE}; border-radius: 6px; "
        "padding: 2px 8px; }"
        f"QLabel#audioSummary {{ color: {MUTED}; font-size: 13px; }}"
        f"QLabel#audioValueBox {{ color: {INK}; font-size: 13px; font-weight: 500; "
        f"font-family: {MONO_FONT_STACK}; background-color: {RAISED}; "
        f"border: 1px solid {EDGE}; border-radius: 6px; padding: 6px 10px; min-width: 56px; "
        "qproperty-alignment: AlignCenter; }"
        "QLineEdit#audioTestInput { min-height: 40px; }"
        f'QComboBox#audioCombo::down-arrow {{ image: url("{chevron_url}"); '
        "width: 14px; height: 14px; }"
        f'QLineEdit#audioTestInput::clear-button {{ image: url("{clear_url}"); '
        "width: 14px; height: 14px; }"
        # Any clearable field shows the same glyph, not the platform one.
        f'QLineEdit[clearButtonEnabled="true"]::clear-button {{ image: url("{clear_url}"); '
        "width: 14px; height: 14px; }"
        # Primary action: solid amber with dark ink, ring off. Hover is a surface step, never
        # a brighter amber. The one accent on the screen.
        f"QPushButton#cheremshaPrimaryButton {{ background-color: {ACCENT}; border: none; "
        f"border-radius: 6px; color: {ACCENT_FG}; font-weight: 500; padding: 0px 16px; "
        "min-height: 34px; }"
        f"QPushButton#cheremshaPrimaryButton:hover {{ background-color: {ACCENT_HOVER}; }}"
        f"QPushButton#cheremshaPrimaryButton:pressed {{ background-color: {ACCENT_PRESS}; }}"
        f"QPushButton#cheremshaPrimaryButton:disabled {{ background-color: {RAISED}; "
        f"border: none; color: {MUTED}; }}"
        f"QPushButton#cheremshaPrimaryButton:focus {{ border: 2px solid {ACCENT_FG}; }}"
        # Stop/quiet buttons follow the one secondary rule: raised fill, ink.
        f"QPushButton#cheremshaStopButton {{ background-color: {RAISED}; "
        f"border: 1px solid {EDGE}; border-radius: 6px; color: {INK}; font-weight: 500; "
        f"padding: 0px 16px; min-height: 34px; }}"
        f"QPushButton#cheremshaStopButton:hover {{ background-color: {EDGE}; "
        f"border-color: {TOP}; }}"
        f"QPushButton#cheremshaStopButton:pressed {{ background-color: {CARD}; "
        f"border-color: {TOP}; }}"
        f"QPushButton#cheremshaQuietButton {{ background-color: {RAISED}; "
        f"border: 1px solid {EDGE}; border-radius: 6px; color: {INK}; font-size: 13px; "
        f"font-weight: 400; padding: 8px 12px; min-height: 34px; }}"
        f"QPushButton#cheremshaQuietButton:hover {{ background-color: {EDGE}; "
        f"border-color: {TOP}; }}"
        f"QPushButton#cheremshaQuietButton:pressed {{ background-color: {CARD}; "
        f"border-color: {TOP}; }}"
        # Sliders: neutral groove and fill - level is shown by position, colour stays
        # reserved for live state.
        f"QSlider::groove:horizontal {{ height: 4px; background: {RAISED}; "
        f"border: 1px solid {EDGE}; border-radius: 2px; }}"
        f"QSlider::groove:horizontal:focus {{ border: 1px solid {FOCUS}; }}"
        f"QSlider::sub-page:horizontal {{ background: {TOP}; border-radius: 2px; }}"
        f"QSlider::sub-page:horizontal:disabled {{ background: {EDGE}; border-radius: 2px; }}"
        f"QSlider::handle:horizontal {{ width: 16px; height: 16px; margin: -6px 0; "
        f"background: {INK}; border: 1px solid {INK2}; border-radius: 8px; }}"
        # The handle never grows; the ring is the whole grab affordance.
        f"QSlider::handle:horizontal:hover {{ background: {INK}; border: 1px solid {FOCUS}; }}"
        f"QSlider::handle:horizontal:pressed {{ background: {INK2}; border: 1px solid {FOCUS}; }}"
        f"QSlider::handle:horizontal:disabled {{ background: {TOP}; border: 1px solid {EDGE}; }}"
        f"QSlider#audioVolumeSlider::sub-page:horizontal, "
        f"QSlider#audioRateSlider::sub-page:horizontal {{ background: {MUTED}; }}"
        f"QSlider#audioVolumeSlider::handle:horizontal, "
        f"QSlider#audioRateSlider::handle:horizontal {{ background: {INK}; "
        f"border: 1px solid {INK2}; }}"
        f"QSlider#audioVolumeSlider::handle:horizontal:hover, "
        f"QSlider#audioRateSlider::handle:horizontal:hover {{ border: 1px solid {FOCUS}; }}"
        # Music transport strip: one bar, tone step, live value readout.
        f"QFrame#musicTransportBar {{ background-color: {CARD}; border: none; "
        "border-radius: 8px; }"
        f"QLabel#musicVolumeLabel {{ color: {MUTED}; font-size: 12px; background: transparent; }}"
        f"QLabel#musicVolValue {{ color: {INK}; font-size: 13px; font-weight: 500; "
        f"font-family: {MONO_FONT_STACK}; background: transparent; }}"
        f"QSlider#musicVolumeSlider::sub-page:horizontal {{ background: {MUTED}; }}"
        # Fields: field fill, one interactive outline, focus ring as the muted ink.
        f"QLineEdit, QComboBox, QSpinBox, QTextEdit, QPlainTextEdit {{ background: {FIELD}; "
        f"color: {INK}; border: 1px solid {TOP}; border-radius: 6px; padding: 8px 10px; "
        f"min-height: 34px; selection-background-color: {rgba('accent', 0.38)}; "
        f"selection-color: {INK}; }}"
        f"QLineEdit:hover, QComboBox:hover, QSpinBox:hover, QTextEdit:hover, "
        f"QPlainTextEdit:hover {{ border-color: {TOP}; }}"
        # Focus is the interactive outline itself: the border carries the muted-ink ring.
        f"QLineEdit:focus, QComboBox:focus, QSpinBox:focus, QTextEdit:focus, "
        f"QPlainTextEdit:focus {{ border: 1px solid {FOCUS}; }}"
        f"QLineEdit:disabled, QComboBox:disabled, QSpinBox:disabled, QTextEdit:disabled, "
        f"QPlainTextEdit:disabled {{ background: {RAISED}; border-color: {EDGE}; "
        f"color: {MUTED}; }}"
        "QComboBox::drop-down { border: none; width: 26px; }"
        f"QComboBox::drop-down:hover {{ background: {rgba('raised', 0.6)}; "
        "border-top-right-radius: 6px; border-bottom-right-radius: 6px; }"
        f"QComboBox::drop-down:pressed {{ background: {CARD}; "
        "border-top-right-radius: 6px; border-bottom-right-radius: 6px; }"
        # Every combo shows the same chevron: a control must show how to open it.
        f'QComboBox::down-arrow {{ image: url("{chevron_url}"); width: 14px; height: 14px; '
        "subcontrol-position: center right; subcontrol-origin: padding; }"
        f"QComboBox::down-arrow:disabled, QComboBox::down-arrow:off {{ "
        f'image: url("{chevron_url}"); }}'
        # The list a combo opens is a floating surface: card, hairline, amber selection.
        f"QComboBox QAbstractItemView {{ background: {CARD}; color: {INK}; "
        f"border: 1px solid {TOP}; border-radius: 8px; padding: 6px; outline: none; "
        f"selection-background-color: {rgba('accent', 0.38)}; selection-color: {INK}; }}"
        f"QComboBox QAbstractItemView::item {{ min-height: 30px; padding: 6px 10px; "
        f"border-radius: 6px; color: {INK2}; background: transparent; }}"
        f"QComboBox QAbstractItemView::item:hover {{ background: {RAISED}; color: {INK}; }}"
        f"QComboBox QAbstractItemView::item:selected {{ background: {rgba('accent', 0.38)}; "
        f"color: {INK}; }}"
        f"QComboBox QAbstractItemView::item:disabled {{ color: {MUTED}; }}"
        # Spin box arrows: same chevron family, vertically centered in a 26px column.
        "QSpinBox { padding-right: 28px; }"
        f"QSpinBox::up-button, QSpinBox::down-button {{ subcontrol-origin: border; width: 26px; "
        f"border-left: 1px solid {EDGE}; background: {RAISED}; }}"
        "QSpinBox::up-button { subcontrol-position: top right; border-top-right-radius: 5px; }"
        "QSpinBox::down-button { subcontrol-position: bottom right; "
        "border-bottom-right-radius: 5px; }"
        f"QSpinBox::up-button:hover, QSpinBox::down-button:hover {{ background: {EDGE}; "
        f"border-color: {TOP}; }}"
        f"QSpinBox::up-button:pressed, QSpinBox::down-button:pressed {{ background: {CARD}; "
        f"border-color: {TOP}; }}"
        f'QSpinBox::up-arrow {{ image: url("{chevron_up_url}"); width: 14px; height: 14px; '
        "subcontrol-position: center; }"
        f'QSpinBox::down-arrow {{ image: url("{chevron_url}"); width: 14px; height: 14px; '
        "subcontrol-position: center; }"
        f'QSpinBox::up-arrow:disabled, QSpinBox::up-arrow:off {{ image: url("{chevron_up_url}"); '
        "width: 14px; height: 14px; subcontrol-position: center; }"
        f'QSpinBox::down-arrow:disabled, QSpinBox::down-arrow:off {{ image: url("{chevron_url}"); '
        "width: 14px; height: 14px; subcontrol-position: center; }"
        f"QLabel {{ color: {INK2}; }}"
        "QPushButton { min-height: 34px; }"
        "QCheckBox { min-height: 28px; }"
        f"QTextEdit#chatMessageView {{ background-color: {RAISED}; color: {INK}; "
        f"border: none; border-radius: 0; padding: 8px; "
        f"selection-background-color: {rgba('accent', 0.38)}; selection-color: {INK}; }}"
        f"QWidget#chatToolbar {{ background-color: {CARD}; border-bottom: 1px solid {EDGE}; "
        "padding: 8px 12px; }"
        # One native button rule: raised fill, hairline, ink.
        f"QPushButton {{ background-color: {RAISED}; color: {INK}; border: 1px solid {EDGE}; "
        f"border-radius: 6px; padding: 8px 14px; font-weight: 500; }}"
        f"QPushButton:hover {{ background-color: {EDGE}; border-color: {TOP}; color: {INK}; }}"
        f"QPushButton:pressed {{ background-color: {CARD}; border-color: {TOP}; }}"
        f"QPushButton:disabled {{ background-color: {RAISED}; border-color: {EDGE}; "
        f"color: {MUTED}; }}"
        f"QPushButton:focus {{ border-color: {FOCUS}; }}"
        f"QCheckBox {{ color: {INK}; spacing: 10px; font-size: 14px; }}"
        f"QCheckBox:disabled {{ color: {MUTED}; }}"
        f"QCheckBox::indicator {{ width: 18px; height: 18px; border-radius: 5px; "
        f"border: 1px solid {TOP}; background: {FIELD}; }}"
        f"QCheckBox::indicator:hover, QCheckBox::indicator:focus "
        f"{{ border-color: {FOCUS}; background: {FIELD}; }}"
        # Checked: surface step + the check glyph; no amber on indicators.
        f"QCheckBox::indicator:checked {{ background: {RAISED}; border: 1px solid {TOP}; "
        f'image: url("{check_url}"); }}'
        f"QCheckBox::indicator:checked:hover {{ background: {EDGE}; border-color: {TOP}; }}"
        f"QCheckBox::indicator:unchecked {{ border: 1px solid {TOP}; background: {FIELD}; }}"
        f"QCheckBox::indicator:disabled {{ border: 1px solid {EDGE}; background: {RAISED}; }}"
        f"QCheckBox::indicator:checked:disabled {{ background: {TOP}; border: 1px solid {EDGE}; }}"
        # Tooltips, menus and message boxes are the same surfaces as the page, never the
        # desktop theme's defaults (a yellow system tooltip in a graphite desk reads as a bug).
        f"QToolTip {{ background-color: {CARD}; color: {INK}; border: 1px solid {TOP}; "
        "border-radius: 6px; padding: 6px 9px; font-size: 12px; }"
        f"QMenu {{ background: {CARD}; border: 1px solid {TOP}; border-radius: 8px; "
        "padding: 6px; }"
        f"QMenu::item {{ padding: 8px 24px 8px 12px; border-radius: 6px; color: {INK2}; "
        "background: transparent; }"
        f"QMenu::item:selected {{ background: {rgba('accent', 0.38)}; color: {INK}; }}"
        f"QMenu::item:disabled {{ color: {MUTED}; }}"
        "QMenu::separator { height: 1px; background: " + EDGE + "; margin: 4px 8px; }"
        f'QMenu::right-arrow {{ image: url("{chevron_url}"); width: 14px; height: 14px; '
        "margin-right: 6px; }"
        f"QDialog, QMessageBox {{ background-color: {BASE}; }}"
        f"QMessageBox QLabel {{ color: {INK2}; font-size: 14px; }}"
        f"QMessageBox QPushButton, QDialogButtonBox QPushButton {{ min-width: 110px; "
        "min-height: 34px; }"
        # Icon-only and unnamed tool buttons get the same language as the named ones.
        f"QToolButton {{ background: transparent; border: 1px solid transparent; "
        f"border-radius: 6px; color: {INK2}; padding: 4px; }}"
        f"QToolButton:hover {{ background: {RAISED}; color: {INK}; border-color: {EDGE}; }}"
        f"QToolButton:pressed {{ background: {CARD}; }}"
        f"QToolButton:checked {{ background: {RAISED}; border-color: {TOP}; color: {INK}; }}"
        f"QToolButton:disabled {{ color: {MUTED}; }}"
        f"QToolButton:focus {{ border-color: {FOCUS}; }}"
        "QToolButton::menu-indicator { image: none; width: 0px; }"
        # Radios share the same indicator, round, with the dot glyph.
        f"QRadioButton {{ color: {INK}; spacing: 10px; font-size: 14px; }}"
        f"QRadioButton:disabled {{ color: {MUTED}; }}"
        f"QRadioButton::indicator {{ width: 18px; height: 18px; border-radius: 9px; "
        f"border: 1px solid {TOP}; background: {FIELD}; }}"
        f"QRadioButton::indicator:hover, QRadioButton::indicator:focus "
        f"{{ border-color: {FOCUS}; background: {FIELD}; }}"
        f"QRadioButton::indicator:checked {{ background: {RAISED}; border: 1px solid {TOP}; "
        f'image: url("{dot_url}"); }}'
        f"QRadioButton::indicator:disabled {{ border: 1px solid {EDGE}; background: {RAISED}; }}"
    )


def app_palette() -> QPalette:
    """App-wide palette for the surfaces no widget stylesheet reaches.

    Native menus, combo popups, item views and the tooltip label are parentless top-level
    windows: they inherit the application palette, so the desk's graphite ramp and ink live
    here too. Without it they render in the desktop theme's colours.
    """
    pal = QPalette()
    pal.setColor(QPalette.ColorRole.Window, QColor(SIDEBAR))
    pal.setColor(QPalette.ColorRole.WindowText, QColor(INK))
    pal.setColor(QPalette.ColorRole.Base, QColor(CARD))
    pal.setColor(QPalette.ColorRole.AlternateBase, QColor(RAISED))
    pal.setColor(QPalette.ColorRole.Text, QColor(INK))
    pal.setColor(QPalette.ColorRole.PlaceholderText, QColor(MUTED))
    pal.setColor(QPalette.ColorRole.Button, QColor(CARD))
    pal.setColor(QPalette.ColorRole.ButtonText, QColor(INK))
    pal.setColor(QPalette.ColorRole.ToolTipBase, QColor(CARD))
    pal.setColor(QPalette.ColorRole.ToolTipText, QColor(INK2))
    # Selection is the amber wash with ink on top, same as the QSS selection rule.
    highlight = QColor(ACCENT)
    highlight.setAlpha(96)
    pal.setColor(QPalette.ColorRole.Highlight, highlight)
    pal.setColor(QPalette.ColorRole.HighlightedText, QColor(INK))
    pal.setColor(QPalette.ColorGroup.Disabled, QPalette.ColorRole.WindowText, QColor(MUTED))
    pal.setColor(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, QColor(MUTED))
    pal.setColor(QPalette.ColorGroup.Disabled, QPalette.ColorRole.ButtonText, QColor(MUTED))
    pal.setColor(QPalette.ColorGroup.Disabled, QPalette.ColorRole.HighlightedText, QColor(MUTED))
    return pal


def popup_qss() -> str:
    """Menus and tooltips outside the main window's stylesheet chain (tray menu, popouts).

    Same rule as the in-window menu block in `chrome_qss`: card surface, top hairline,
    8px panel radius, ink labels, amber wash under the pointer.
    """
    chevron_url = _icon_url("chevron-right.svg")
    return (
        "QToolTip {"
        f" background-color: {CARD}; color: {INK2}; border: 1px solid {TOP}; "
        f"border-radius: 6px; padding: 6px 8px; font-family: {UI_FONT_STACK}; }}"
        f"QMenu {{ background: {CARD}; border: 1px solid {TOP}; border-radius: 8px; "
        f"padding: 6px; font-family: {UI_FONT_STACK}; }}"
        f"QMenu::item {{ padding: 8px 26px 8px 12px; border-radius: 6px; color: {INK2}; "
        "background: transparent; }"
        f"QMenu::item:selected {{ background: {rgba('accent', 0.38)}; color: {INK}; }}"
        f"QMenu::item:disabled {{ color: {MUTED}; }}"
        f"QMenu::separator {{ height: 1px; background: {EDGE}; margin: 4px 8px; }}"
        f'QMenu::right-arrow {{ image: url("{chevron_url}"); width: 14px; height: 14px; '
        "subcontrol-position: center right; }"
        f"QMenu::icon {{ padding-left: 6px; }}"
    )
