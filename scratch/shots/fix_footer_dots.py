"""Footer dots read the platform hue from the palette."""

from pathlib import Path

p = Path("src/stream_cheremsha/ui/main_window.py")
t = p.read_text()
old = '''        for key, on in states.items():
            pair = getattr(self, "_foot_plats", {}).get(key)
            if not pair:
                continue
            st, _card = pair
            if on:
                st.setText(f"● {self._tr('footer.connected')}")
                st.setStyleSheet("color: #8f8c8a; background: transparent;")
            else:
                st.setText(f"● {self._tr('footer.disabled')}")
                st.setStyleSheet("color: #8f8c8a; background: transparent;")
'''
new = '''        # The dot carries the platform identity (its own hue when connected); the words
        # stay neutral: hue is state, never decoration.
        pal = palette()
        hue = {
            "twitch": pal["twBar"],
            "youtube": pal["ytBar"],
            "tiktok": pal["tkBar"],
            "kick": pal["kkBar"],
        }
        for key, on in states.items():
            pair = getattr(self, "_foot_plats", {}).get(key)
            if not pair:
                continue
            st, _card = pair
            st.setText(f"● {self._tr('footer.connected' if on else 'footer.disabled')}")
            st.setStyleSheet(
                f"color: {hue[key] if on else pal['muted']}; background: transparent;"
            )
'''
assert old in t
p.write_text(t.replace(old, new, 1))
print("ok")
