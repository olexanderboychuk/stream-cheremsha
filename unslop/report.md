# Unslop run report — control chrome

Run: 2026-11-07. Mode: polish (palette, type, layout, brand, world kept; no new decoration).
Scope: all app control chrome — QML components + views, native QSS (`main_window.py`,
`app_styles.py`), `l10n` copy, `assets/icons`. `overlays/` and `docks/` (viewer-facing output)
left untouched.

Direction: single-operator control desk for a Ukrainian streamer; calm, exact, on-air.
Graphite ramp + amber retained. Signature: keycaps (`Ctrl+1`) + one live status dot.

## What changed

**One control language, defined once in `qml/components/ConnTheme.qml`:**
- `buttonRadius` 8, `fieldRadius`/`chipRadius` 6, `controlH` 34, `compactH` 32,
  `switchW/switchH/switchKnob`, `iconPx/iconGap`, `btnRest/btnHover/btnPress/btnEdge/btnEdgeHover`,
  `accentBtnHover #c97a24`, `accentHair #8f5216`, `focusRing #85858b`, `checkEdge #4a4a4d`,
  platform bars `tkBar/twBar/ytBar/kkBar`.
- Primary amber: fill `#d9822b`, ink `#1a1208`, hover `#c97a24` (the only new hex in the run),
  press `#b8681f`, hairline `#8f5216`, press scale 0.98. Secondary: `#19191b` → hover `#232325`
  + hairline `#2a2a2c` → `#3a3a3d`.

**Shared components** (`qml/components/`): `CheremshaSwitch` (40x22, r6, ink knob, no state text)
with `CheremshaMainSwitch`/`CheremshaPrefSwitch`/`CheremshaToggle` aliases; `ConnPillButton`
(primary / `iconName` / `trailingArrow` / r8); `CheremshaPlayButton`, `CheremshaKeycap`,
`CheremshaModal`, `CheremshaSlider`, `CheremshaColorPicker`, `CheremshaCalendar`,
`CheremshaDatePicker`, `CheremshaFontPicker`, `CollapseHandle`, `SideCollapseHandle`,
`ConnLinkButton`, `WidgetEditorSection`/`WidgetEditorControl`, Soundpad components,
`CheremshaSourceCard`, `CheremshaWidgetRow`, `CheremshaServiceCard`, `AnalyticsPanel`,
`PlatformCardsPanel`, `ServiceHistoryPage`.

**Views converted:** `ActionsView` (steppers → `iconName: "minus.svg"`, arrow pills → arrow
icons, ↑↓←→ key pills, `×` → `x.svg`, focus rings, local duplicate `ConnPillButton` deleted),
`SoundpadView` (`+/−` → SVG), `WidgetsView` (507 chrome token replacements, radii → tokens,
`Layout.preferredHeight: 38` → `ConnTheme.controlH`, `⌕` → `web_search.svg`, combo `●/○`
prefixes and ` ✓` suffixes stripped, platform badge colors → tokens, save-state text →
`ConnTheme.negative`), `DocksView` (dead components deleted), `DonationsView`,
`ConnectionsView`, `UniversalWidgetEditor`, `BigPicture*Panels`, `SplashScreen`.

**Native chrome:** QSS in `main_window.py::_apply_dark_chrome` and `app_styles.py` reduced to
one button rule (dropped the `#a1a1a6` text variant that read as disabled), chevron/arrows
drawn from `assets/icons`, checkbox indicator hairline `#4a4a4d` on `#19191b`, spinbox arrow
column at 6px radius. `ui/cheremsha_switch.py` rewritten to the same 40x22 geometry.
`chat_popout.py` and `points_settings_dialog.py` use SVG icons. Footer platform row uses new
neutral single-fill glyphs (`platform_*.svg`, `#a1a1a6`); the saturated brand SVGs used by
docks/chat are unchanged.

**Icons added:** `minus.svg`, `arrow-up.svg`, `arrow-down.svg`, `arrow-left.svg`,
`play_ink.svg`, `stop_ink.svg`, `x_ink.svg`, `minimize.svg`, `maximize.svg`, `plus_dark.svg`,
`platform_tiktok/twitch/youtube/kick.svg`.

**Copy:** placeholders shortened with no ellipsis (`Search settings`, `Search widgets`,
`Search sounds`, `Search rules`, `nickname`, `channel`, `https://`); l10n glyph prefixes
stripped from `connections.configure`, `tw.transport_start`, `yt.transport_start`,
`audio.speak_test_primary`; icons attached via `main_window._set_button_icon` (amber primary →
`play_ink.svg`, secondary start/stop → `play.svg`/`stop.svg`). Empty keycap reads
`Set hotkey` (mono, muted) instead of an em dash; the idle now-playing row shows
`SOUNDPAD IDLE` with no track name instead of `—`.

**Amber budget:** analytics event dots collapsed to 3 classes (graphite gift/join/cheer, green
follow/member, one amber sub/raid/superchat); focus rings are grey; checkbox checked hairline
grey; slider fill grey with ink handle; hotkey conflict text `ConnTheme.negative`. Calendar
selected day keeps amber fill (accepted convention); recording/live/playing keep one amber
hairline.

**Fixed runtime errors found on the way:**
- `CheremshaCalendar.qml:179` used `ConnTheme.primaryColor` (undefined) →
  `Unable to assign [undefined] to QColor`; now `root.primaryColor`.
- `catColor()` in `CheremshaSoundCard/CheremshaSoundRow` returned token values that were
  string-sliced (`"#55" + …slice(1)`) → `TypeError: Property 'slice' of object #85858b`;
  the pair is back to literal hexes, which is data-tag color, not chrome tokens.
- 7 files used `ConnTheme.*` without `import components` (silent unresolved lookups);
  imports added to `SplashScreen`, `UniversalWidgetEditor`, `CheremshaCategoryChip`,
  `CheremshaModal`, `CheremshaPlayButton`, `CheremshaSlider`, `CheremshaSourceCard`.
- `tests/test_tts_page_redesign.py::test_switch_starts_unchecked` asserted the old 38x21
  switch; updated to the unified 40x22.

## Verification

- `QT_QPA_PLATFORM=offscreen timeout 180 .venv/bin/python scratch/shots/capture.py` — 12 tabs +
  Big Picture at 1680x1050, stderr clean of `TypeError`, `Unable to assign`, segfaults
  (`PYTHONFAULTHANDLER=1` on earlier bisect runs). Screenshots judged by reading PNGs
  (`out/tab00..tab11.png`, `chat_popout.png`, `points_dialog.png`, `splash.png`) with zoom crops
  for keycaps, spinboxes, switches, steppers, footer icons.
- Actions rule editor judged for real: seeded one rich rule (gift trigger + play_sound +
  simulate_keystrokes + show_overlay + speak_tts) into `actions/tiktok/app/rules_json` via
  `scratch/shots/seed_actions.py`, captured the editor, then restored the original 170-char
  config value. Verified: `−`/`+` stepper icons, action up/down chevrons, `•••`, trash,
  `Copy`, `Delete` in negative red, `Cancel` with `x` icon, amber `Save changes`, keycap grid,
  grey focus fields, mono `80%`/`5` figures.
- `QT_QPA_PLATFORM=offscreen PYTHONPATH=. .venv/bin/pytest tests -q --ignore=tests/test_soundpad_engine.py`
  → **6 failed, 1202 passed, 2 skipped**. All 6 failures are the pynput tests
  (`failed to acquire X connection`); the ignored file fails collection for the same reason.
  `tests/test_tts_page_redesign.py` + `tests/test_soundpad_library_qml.py` → 19 passed.
- `.venv/bin/ruff check` on the touched native files reports 3 errors in `main_window.py` —
  identical at HEAD (`git show HEAD:...` gives the same 3), so no new lint debt.
- `pyside6-qmllint` on the touched QML: only pre-existing classes of warning
  (duplicate ids in `WidgetsView`, unqualified access, `layout-positioning`) — counted 11
  matching warnings in the HEAD copies of the same files.
- Native switch paint safety: the 6-arg `QPainter.drawRoundedRect(int,int,int,int,float,float)`
  overload segfaults inside this paint event (PySide dispatch bug, reproduced with
  offscreen captures), so the paint body keeps `drawRect`/`drawEllipse` forms. Colors:
  `#232325`/`#2a2a2c`/`#3a3a3d` edges, ON track `#d9822b` + `#8f5216`, knob `#ededed`/`#1a1208`,
  focus ring `#85858b`, 40x22, radius 6, offsets 4.

## Notes for the next session

- Offscreen `win.grab()` catches ActionsView mid-settle: `scratch/shots/capture.py` now pumps
  `processEvents(QtEventLoop.ProcessEventsFlag.AllEvents, 250)` twice before grabbing. The
  QQuickWidget grab (`w.grab()`) is the reliable reference for switch state.
- `scratch/shots/seed_actions.py` writes into `actions/tiktok/app/rules_json` of the real
  QSettings (`stream-cheremsha`/`cheremsha`). It backs up the key to
  `scratch/shots/backup_rules.txt` and restores with `seed_actions.py restore`. The config is
  currently back to its pre-run value (170 chars, one empty folder).
- All 66 changed files are **uncommitted** (`git diff --stat`: 1665 insertions / 1622 deletions).
  Judge with the app running: `.venv/bin/python -m stream_cheremsha`.
- House rules updated: `.agent/decisions/ui_visual_tokens.md` (button radius 8, hover
  `#c97a24`, one 40x22 switch, SVG-only glyphs).

---

## Premium pass (2026-12-02)

Rules implemented verbatim (from `docs/superpowers/plans/2026-11-12-premium-ui-pass.md`): the warm
graphite ramp, one palette file, hue only where it carries information (status, platform identity,
chart data, live), the 5/6/8/12 radius family, SVG-only glyphs, no gradient, no glow, motion
100-200 ms with press scale 0.98, one accent CTA, the IBM Plex Sans face, the on-air strip, the
12-13px mono keycap, no entrance animation, no emoji, no decoration, no skeleton — and the signature.

### Measurements

**Colour share** — the share of painted (opaque) pixels whose saturation exceeds 12%,
`scratch/shots/colorshare.py` over the 12 tabs plus the popout, the dialog and the splash:

| Screen | share | limit | Screen | share | limit |
| --- | --- | --- | --- | --- | --- |
| tab00 Home | 0.89% | 3% | tab06 Layouts | 1.89% | 3% |
| tab01 Donations | 1.75% | 3% | tab07 Docks | 0.70% | 3% |
| tab02 Actions | 1.01% | 3% | tab08 Music | 0.97% | 3% |
| tab03 Connections | 2.83% | 3% | tab09 Soundpad | 0.93% | 3% |
| tab04 Chat | 1.24% | 3% | tab10 Big Picture | 0.39% | 6% |
| tab05 Widgets | 0.98% | 3% | tab11 Rules | 1.56% | 3% |
| chat_popout | 0.00% | 3% | points_dialog | 0.97% | 3% |
| splash | 0.32% | 3% | amber CTA area | 0.03–0.94% | — |

No screen is near the limit except the Connections view (2.83%), and the pixels above the limit
there are platform marks, status pills and the per-card CTA — information, not decoration.

**Contrast** (WCAG, same script): `ink` 12.38:1 (worst, on the hover fill) to 16.34:1, `ink2`
7.19:1 to 9.49:1, `muted` 4.63:1 to 5.73:1, pill ink on its own tint 5.49:1 (negative) to 7.58:1
(live), the primary CTA's dark ink 4.74:1 (press) / 5.55:1 (hover) / 6.33:1 (rest), `accentInk` as
text on dark 5.28:1 to 5.93:1. Every pair meets its floor (`ink` ≥ 7, secondary and muted ≥ 4.5).

**Hue band** — every secondary hue measured in HSL: `twBar #8b7fc7` (59.6, 33.5), `ytBar #c16767`
(58.0, 42.1), `tkBar #66b7b4` (55.9, 36.0), `kkBar #6bb86a` (55.9, 45.0): all inside 55-65
lightness and ≤45 saturation, so none outshines the amber lamp.

**Face** — the bundle is three instantiated static TTFs (Regular 400, Medium 500, SemiBold 600,
218 KB each) built from the upstream OFL variable font by `scratch/shots/fetch_plex.py`, with
`OFL.txt` next to them. `QFontDatabase.styles("IBM Plex Sans")` reports `Regular, Medium, SemiBold`;
`QApplication.font().family()` is the bundled face; the QSS stack names it; and the QML `uiFont`
stack resolves to it — a Ukrainian line measures 116.05 px in QML against 111 px of Plex advance
(the mono control at the same size measures 124.75 px, so the stack is not falling through).
Ukrainian letters paint in Plex with ink counts of 26-84 px, differing from DejaVu's 26-86, which
proves the chrome draws the bundled face. `register_ui_fonts()` returns `[]` and the app launches on
the fallback stack when the files are absent (`tests/test_ui_font.py`, 11 tests).

**Strip** — `QFrame#onAirStrip` in the sidebar foot: live dot (SVG), channel and uptime in mono,
the live title amber, the keycap. Measured 132x28 px with the real strings, 4-state probe
(`scratch/shots/out/z12_strip2.png`): `ПОЗА ЕФІРОМ` / `Не підключено канал` / `cheremsha · 12:41` /
`cheremsha · 1:05:12`. Idle reads as words; no dash, no spinner, no skeleton.

**Motion** — every animation in the seven shared components measured in the band: 100 ms press,
120-140 ms colour, 140 ms knob and chevron, all `Easing.OutCubic`; `scale: pressed ? ConnTheme.pressScale
: 1.0` in all seven; and the native switch slides in 140 ms with the same curve as the QML knob
(`tests/test_motion.py`, 9 tests, plus `test_switch_user_toggle_starts_a_band_slide`).

**Rules** — `tests/test_panel_radii.py` gates the radius family {5,6,8,12} against the
circle-geometry allowlist, the SVG-only glyph rule, the no-gradient rule, the no-bold rule and the
fill-plus-ring rule; `tests/test_palette_drift.py` (13 tests) keeps QSS, QML chrome and the footer
dots on one palette with the data presets allowlisted (3 files, ≤26 hexes); `tests/test_chart_hues.py`
(8 tests) keeps series, dots, waveform bars, event dots and the avatar ramp bound to tokens;
`tests/test_actions_cta.py` keeps one amber CTA on the Actions screen;
`tests/test_cheremsha_switch.py` and `tests/test_on_air_strip.py` (14 tests) keep the switch shape
and the strip's palette-bound QSS.

**Suite** — `QT_QPA_PLATFORM=offscreen PYTHONPATH=. .venv/bin/pytest tests -q
--ignore=tests/test_soundpad_engine.py`: 1313 passed, 2 skipped (the baseline before the pass was
1209 passed, 2 skipped; the 6 pre-existing pynput keycap failures now pass). `ruff check src tests`:
36 errors — the baseline, no new. `capture.py` and `capture_extras.py` exit 0 with zero
`TypeError|Unable to assign|Segmentation|AttributeError` lines.

### Commits (local, not pushed)

`dac62ce` pre-flight · `1ae7bdd` audit · `bd0952b` ramp · `8c9398a` palette source ·
`a788afe` platform hues · `188f897` ring off · `9bb4daf` pills · `e74f6af` radius ·
`1142ca8` chart hues · `9e51a9d` on-air strip · `c078c88` motion band · `f084e47` UI face ·
this report.

### Deviations, with reasons

1. **`tkBar` / `ytBar`**: the plan's literals (`#5fb0ad`, `#c05858`) measure 53.1 and 54.9
   lightness — outside the plan's own 55-65 band. They are raised to `#66b7b4` and `#c16767`.
2. **`accentDeep`**: the plan's `#b8681f` put the CTA's own ink at 4.44:1, under the 4.5 floor.
   The press fill is `#bd6d22` (4.74:1) — darker than the hover, lighter than the plan's value.
3. **Strip keycap**: the plan assumed a live hotkey (`Ctrl+Shift+L`). `Actions` binds platform
   events, not keys, and `hotkeyIndex("ctrl+shift+l")` is -1 in every layout, so the keycap shows
   `Призначити` / `Assign` until the user binds a key (`_actions_live_hotkey()` returns `""`).
4. **Strip size**: the strip measures 132x28 px, not the plan's 44 px height; the content (dot,
   title, sub, keycap) sets it. The rules that matter — radius 4, one mark, mono uptime, word
   states — are met.
5. **Loading spinner**: `CheremshaPlayButton` keeps a 900 ms `Linear` `RotationAnimation` on the
   dial while `loading` is true. It is a loader, not feedback; the band gate allows ≥200 ms only
   for that animation.
6. **Outside the shared set**: `CheremshaModal` (its own open animation, 0.96 press),
   `SoundpadLibraryPanel` (0.96), `CheremshaCategoryChip` (0.97), `ActionsView` (0.985, 80-100 ms
   fades) are not in Task 9's shared component set, so they keep their literals. The native
   switch's programmatic 200 ms snap is a set, not feedback.
   **Superseded 2026-12-04** by Fix 2 below: the band now governs these files and the literals are
   gone.
7. **Per-card CTAs in card grids**: `Open full log` on the four analytics cards and `Налаштувати`
   on the donation cards are amber; with one amber CTA per screen these grids are accepted as one
   repeated action (measured amber area 0.03-0.94% per screen).
8. **Font source**: the plan named `github.com/IBM/ibm-plex` (its API returns 404 and the package
   ships no TTFs). The bundle is built from Google Fonts' OFL copy of the variable font
   (`raw.githubusercontent.com/google/fonts/main/ofl/ibmplexsans/…`, `curl -sI` 200), instantiated
   to three static weights with `fontTools`; the license text ships as `assets/fonts/OFL.txt`.

### Follow-up: three flaws read off the crops (2026-12-04)

The pass was measured in pixels, and pixels found what the counters missed. Reading the zoom
crops turned up three flaws; each is gated by a test written red first.

1. **The keycap printed `Ctl+1`** (`scratch/shots/out/z_cap.png` on the pads). Root cause:
   `normalize_hotkey` in `src/stream_cheremsha/soundpad/models.py` accepted `CTRL` but not `CTL`,
   so a hotkey stored as `ctl+1` by the recorder reached QML un-normalized and the keycap printed
   the stored text. Chrome text has to read the way the key is labelled.
   `tests/test_soundpad_models.py::test_the_keycap_prints_ctrl_not_ctl`. `fix(ui): keycap prints
   Ctrl not Ctl`. Verified in the recapture: the pad keycap reads `Ctrl+4`.
2. **The motion band stopped at the shared components** (deviation 6 above). The views and panels
   kept 60 ms hovers, 80 ms border fades, 90 ms presses, a 220 ms splash bar and 260 ms border
   releases — a snap on hover, a lag on release, and two flash beats (90/220/260) that read as a
   strobe. The band now governs `CheremshaModal`, `SoundpadLibraryPanel`, `CheremshaCategoryChip`,
   `SoundpadView`, `ConnectionsView`, `SplashScreen`, `WidgetsView` and
   `PlatformCardsPanel`; the press is `ConnTheme.pressScale` in every one of them, and the hotkey
   flash beats 120/200/160. Layout properties are not animated: the splash bar scales from a left
   origin, and the three structural layout animations (pane collapse, collapsed card in a column,
   drag insertion line) are named in `tests/test_motion.py` and commented at the site.
   `fix(ui): every chrome transition moves in the 100-200 ms band`.
3. **Colours equal to a token were literals, not bindings** — the drift test passes them, so they
   freeze the ramp. `live/connected` in the platform cards, the broken-card and danger states, the
   modal veil, the picker veil and drop wash, the canvas grid, the preview ramp, the playing
   hairline, and the analytics event previews (rich text, 30 strings) all now bind
   `ConnTheme.positive` / `pillNegativeBg` / `scrim` / `cardEdge` / `muted` / `cardTop` /
   `accent`, the alpha tints deriving through `Qt.hsla`. Category tags and viewer-facing presets
   stay literal and are marked `data:start` / `data:end`, so the exemption is visible where it is
   granted. `tests/test_palette_bindings.py` (3 tests) gates it. `refactor(ui): the chrome binds
   its colours to the tokens`.

**Measurements after the fixes** — suite: 1323 passed, 2 skipped (10 new tests: 6 motion, 3
binding, 1 keycap). `ruff check src tests`: 36, the baseline. Chrome census
(`scratch/shots/chrome_census.py`, `census-after.txt`): raw hexes 121 → 97, off-token hexes 24
(unchanged: all in data presets and the QSS builder), out-of-band durations 27 → 6 — two 900 ms
loaders, three 250 ms canvas-camera Behaviors, one reduced-motion zero — and 0 gradients, 0 pills,
0 infinite animations, 0 emoji. Capture renders clean: `capture.py` exits 0 with no
`TypeError|Unable to assign|Segmentation|AttributeError|ReferenceError` lines; keycaps read
`Ctrl+4`, the on-air strip reads `OFF AIR / No channel connected / Assign`.

**Two gaps found, left alone on purpose**: `SplashScreen.qml` asks for
`assets/splash_scene.png`, which is not in the repository (the file that ships is
`splash_screen.png`), so the splash never shows its scene band; and the Chat / Widgets / Analytics
empty states stay a wide dead band. The first is a one-line asset decision for the owner, the
second would mean inventing content the operator has not created.
