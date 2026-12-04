"""Offscreen QML render harness for chrome components (visual audit sheets).

Items must be created *inside* the QQuickWidget's own document, so each sheet
builds a host QML file from snippets and renders it:

    %load scratch/shots/harness.py
    render_host(cards_qml() + pill_qml(400, 16) + icon_qml(400, 56, focus=True), "sheet.png")

Requires QT_QPA_PLATFORM=offscreen. Self-contained components from
qml/components/ only; views that need a Python API (DonationsView, SoundpadView,
...) are not renderable here. Hover states cannot be produced (no pointer in
offscreen mode); keyboard focus is produced with `forceActiveFocus()`.
"""
import pathlib
import tempfile
from xml.sax.saxutils import escape as esc

from PySide6.QtCore import QUrl
from PySide6.QtQuickControls2 import QQuickStyle
from PySide6.QtQuickWidgets import QQuickWidget
from PySide6.QtWidgets import QApplication

ROOT = pathlib.Path.cwd()
ICON_BASE = (ROOT / "src/stream_cheremsha/assets/icons/").as_uri()
QML_DIR = str(ROOT / "src/stream_cheremsha/qml")
OUT = ROOT / "scratch/shots/out"
ICON_BASE = "../../assets/icons/"

app = QApplication.instance() or QApplication([])
QQuickStyle.setStyle("Basic")


def pump(n=30):
    for _ in range(n):
        app.processEvents()


def render_host(body, img, width=820, height=920):
    """Render `body` (QML snippet text) inside a base-coloured sheet and save it."""
    src = (
        "import QtQuick\nimport QtQuick.Controls\nimport components\n"
        f"Rectangle {{ color: ConnTheme.base; width: {width}; height: {height}\n{body}\n}}\n"
    )
    path = pathlib.Path(tempfile.mkdtemp()) / "host.qml"
    path.write_text(src, encoding="utf-8")
    w = QQuickWidget()
    w.engine().addImportPath(QML_DIR)
    w.setResizeMode(QQuickWidget.SizeRootObjectToView)
    w.resize(width, height)
    w.setSource(QUrl.fromLocalFile(str(path)))
    pump(90)
    if w.status():
        print("host errors", w.errors())
    pump(40)
    OUT.mkdir(parents=True, exist_ok=True)
    pix = w.grab()
    pix.setDevicePixelRatio(1.0)
    w.deleteLater()
    app.processEvents()
    target = OUT / img
    return str(target) if pix.save(str(target)) else f"save failed {img}"

def card_qml(spec, x=16, y=16, width=360, height=None):
    title, desc, connected, badge, action, icon = spec
    conn = "true" if connected else "false"
    size = f"width: {width}; " + (f"height: {height}; " if height else "")
    return (
        f"CheremshaServiceCard {{ x: {x}; y: {y}; {size}"
        f'title: "{esc(title)}"; description: "{esc(desc)}"; connected: {conn}; '
        f'statusConnectedText: "{esc(badge)}"; statusDisconnectedText: "вимкнено"; '
        f'actionText: "{esc(action)}"; actionPrimary: true; accentColor: ConnTheme.cardTop; '
        f'iconSource: "{ICON_BASE}{icon}"; showToggles: true; }}\n'
    )


def sourcecard_qml(x=16, y=16, width=360, height=260, open_icon_only=False, menu=True):
    openmode = "true" if open_icon_only else "false"
    return (
        f"CheremshaSourceCard {{ x: {x}; y: {y}; width: {width}; height: {height}; "
        f'title: "OBS Browser Source"; description: "Поточний оверлей сцени"; '
        f'iconSource: "{ICON_BASE}web_open.svg"; statusText: "активний"; '
        f'url: "http://127.0.0.1:17171/overlays/donations"; showOpenButton: true; '
        f"openIconOnly: {openmode}; showMenuButton: {str(menu).lower()}; "
        'copyButtonText: "Копіювати URL"; openButtonText: "Відкрити"; }\n'
    )


def cards_qml(cards=None, x=16, y=16, step=150, width=360):
    cards = cards or CARDS
    out = ""
    for spec in cards:
        out += card_qml(spec, x=x, y=y, width=width)
        y += step
    return out


def pill_qml(
    x,
    y,
    text="Додати",
    primary=True,
    icon="plus.svg",
    width=170,
    height=34,
    focus=False,
    danger=False,
):
    parts = [f"x: {x}", f"y: {y}", f"width: {width}", f"height: {height}", f'text: "{esc(text)}"']
    if primary:
        parts.append("primary: true")
        parts.append(f'iconName: "{icon}"')
    if danger:
        parts.append("danger: true")
    if focus:
        parts.append("Component.onCompleted: forceActiveFocus()")
    return "ConnPillButton { " + "; ".join(parts) + " }\n"


def icon_qml(
    x, y, icon="edit.svg", size=32, glyph=15, focus=False, danger=False, active=False, tip=""
):
    parts = [f"x: {x}", f"y: {y}", f'iconName: "{icon}"', f"buttonSize: {size}", f"iconPx: {glyph}"]
    if danger:
        parts.append("danger: true")
    if active:
        parts.append("active: true")
    if tip:
        parts.append(f'toolTipText: "{esc(tip)}"')
    if focus:
        parts.append("Component.onCompleted: forceActiveFocus()")
    return "CheremshaIconButton { " + "; ".join(parts) + " }\n"


CARDS = [
    ("Назва сервісу", "Короткий опис послуги", True, "активний", "Підключити", "web_copy.svg"),
    ("Плагін · 2", "Друга картка в ряду", False, "вимкнено", "Підключити", "web_copy.svg"),
    (
        "Плагін · 3",
        "Опис довгого сервісу, який не влізе в один рядок тексту",
        True,
        "активний",
        "Підключити",
        "web_copy.svg",
    ),
    ("Моніторинг", "Третій сервіс у ряду", True, "активний", "Підключити", "web_copy.svg"),
    ("Оверлей · 5", "П’ятий сервіс", False, "вимкнено", "Підключити", "web_copy.svg"),
    ("Оверлей · 6", "Шостий сервіс", True, "активний", "Підключити", "web_copy.svg"),
]
