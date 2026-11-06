# UI visual tokens (chrome)

## Decision

All app chrome (native QSS + QML views) draws from one token set:
`src/stream_cheremsha/qml/components/ConnTheme.qml`. Views keep local copies of the
same named roles (they bind per-view properties to the same values), and native QSS in
`ui/main_window.py::_apply_dark_chrome` and `ui/app_styles.py` uses the identical hexes.

- Surfaces: `#141415` page, `#0f0f10` sidebar, `#19191b` card, `#232325` raised,
  `#2a2a2c` hairline, `#3a3a3d` active hairline, `#4a4a4d` strong.
- Ink: `#ededed`, `#a1a1a6`, `#85858b`.
- One accent (amber): `#d9822b` fill, `#e0a45f` ink, `#b8681f` deep, `#8f5216` hairline,
  `#1a1208` ink on the fill.
- Semantics: `#4cc38a` positive, `#e5484d` negative.
- `uiFont` (Geist/Inter/IBM Plex Sans/Segoe UI/DejaVu Sans) for text, `monoFont`
  (JetBrains Mono/Cascadia Mono/Consolas) for every counted figure, the stream clock,
  keycaps, step badges, footer counts.

## Invariants (chrome)

1. No `gradient:` in QML chrome, no `qlineargradient`/`radialgradient` in chrome QSS.
2. Radii: 6 controls, 12 cards, 16 modals; never a pill (`radius: 999`) on a control.
3. Weights 400–500 only; no `font.bold`, no `font-weight: 600+` in QSS.
4. `letterSpacing: 0` everywhere; no uppercase tracked labels.
5. Animations 120–220ms `OutCubic`, opacity/position/color only. Press-scale ≤ 0.98,
   no hover scale, no `Animation.Infinite` (pulse/breathing) in chrome.
6. **Amber marks exactly four things: primary CTA, selection, live state, brand.** Nothing
   else: card icon tiles, data tags (`catColor` in `CheremshaSoundRow`/`CheremshaSoundCard`),
   filter chips, slider fills, keycap borders, focus rings on secondary fields and
   decorative stripes use surface steps (`#19191b`/`#232325`/`#2a2a2c`/`#3a3a3d`/`#4a4a4d`)
   and ink steps. A playing/live stripe is the only chrome element that may turn amber by
   state (`root.playing ? "#d9822b" : "#3a3a3d"`). Slider fill is `#85858b`, handle ink
   `#ededed`, focus ring `#85858b`; hover/focus borders on fields, splitter handles, tiles
   and view-mode toggles use `#3a3a3d`/`#4a4a4d`.
7. Native widgets get their own arrows/indicators from the chevron family
   (`assets/icons/chevron-down.svg` + `chevron-up.svg`, stroke 2.8, `#85858b`) wired in
   `_apply_dark_chrome` for `QComboBox::down-arrow`, `QAbstractComboBox::drop-down`,
   `QSpinBox::up-/down-button` and `::up-/down-arrow`; a checkbox indicator is always
   visible (hairline `#4a4a4d` on `#19191b`).
8. A caption/label is drawn only when it is legible: counts appear when non-zero, preview
   captions require a delegate overlap test and `width > 60 && height > 22`.
9. Platform brand hues (`twBar`/`ytBar`/`tkBar`/`kkBar`) are data hues, muted; they
   never carry chrome decoration.

## Out of scope

`src/stream_cheremsha/overlays/*` and `src/stream_cheremsha/docks/*` generate the OBS
browser-source output (widget overlays, viewer-facing docks). Their neon/glow/pill
styling is product content and is deliberately NOT bound to these tokens. Widget
overlay flashiness (glow, particles, CRT, glitch, shake) defaults off.

## Reuse

The palette propagation scripts live in `scratch/shots/recolor.py` (QML) and
`scratch/shots/recolor_py.py` (native QSS). Re-run them when a new view is added from a
template that carries the old violet/teal ramp. `recolor_py.py` imports `recolor.py`,
which re-runs the QML map pass; it is idempotent (old hexes are keys, new ones are not).
