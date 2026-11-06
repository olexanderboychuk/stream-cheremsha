"""Palette propagation for the native (non-QML) chrome: QSS strings + Qt colors.

Applies the HEX/RGB maps from recolor.py to src/stream_cheremsha/ui/*.py.
Deliberately does NOT run the HSL ramp pass — these files already contain the
graphite ramp, and re-deriving it would collapse #3a3a3d / #85858b / #a1a1a6.
"""

from pathlib import Path

from recolor import RGB, HEX

TARGETS = [
    "src/stream_cheremsha/ui/main_window.py",
    "src/stream_cheremsha/ui/app_styles.py",
    "src/stream_cheremsha/ui/chat_popout.py",
    "src/stream_cheremsha/ui/cheremsha_switch.py",
    "src/stream_cheremsha/ui/chat_formatting.py",
    "src/stream_cheremsha/ui/widgets_qml_api.py",
    "src/stream_cheremsha/updates/updater.py",
    "src/stream_cheremsha/docks/activity_dock.py",
    "src/stream_cheremsha/docks/multichat_dock.py",
    "src/stream_cheremsha/docks/online_dock.py",
    "src/stream_cheremsha/ui/docks_window.py",
    "src/stream_cheremsha/ui/settings_window.py",
    "src/stream_cheremsha/ui/soundpad_dock.py",
    "src/stream_cheremsha/ui/widget_editor_window.py",
    "src/stream_cheremsha/ui/sidebar.py",
    "src/stream_cheremsha/ui/tray.py",
]


def main() -> None:
    changed = 0
    for name in TARGETS:
        p = Path(name)
        if not p.is_file():
            continue
        t = p.read_text()
        orig = t
        for a, b in HEX.items():
            t = t.replace(a, b)
            t = t.replace(a.upper(), b)
        for a, b in RGB.items():
            t = t.replace(a, b)
        if t != orig:
            p.write_text(t)
            changed += 1
            print("updated", name)
    print("files changed:", changed)


if __name__ == "__main__":
    main()
