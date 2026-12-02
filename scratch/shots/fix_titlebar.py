"""One-time edit: the custom title bar QSS reads palette() tokens.

Run after `recolor_native.py` (the anchors are the recolored literals).
"""

from pathlib import Path

p = Path("src/stream_cheremsha/ui/main_window.py")
t = p.read_text()

# 1) The titleLabel stylesheet inside _CheremshaTitleBar.
i = t.index('        self.titleLabel.setStyleSheet(\n            """')
j = t.index('        )\n\n        # Make caption buttons visible', i) + len('        )')
new_head = (
    "        _p = palette()\n"
    "        self.titleLabel.setStyleSheet(\n"
    '            f"QLabel {{ background: transparent; color: {_p[\'ink\']}; font-size: 13px; "\n'
    '            f"font-weight: 500; padding: 0 6px; }}"\n'
    "        )"
)
t = t[:i] + new_head + t[j:]

# 2) The caption button colours + title bar stylesheet.
i = t.index("        # Make caption buttons visible on dark chrome.\n")
j = t.index('""",\n        )\n\n    def canDrag', i) + len('""",\n        )')
qss = (
    '        ink = QColor(_p["ink"])\n'
    "        self.minBtn.setNormalColor(ink)\n"
    "        self.minBtn.setHoverColor(ink)\n"
    "        self.minBtn.setPressedColor(ink)\n"
    "        self.maxBtn.setNormalColor(ink)\n"
    "        self.maxBtn.setHoverColor(ink)\n"
    "        self.maxBtn.setPressedColor(ink)\n"
    "        self.closeBtn.setNormalColor(ink)\n\n"
    "        self.setStyleSheet(\n"
    '            title_bar_qss("cheremshaTitleBar")\n'
    '            + "TitleBarButton { qproperty-normalColor: " + _p["ink"] + ";"\n'
    '            + " qproperty-hoverColor: " + _p["ink"] + ";"\n'
    '            + " qproperty-pressedColor: " + _p["ink"] + ";"\n'
    '            + " qproperty-normalBackgroundColor: rgba(0, 0, 0, 0);"\n'
    '            + " qproperty-hoverBackgroundColor: " + _p["raised"] + ";"\n'
    '            + " qproperty-pressedBackgroundColor: " + _p["cardTop"] + "; }"\n'
    '            + "CloseButton { qproperty-normalColor: " + _p["ink"] + ";"\n'
    '            + " qproperty-hoverColor: " + _p["ink"] + ";"\n'
    '            + " qproperty-pressedColor: " + _p["ink"] + ";"\n'
    '            + " qproperty-normalBackgroundColor: rgba(0, 0, 0, 0);"\n'
    '            + " qproperty-hoverBackgroundColor: " + _p["cardTop"] + ";"\n'
    '            + " qproperty-pressedBackgroundColor: " + _p["pillNegativeBg"] + "; }"\n'
    "        )"
)
t = t[:i] + qss + t[j:]

# 3) The paintEvent fill: token, not literal.
t = t.replace('p.fillRect(self.rect(), QColor("#1c1a19"))',
              'p.fillRect(self.rect(), QColor(palette()["cardBase"]))', 1)
t = t.replace('pen = QPen(QColor("#2b2927"))',
              'pen = QPen(QColor(palette()["cardEdge"]))', 1)

p.write_text(t)
print("ok")
