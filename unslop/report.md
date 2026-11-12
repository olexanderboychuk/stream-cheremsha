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
