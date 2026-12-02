"""The UI face is bundled, not assumed.

`ConnTheme.uiFont` names `IBM Plex Sans`. A machine without the family installed renders the
chrome in DejaVu, so the bundle ships the three weights the chrome uses — Regular 400,
Medium 500, SemiBold 600 — as static TTFs made from the upstream OFL source
(`scratch/shots/fetch_plex.py`), and `register_ui_fonts()` loads them at startup.

When the files are absent the function returns `[]` and the app launches on the fallback stack
(`DejaVu Sans, sans-serif`), unchanged: the face is an upgrade, never a dependency.
"""

from __future__ import annotations

from pathlib import Path

from PySide6.QtGui import QFont, QFontDatabase
from PySide6.QtWidgets import QApplication

from stream_cheremsha.paths import stream_cheremsha_root

UI_FONT_FAMILY = "IBM Plex Sans"
# The chrome's body size: 12 px labels, 13 px reading text, 17 px brand.
UI_FONT_SIZE = 13


def fonts_dir() -> Path:
    """The bundled face lives here; the seam the "no files" test patches."""
    return stream_cheremsha_root() / "assets" / "fonts"


def register_ui_fonts() -> list[str]:
    """Register the bundled TTFs and set the app font; returns the registered family names.

    Call once, right after `QApplication`, before the splash: the splash and every QML page
    inherit the face from the app font. `[]` when nothing is bundled — the app launches as it
    did before, on the fallback stack.
    """
    families: list[str] = []
    for path in sorted(fonts_dir().glob("*.ttf")):
        font_id = QFontDatabase.addApplicationFont(str(path))
        if font_id < 0:
            continue
        families.extend(QFontDatabase.applicationFontFamilies(font_id))
    if UI_FONT_FAMILY in families:
        app = QApplication.instance()
        if app is not None:
            app.setFont(QFont(UI_FONT_FAMILY, UI_FONT_SIZE))
    return sorted(set(families))
