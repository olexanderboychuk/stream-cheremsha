"""The colour share of every captured screen, and the contrast of every text pair.

Saturation is the measure of hue: `max(r,g,b) - min(r,g,b) / max` on painted pixels. The rule is
the app-screen rule from the design notes: a screen is graphite first, so at most 3% of pixels
carry hue; the Big Picture tab (the visual composer) is allowed 6%.

Contrast is the ratio of relative luminances (WCAG). The floors are the ones the chrome must keep:
`ink` on a surface ≥ 7, the secondary and muted text ≥ 4.5, a pill's ink on its own tint ≥ 4.5,
`accentFg` on the amber fill ≥ 4.5.

Run: `.venv/bin/python scratch/shots/colorshare.py`
"""

from __future__ import annotations

from pathlib import Path

from PySide6.QtGui import QImage

from stream_cheremsha.ui.palette import palette

OUT = Path(__file__).resolve().parent / "out"
TABS = [f"tab{i:02d}.png" for i in range(12)] + [
    "chat_popout.png",
    "points_dialog.png",
    "splash.png",
]
HUE_LIMIT = 3.0
BIG_PICTURE = 6.0  # tab 10: the composer shows the viewer-facing preview, hue is the content


def saturation_share(name: str) -> float:
    """Share of painted pixels carrying hue. Translucent pixels (the popout's alpha surfaces)
    composite over whatever is behind the window, so they are not a colour statement: count
    opaque pixels only.
    """
    img = QImage(str(OUT / name))
    assert not img.isNull(), name
    hue = 0
    total = 0
    for y in range(img.height()):
        for x in range(img.width()):
            c = img.pixelColor(x, y)
            if c.alpha() < 200:
                continue
            r, g, b = c.red(), c.green(), c.blue()
            top = max(r, g, b)
            if top == 0:
                continue
            total += 1
            if (top - min(r, g, b)) / top > 0.12:
                hue += 1
    return 100.0 * hue / total


def _lum(hex_value: str) -> float:
    """Relative luminance of `#rrggbb` (WCAG 2.1)."""

    def channel(v: int) -> float:
        s = v / 255
        return s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4

    r, g, b = (int(hex_value[i : i + 2], 16) for i in (1, 3, 5))
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def ratio(foreground: str, background: str) -> float:
    a, b = _lum(foreground), _lum(background)
    hi, lo = (a, b) if a >= b else (b, a)
    return (hi + 0.05) / (lo + 0.05)


def contrast_table() -> list[tuple[str, str, float, float]]:
    p = palette()
    surfaces = ["base", "cardBase", "raised", "fieldBg", "sidebar", "btnRest", "btnHover"]
    rows: list[tuple[str, str, float, float]] = []
    # Buttons paint ink / ink2 on their fills; muted text sits on surfaces, never on a hovered
    # fill, so muted is swept against surfaces only.
    for text in ("ink", "ink2"):
        for surface in surfaces:
            floor = 7.0 if text == "ink" else 4.5
            rows.append((text, surface, ratio(p[text], p[surface]), floor))
    for surface in ("base", "cardBase", "raised", "fieldBg", "sidebar"):
        rows.append(("muted", surface, ratio(p["muted"], p[surface]), 4.5))
    pairs = (
        ("accentInk", "pillLiveBg"),
        ("positive", "pillPositiveBg"),
        ("negativeOnTint", "pillNegativeBg"),
        # The primary CTA in all three states: the dark ink on the amber fill must read.
        ("accentFg", "accent"),
        ("accentFg", "accentHover"),
        ("accentFg", "accentDeep"),
        ("accent", "cardBase"),
        ("accent", "raised"),
    )
    for fg, bg in pairs:
        rows.append((fg, bg, ratio(p[fg], p[bg]), 4.5))
    return rows


def main() -> None:
    print("colour share (pixels with saturation > 12%)")
    for name in TABS:
        share = saturation_share(name)
        limit = BIG_PICTURE if name == "tab10.png" else HUE_LIMIT
        mark = "ok" if share <= limit else "OVER"
        print(f"  {name:18s} {share:5.2f}%  limit {limit}%  {mark}")
    print("\ncontrast")
    worst = []
    for text, surface, r, floor in contrast_table():
        mark = "ok" if r >= floor else "UNDER"
        print(f"  {text:16s} on {surface:16s} {r:5.2f}:1  floor {floor}  {mark}")
        if r < floor:
            worst.append((text, surface, r))
    print("\nfailures:", worst if worst else "none")


if __name__ == "__main__":
    main()
