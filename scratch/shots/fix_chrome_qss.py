"""One-time edit: MainWindow's stylesheet comes from app_styles.chrome_qss.

Anchored on the chevron block that precedes the stylesheet call, so it targets the right
block on HEAD (the title bar call comes earlier in the file).
"""

from pathlib import Path

p = Path("src/stream_cheremsha/ui/main_window.py")
t = p.read_text()

anchor = "from stream_cheremsha.ui.chat_formatting import ("
assert anchor in t
t = t.replace(
    anchor,
    "from stream_cheremsha.ui.app_styles import chrome_qss, title_bar_qss\n"
    "from stream_cheremsha.ui.palette import palette\n" + anchor,
    1,
)

head = t.index('        chevron_url = _audio_asset_url("icons/chevron-down.svg")')
i = t.index("        self.setStyleSheet(\n", head)
j = t.index("\n        )\n", i) + len("\n        )\n")
new = (
    "        self.setStyleSheet(\n"
    "            chrome_qss(\n"
    "                chevron_url=chevron_url,\n"
    "                chevron_up_url=chevron_up_url,\n"
    "                clear_url=clear_url,\n"
    "                check_url=check_url,\n"
    "            )\n"
    "        )\n"
)
t = t[:i] + new + t[j:]
p.write_text(t)
print("ok")
