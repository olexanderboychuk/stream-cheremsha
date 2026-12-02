"""One-time edit: the chat popout stylesheet reads palette() tokens."""

from pathlib import Path

p = Path("src/stream_cheremsha/ui/chat_popout.py")
t = p.read_text()

t = t.replace(
    "from stream_cheremsha.paths import stream_cheremsha_root\n",
    "from stream_cheremsha.paths import stream_cheremsha_root\n"
    "from stream_cheremsha.ui.palette import palette\n",
    1,
)

new = '''def _build_popout_stylesheet(bg_opacity: float) -> str:
    """QDialog is transparent; title bar, toolbars, and chat body use the same alpha curve.

    Every colour is a ConnTheme token through `palette()`; only the alpha is local, so the
    popout reads as the same desk as the main window.
    """
    o = max(0.0, min(1.0, bg_opacity))
    a = int(round(o * 255))
    a_bar = int(round(max(0.15, o) * 255))
    pal = palette()
    chevron_url = stream_cheremsha_root() / "assets" / "icons" / "chevron-down.svg"
    chevron_up_url = stream_cheremsha_root() / "assets" / "icons" / "chevron-up.svg"

    def tint(name: str, alpha: int) -> str:
        hex_value = pal[name]
        red, green, blue = (int(hex_value[i : i + 2], 16) for i in (1, 3, 5))
        return f"rgba({red}, {green}, {blue}, {alpha})"

    return (
        "QDialog#chatPopout { background-color: transparent; border: none; }"
        f"QFrame#chatPopoutTitleBar {{ background-color: {tint('sidebar', a_bar)}; "
        f"border-bottom: 1px solid {pal['cardEdge']}; min-height: 32px; }}"
        f"QWidget#chatPopoutBar {{ background-color: {tint('cardBase', a_bar)}; "
        f"border: none; border-bottom: 1px solid {pal['cardEdge']}; }}"
        f"QWidget#chatToolbar {{ background-color: {tint('cardBase', a_bar)}; border: none; "
        f"border-bottom: 1px solid {pal['cardEdge']}; padding: 6px 10px; }}"
        f"QLabel {{ color: {pal['ink2']}; }}"
        f"QLabel#chatPopoutTitle {{ color: {pal['ink']}; font-size: 13px; font-weight: 500; }}"
        f"QTextEdit#chatMessageView {{ background-color: {tint('base', a)}; color: {pal['ink']}; "
        f"border: none; border-radius: 0; padding: 6px 8px; "
        f"selection-background-color: {pal['muted']}; selection-color: {pal['accentFg']}; }}"
        # Fields: field fill, one interactive outline, focus ring as the muted ink.
        f"QLineEdit, QComboBox, QFontComboBox, QSpinBox {{ background: {pal['fieldBg']}; "
        f"color: {pal['ink']}; border: 1px solid {pal['cardTop']}; border-radius: 6px; "
        f"padding: 8px 10px; min-height: 34px; }}"
        f"QLineEdit:hover, QComboBox:hover, QFontComboBox:hover, QSpinBox:hover "
        f"{{ border-color: {pal['cardTop']}; }}"
        f"QLineEdit:focus, QComboBox:focus, QFontComboBox:focus, QSpinBox:focus "
        f"{{ border: 2px solid {pal['focusRing']}; }}"
        f"QSpinBox {{ padding-right: 28px; }}"
        f"QSpinBox::up-button, QSpinBox::down-button {{ subcontrol-origin: border; "
        f"width: 26px; border-left: 1px solid {pal['cardEdge']}; background: {pal['raised']}; }}"
        "QSpinBox::up-button { subcontrol-position: top right; "
        "border-top-right-radius: 5px; }"
        "QSpinBox::down-button { subcontrol-position: bottom right; "
        "border-bottom-right-radius: 5px; }"
        f"QSpinBox::up-button:hover, QSpinBox::down-button:hover "
        f"{{ background: {pal['cardEdge']}; border-color: {pal['cardTop']}; }}"
        f"QSpinBox::up-button:pressed, QSpinBox::down-button:pressed "
        f"{{ background: {pal['cardBase']}; border-color: {pal['cardTop']}; }}"
        f\'QSpinBox::up-arrow {{ image: url("{chevron_up_url}"); width: 14px; height: 14px; \'
        "subcontrol-position: center; }}"
        f\'QSpinBox::down-arrow {{ image: url("{chevron_url}"); width: 14px; height: 14px; \'
        "subcontrol-position: center; }}"
        "QComboBox::drop-down { border: none; width: 26px; }"
        f\'QComboBox::down-arrow {{ image: url("{chevron_url}"); width: 14px; height: 14px; \'
        "subcontrol-position: center right; subcontrol-origin: padding; }}"
        # One button rule: raised fill, ink; hover is a surface step.
        f"QPushButton {{ background-color: {pal['raised']}; color: {pal['ink']}; "
        f"border: 1px solid {pal['cardEdge']}; border-radius: 6px; padding: 8px 12px; "
        "min-height: 34px; }"
        f"QPushButton:hover {{ background-color: {pal['cardEdge']}; "
        f"border-color: {pal['cardTop']}; }}"
        f"QPushButton:pressed {{ background-color: {pal['cardBase']}; "
        f"border-color: {pal['cardTop']}; }}"
        f"QPushButton#chatPopoutCloseBtn, QPushButton#chatPopoutPanelBtn {{ "
        f"background: transparent; border: 1px solid {pal['cardTop']}; max-width: 40px; "
        "min-width: 36px; padding: 2px; }"
        f"QPushButton#chatPopoutCloseBtn:hover, QPushButton#chatPopoutPanelBtn:hover "
        f"{{ background: {pal['cardEdge']}; border-color: {pal['cardTop']}; }}"
        f"QSlider::groove:horizontal {{ height: 6px; background: {pal['cardEdge']}; "
        "border-radius: 3px; }}"
        f"QSlider::handle:horizontal {{ width: 16px; margin: -5px 0; "
        f"background: {pal['muted']}; border-radius: 8px; }}"
    )


'''

i = t.index("def _build_popout_stylesheet")
j = t.index("_RESIZE_MARGIN = 8")
t = t[:i] + new + t[j:]
p.write_text(t)
print("ok")
