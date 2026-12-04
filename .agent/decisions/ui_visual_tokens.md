# UI visual tokens (chrome)

## Decision

All app chrome (native QSS + QML views) draws from one token set:
`src/stream_cheremsha/qml/components/ConnTheme.qml`. Python reads the same file through
`ui/palette.py` (`palette() -> dict[name -> #rrggbb]`), so the native QSS and the footer status
dots cannot drift to a second palette. Views do not keep local copies of raw hexes: every chrome
colour is a `ConnTheme.*` binding, and every QSS string is built from `palette()`. A hex that
happens to *equal* a token is not a binding: it freezes the ramp, so the gate is value-equality,
not name-matching. Data presets (ColorPicker presets, `catColor()` pairs, viewer-facing overlay/html
strings, `c(...)` widget defaults) keep raw hexes on purpose; they are allowlisted by file in
`tests/test_palette_drift.py`, and inside the chrome files they are exempted only inside a named
`// data:start: <what>` .. `// data:end` region — `tests/test_palette_bindings.py` gates both.

- Warm graphite ramp: `base #151413` page, `sidebar #100f10`, `cardBase #1c1a19`, `raised #262423`,
  `fieldBg #1a1918`, structural hairline `cardEdge #2b2927`, interactive outline `cardTop #4b4846`,
  focus ring `focusRing #8f8c8a` (the muted ink). Surfaces separate by tone step, never by a
  border **and** a fill step.
- Two text greys, far apart (1.78× in luminance): `ink #ededed`, `ink2 #b9b6b4` (9.1:1 on base),
  `muted #8f8c8a` (5.5:1). No third grey. Floors: `ink` ≥ 7:1, `ink2`/`muted` ≥ 4.5 on any surface.
- One accent (amber, the on-air lamp): `accent #d9822b` fill, `accentInk #e0a45f` as text on dark,
  hover `#c97a24`, press `accentDeep #bd6d22`, ink on the fill `accentFg #1a1208` (6.3:1 rest,
  5.6:1 hover, 4.7:1 press — the press shade is the darkest one that keeps the ink ≥ 4.5).
  **Ring off**: a primary amber button has `border.width: 0` in QML and `border: none` in QSS; the
  colour change is the whole hover/press feedback. No amber hairline token exists.
- Semantics: `positive #4cc38a`, `negative #e5484d`, `negativeOnTint #ef6b70` (red text on its own
  tint, 5.5:1).
- Status pills are the hue-on-dark-tint pair: live amber ink on `pillLiveBg #2a1c10`, positive on
  `pillPositiveBg #172a1d`, `negativeOnTint` on `pillNegativeBg #2c1a20`. Height 20-24, radius 6,
  never above a heading, never a saturated fill with light text.
- Platform identity hues (lightness 55-65, saturation ≤ 45, none outshines amber): TikTok `tkBar
  #66b7b4`, Twitch `twBar #8b7fc7`, YouTube `ytBar #c16767`, Kick `kkBar #6bb86a`; the `*Hi` pair
  equals `*Bar`. Tiles where the tile **is** the platform use the hue at 12% over `raised` as the
  literal `tkTint #2e3634`, `twTint #322f37`, `ytTint #392c2c`, `kkTint #2e362c`.
- Icon ink: one rule — `iconInk #ededed` on dark surfaces, `iconOnAccent #1a1208` on the amber
  fill. A glyph that sits on amber ships as `<name>_ink.svg` with stroke `#1a1208`.
- `uiFont` is the bundled **IBM Plex Sans** (registered at startup by `ui/ui_font.py`) with the
  DejaVu Sans fallback; `monoFont` (JetBrains Mono/Cascadia Mono/Consolas) stays for every counted
  figure, the stream clock, keycaps, step badges, footer counts.

## Invariants (chrome)

1. No `gradient:` in QML chrome, no `qlineargradient`/`radialgradient` in chrome QSS.
2. Radius family: panels `panelRadius` 12, cards `cardRadius` 8, controls/fields/chips
   `fieldRadius`/`buttonRadius`/`chipRadius` 6, keycaps `keycapRadius` 5. No literal radius above
   12, no literal radius outside {5, 6, 8, 12} outside the circle-geometry allowlist; nested radii
   are parent minus margin. Never a pill (`radius: 999`) on a control.
   `tests/test_panel_radii.py` gates this.
3. Weights 400–500 only; no `font.bold`, no `font-weight: 600+` in QSS.
4. `letterSpacing: 0` everywhere; no uppercase tracked labels.
5. Motion is feedback: every `Behavior`/`NumberAnimation` duration in the shared components **and
   in the views and panels the operator touches** (`WidgetsView`, `SoundpadView`, `ActionsView`,
   `ConnectionsView`, `SplashScreen`, `CheremshaModal`, `CheremshaCategoryChip`,
   `CheremshaSoundCard`/`Row`, `SoundpadLibraryPanel`, `PlatformCardsPanel`) is 100-200 ms, one
   `Easing.OutCubic`, press scale `ConnTheme.pressScale`; no entrance animation
   (`Component.onCompleted` / top-level `SequentialAnimation`), no `Animation.Infinite`. Layout
   properties are not animated — a width/height `Behavior` reflows every frame — so bars and cards
   scale from a `transformOrigin`, and the three structural collapse animations are named in
   `LAYOUT_ANIMATION_EXCEPTIONS` and commented at the site. Loaders (`duration: 900` spinners), the
   layout-canvas camera (250 ms) and flash beats are named exceptions.
   `tests/test_motion.py` gates this.
6. **Amber marks exactly four things: primary CTA, selection, live state, brand.** Nothing
   else: card icon tiles, data tags (`catColor` in `CheremshaSoundRow`/`CheremshaSoundCard`),
   filter chips, slider fills, keycap borders, focus rings on secondary fields and decorative
   stripes use surface steps and ink steps. A playing/live stripe is the only chrome element that
   may turn amber by state. A platform hue is a **data/identity** colour, never chrome decoration,
   and never brighter than the amber CTA.
6b. One button language, three shared controls, no local skins: `ConnPillButton` (text and
   icon+text), `CheremshaIconButton` (icon-only, quiet at rest, `active` for the selected state,
   `danger` for destructive, 30/32/40 via `buttonSize`) and `ConnLinkButton`. Heights `controlH` 34 /
   `compactH` 32, radius 6, rest `raised` → hover `btnHover #2b2927` with hairline
   `btnEdge #2b2927` → `btnEdgeHover #4b4846`, press `btnPress #1c1a19` + scale `pressScale` 0.98.
   Primary takes the amber fill with ink `#1a1208`, hover `#c97a24`, press `#bd6d22`,
   `border.width: 0`; `danger` is a secondary button with `negative` label and `negative` hairline
   on hover — a destructive action never gets a red fill. Glyphs are SVG from `assets/icons`
   (`iconName`, or a full `iconSource` URL when the consumer owns it), never text characters; on
   amber they use the `_ink` variant. A `contentItem` is never anchored to `parent` (the Control):
   the Control positions the contentItem, and anchors on it slide the label; center inside a filler.
   Views compose these controls; `tests/test_primary_button.py` fails a chrome QML file that paints
   `accentBtnPress` itself or declares its own `component …: Button { … }` (the red `DangerButton`
   in `DonationsView` is the named exception).
6c. One switch: `CheremshaSwitch` (native `ui/cheremsha_switch.py` paints the same shape),
    40x22, radius 6, knob 14, off = `raised`/`divider` with ink knob `#ededed`, on = amber fill
    `#d9822b` + knob `#1a1208`, **no ring at rest** — the `focusRing` hairline is the only border
    the fill carries, and only on keyboard focus; plain settings toggles use `positive` as the on
    colour (`onColor`), live/on-air toggles keep amber. Keep the 6-arg `drawRoundedRect` overload
    out of the paint body — it segfaults in this class's paint event (`drawRect`/`drawEllipse`
    are the safe forms).
6d. Every chrome glyph is an SVG icon (`components` resolve
    `Qt.resolvedUrl("../../assets/icons/x.svg")`): no `☰ × ↻ → ••• ⌄ ↑ ↓ + − ✕ ✓ ▾ ← ⌕`
    text characters. `×` used as multiplication inside data strings (`1080 × 1920`) stays.
7a. Keycaps: 12-13px **mono** on `cardBase`, hairline `cardEdge`, radius `keycapRadius` 5, never a
    fill, never a ring (`CheremshaKeycap.qml` is the QML body; `QLabel#onAirKeycap` in the QSS is
    its twin). A keycap shows the key when a hotkey exists and the assign affordance
    (`Призначити` / `Assign`, muted on `raised`) when it does not — `Actions` binds platform
    events, not keys, so the live action has no key until the user binds one.
7b. Native widgets get their own arrows/indicators from the chevron family
   (`assets/icons/chevron-down.svg` + `chevron-up.svg`, stroke 2.8, `muted`) wired in
   `_apply_dark_chrome` for `QComboBox::down-arrow`, `QAbstractComboBox::drop-down`,
   `QSpinBox::up-/down-button` and `::up-/down-arrow`; a checkbox indicator is always visible
   (`cardTop` outline on `fieldBg`).
7c. Keyboard focus is always visible, and the ring must clear 3:1 against the surface it lands on
    (WCAG 1.4.11): on dark surfaces the ring is the 1-2px `focusRing #8f8c8a` hairline (4.6:1 on
    `raised`, 5.5:1 on `base`); on an amber fill (primary CTA, the ON switch, the playing pad) the
    ring is the dark ink `accentFg #1a1208` (6.3:1 on `accent`) — a light ring on amber measures
    1.14:1 and is invisible. QML reads `visualFocus`, QSS uses `:focus { border-color: … }`;
    `outline:` is not a focus ring in QSS (the widget styles ignore it) and amber is never focus.
7d. Checkbox and radio indicators are 18px on `fieldBg` with a `cardTop` hairline; the checked
    state keeps the hairline and adds the SVG glyph — `assets/icons/check.svg` and
    `assets/icons/radio_dot.svg` — never a font glyph, a Unicode `✓` or a filled amber box.
7e. `CheremshaModal` sizes to its body: `Math.max(260, min(parent.height - 48, body + 44))` — a
    short confirm dialog hugs its content, a long form caps at the viewport. It enters at
    `scale: 0.98` and exits at `0.99`: a 460px panel scaling from below 0.98 moves too much of the
    screen for a 170 ms transition.
8. A caption/label is drawn only when it is legible: counts appear when non-zero, preview
   captions require a delegate overlap test and `width > 60 && height > 22`.
9. Platform brand hues (`twBar`/`ytBar`/`tkBar`/`kkBar`) are data/identity hues, muted; they
   never carry chrome decoration.
10. Charts: one hue per chart — the screen's main series takes `accent`, platform series take the
    platform hue, comparison/reference series take `muted`; 3-5 horizontal gridlines at `cardEdge`;
    no legend for a single-series chart; axis text 12px `muted`. The 3-class analytics event-dot
    palette (graphite gift/join/cheer, green follow/member, one amber sub/raid/superchat) stays.
11. The signature element is the 44px **on-air strip** (`ui/on_air_strip.py`, `QFrame#onAirStrip`)
    at the foot of the sidebar: live dot, connected channel, uptime, the live keycap. Idle states
    read as words (`ПОЗА ЕФІРОМ` / `Не підключено канал`), never as a dash, a spinner or a skeleton.

## Out of scope

`src/stream_cheremsha/overlays/*` and `src/stream_cheremsha/docks/*` generate the OBS
browser-source output (widget overlays, viewer-facing docks). Their neon/glow/pill styling is
product content and is deliberately NOT bound to these tokens. Widget
overlay flashiness (glow, particles, CRT, glitch, shake) defaults off. The saturated brand SVGs
(`assets/twitch.svg`, `assets/youtube.svg`, `assets/tiktok.svg`, `assets/kick.svg`) are viewer-facing
and stay untouched; chrome uses `assets/icons/platform_*.svg`.

## Reuse

The palette propagation scripts live in `scratch/shots/recolor.py` (old violet/teal ramp → graphite)
and `scratch/shots/recolor2.py` (cold graphite → warm graphite ramp, radius collapse). Re-run them
when a new view is added from a template that carries an old ramp. `recolor_py.py` imports
`recolor.py`, which re-runs the QML map pass; it is idempotent (old hexes are keys, new ones are
not). `scratch/shots/chrome_census.py` reports the census (distinct hexes, radii outside the
family, durations outside the band) that the tests gate.
`scratch/shots/premium_sheet.py` renders every native control state (rest / checked / disabled /
focus / primary) and `scratch/shots/premium_qml.py` the QML control language (buttons, switches,
sliders, keycaps, chips, play, links, modal) as PNGs in `scratch/shots/out/` — the visual audit
surface for a chrome change.
