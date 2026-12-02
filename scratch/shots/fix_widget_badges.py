"""One-time edit: the widget gallery badge maps each platform to its own hue + tile tint."""

from pathlib import Path

p = Path("src/stream_cheremsha/qml/WidgetsView.qml")
t = p.read_text()

old_a = '''                                        function platBadgeColor() {
                                            var plats = root.galleryPlatforms(wtype);
                                            var first = (plats && plats.length) ? plats[0] : "all";
                                            var m = {tiktok: ConnTheme.ytBar, twitch: ConnTheme.twBar,
                                                      youtube: ConnTheme.ytHi, kick: ConnTheme.kkBar};
                                            return m[first] || ConnTheme.muted;
                                        }'''
new_a = '''                                        function platBadgeColor() {
                                            var plats = root.galleryPlatforms(wtype);
                                            var first = (plats && plats.length) ? plats[0] : "all";
                                            var m = {tiktok: ConnTheme.tkBar, twitch: ConnTheme.twBar,
                                                      youtube: ConnTheme.ytBar, kick: ConnTheme.kkBar};
                                            return m[first] || ConnTheme.muted;
                                        }
                                        function platBadgeTint() {
                                            var plats = root.galleryPlatforms(wtype);
                                            var first = (plats && plats.length) ? plats[0] : "all";
                                            var m = {tiktok: ConnTheme.tkTint, twitch: ConnTheme.twTint,
                                                      youtube: ConnTheme.ytTint, kick: ConnTheme.kkTint};
                                            return m[first] || ConnTheme.raised;
                                        }'''
assert old_a in t
t = t.replace(old_a, new_a, 1)

old_b = '''                                    function platBadgeColor() {
                                        var plats = root.galleryPlatforms(wtype);
                                        var first = (plats && plats.length) ? plats[0] : "all";
                                        var m = {tiktok: ConnTheme.tkBar, twitch: ConnTheme.twBar, youtube: ConnTheme.ytBar, kick: ConnTheme.kkBar};
                                        return m[first] || ConnTheme.muted;
                                    }'''
new_b = '''                                    function platBadgeColor() {
                                        var plats = root.galleryPlatforms(wtype);
                                        var first = (plats && plats.length) ? plats[0] : "all";
                                        var m = {tiktok: ConnTheme.tkBar, twitch: ConnTheme.twBar,
                                                  youtube: ConnTheme.ytBar, kick: ConnTheme.kkBar};
                                        return m[first] || ConnTheme.muted;
                                    }
                                    function platBadgeTint() {
                                        var plats = root.galleryPlatforms(wtype);
                                        var first = (plats && plats.length) ? plats[0] : "all";
                                        var m = {tiktok: ConnTheme.tkTint, twitch: ConnTheme.twTint,
                                                  youtube: ConnTheme.ytTint, kick: ConnTheme.kkTint};
                                        return m[first] || ConnTheme.raised;
                                    }'''
assert old_b in t
t = t.replace(old_b, new_b, 1)

# Pass the tint at the two call sites.
old_call_a = "                                        previewBadgeColor: platBadgeColor()"
new_call_a = "                                        previewBadgeColor: platBadgeColor()\n                                        previewBadgeTint: platBadgeTint()"
assert old_call_a in t
t = t.replace(old_call_a, new_call_a, 1)

old_call_b = "                                    platformBadgeColor: platBadgeColor()"
new_call_b = "                                    platformBadgeColor: platBadgeColor()\n                                    platformBadgeTint: platBadgeTint()"
assert old_call_b in t
t = t.replace(old_call_b, new_call_b, 1)

p.write_text(t)
print("ok")
