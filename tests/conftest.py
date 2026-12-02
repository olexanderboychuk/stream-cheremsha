"""Pytest fixtures for the whole tests/ tree.

Safety policy: no test may ever mutate the production QSettings scope
(organization "stream-cheremsha", application "cheremsha") — that scope
holds the user's real app settings on disk/registry. A past incident wiped
user settings because a test called .clear() on the production scope.

The autouse fixture below turns any such attempt into a loud test failure
instead of silent data loss. Tests must use isolated scopes instead, e.g.
QSettings("stream-cheremsha-test", "<test-name>") or an IniFormat temp file.
"""

from __future__ import annotations

import pytest
from PySide6.QtCore import QSettings
from PySide6.QtWidgets import QApplication

from stream_cheremsha.x11_auth import ensure_x_authority as _ensure_x_authority
from tests.qml_fixture import qml_fixture  # noqa: F401 — re-exported as a fixture

# pynput connects to X at import time; some sessions ship $XAUTHORITY entries
# keyed by a stale hostname, which python-xlib rejects. Self-heal before any
# test module imports pynput (no-op when DISPLAY is unset or the file already
# matches this host).
_ensure_x_authority()


_PROD_ORG = "stream-cheremsha"
_PROD_APP = "cheremsha"


def is_production_scope(settings: QSettings) -> bool:
    try:
        return settings.organizationName() == _PROD_ORG and settings.applicationName() == _PROD_APP
    except Exception:
        return False


def _blocked(op: str):
    raise AssertionError(
        f"tests must never call QSettings.{op}() on the production scope "
        f"({_PROD_ORG!r}/{_PROD_APP!r}): use an isolated test scope instead"
    )


@pytest.fixture(autouse=True)
def _guard_production_qsettings(monkeypatch):
    orig_clear = QSettings.clear
    orig_remove = QSettings.remove
    orig_set_value = QSettings.setValue

    def clear(self):
        if is_production_scope(self):
            _blocked("clear")
        return orig_clear(self)

    def remove(self, key):
        if is_production_scope(self):
            _blocked("remove")
        return orig_remove(self, key)

    def setValue(self, key, value):
        if is_production_scope(self):
            _blocked("setValue")
        return orig_set_value(self, key, value)

    monkeypatch.setattr(QSettings, "clear", clear)
    monkeypatch.setattr(QSettings, "remove", remove)
    monkeypatch.setattr(QSettings, "setValue", setValue)


@pytest.fixture(scope="session")
def qapp() -> QApplication:
    """Single QApplication for the whole pytest process.

    Several suites (actions widgets, soundpad engine/hotkeys) need a Qt
    event loop for queued cross-thread signal delivery. Module-scoped
    instances get garbage-collected mid-session, leaving dangling
    QApplication.instance() wrappers behind — hence exactly one here.
    """
    app = QApplication.instance()
    if app is None:
        app = QApplication([])
    return app
