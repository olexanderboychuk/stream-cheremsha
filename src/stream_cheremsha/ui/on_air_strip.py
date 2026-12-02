"""The on-air strip: the product's own element, in words.

The desk says whether the stream is live in its own voice: `ПОЗА ЕФІРОМ` / `В ЕФІРІ`, the
channel, the uptime, the live hotkey. Nothing here is a dash, a spinner, a progress bar, or a
glow. The dot is the only hue: amber when the stream is live, graphite when it is not. The
colours come from `QFrame#onAirStrip` / `QLabel#onAir*` in `ui/app_styles.py` (palette values),
so the strip cannot drift from the rest of the chrome.

Uptime: `12:41` under an hour, `1:05:12` above. A stream that has just started reads `0:00`.
`started_at_ms is None` means no stream session has begun: the idle pair.
"""

from __future__ import annotations

import time

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QFrame, QGridLayout, QLabel

from stream_cheremsha.l10n import tr as _tr
from stream_cheremsha.paths import stream_cheremsha_root

_DOT_LIVE = "icons/onair_dot_live.svg"
_DOT_IDLE = "icons/onair_dot_idle.svg"


def _uptime_str(started_ms: int, now_ms: int) -> str:
    secs = max(0, int((now_ms - started_ms) // 1000))
    h, rem = divmod(secs, 3600)
    m, s = divmod(rem, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def on_air_state(
    states: dict[str, bool],
    started_at_ms: int | None,
    channel: str,
    hotkey: str,
    locale: str,
    now_ms: int | None = None,
) -> tuple[str, str, str, str]:
    """(dot_role, title, sub, keycap) — dot_role is "live" or "idle", words only."""

    def tr(key: str, **kw: object) -> str:
        return _tr(locale, key, **kw)

    live = any(bool(v) for v in states.values())
    chan = str(channel or "").strip()
    if started_at_ms is None:
        sub = chan if chan else tr("ui.on_air.no_channel")
        return ("idle", tr("ui.on_air.idle"), sub, hotkey)
    now = now_ms if now_ms is not None else int(time.time() * 1000)
    up = _uptime_str(int(started_at_ms), now)
    sub = tr("ui.on_air.on_uptime", channel=chan or tr("ui.on_air.no_channel"), uptime=up)
    return (
        "live" if live else "idle",
        tr("ui.on_air.live" if live else "ui.on_air.idle"),
        sub,
        hotkey,
    )


def _asset_path(name: str) -> str:
    return str(stream_cheremsha_root() / "assets" / name)


class OnAirStrip(QFrame):
    """44 px in the sidebar foot: dot, title, sub, keycap. No animation, no polling."""

    def __init__(self, tr, parent: QFrame | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("onAirStrip")
        self.setFixedHeight(44)
        grid = QGridLayout(self)
        grid.setContentsMargins(12, 6, 12, 6)
        grid.setSpacing(4)
        grid.setColumnStretch(1, 1)

        self._dot = QLabel(self)
        self._dot.setFixedSize(8, 8)
        self._dot.setScaledContents(True)
        grid.addWidget(self._dot, 0, 0, Qt.AlignmentFlag.AlignVCenter)

        self._title = QLabel(self)
        self._title.setObjectName("onAirTitle")
        self._title.setProperty("live", "off")
        grid.addWidget(self._title, 0, 1, Qt.AlignmentFlag.AlignVCenter)

        self._key = QLabel(self)
        self._key.setObjectName("onAirKeycap")
        # The keycap is the same component as CheremshaKeycap.qml: prompt = ui face at 10 px,
        # a registered key = mono face at 12 px. The QSS switches both by this property.
        self._key.setProperty("keycap", "prompt")
        self._key.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._key.setMinimumHeight(28)
        grid.addWidget(
            self._key, 0, 2, Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignRight
        )

        # The words get the full width on their own line: the state is read first.
        self._sub = QLabel(self)
        self._sub.setObjectName("onAirSub")
        grid.addWidget(self._sub, 1, 1, 1, 2)

        self._keycap_idle = tr("ui.on_air.hotkey_set")
        self.set_state(False, tr("ui.on_air.idle"), tr("ui.on_air.no_channel"), "")

    def set_state(self, live: bool, title: str, sub: str, keycap: str) -> None:
        self._dot.setPixmap(QPixmap(_asset_path(_DOT_LIVE if live else _DOT_IDLE)))
        self._title.setText(title)
        state = "on" if live else "off"
        if state != self._title.property("live"):
            self._title.setProperty("live", state)
            self._title.style().unpolish(self._title)
            self._title.style().polish(self._title)
        self._sub.setText(sub)
        key_state = "key" if keycap else "prompt"
        if key_state != self._key.property("keycap"):
            self._key.setProperty("keycap", key_state)
            self._key.style().unpolish(self._key)
            self._key.style().polish(self._key)
        self._key.setText(keycap if keycap else self._keycap_idle)
        # Width = the painted words + the QSS box, so no letter is clipped in a narrow sidebar.
        self._key.setMinimumWidth(self._key.sizeHint().width())


def make_on_air_strip(tr) -> QFrame:
    return OnAirStrip(tr)
