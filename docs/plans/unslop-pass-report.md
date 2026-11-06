# Unslop pass — Stream Cheremsha

Scope agreed: app chrome only (native shell + QML views). `overlays/` is the product's
OBS output and was deliberately left alone.

## 1. Direction

**What the product is:** a desktop control desk for Ukrainian live streams — platform
connections, chat, donations, widgets, soundpad, automation rules, OBS control.
The subject is *being on air*: a studio with a lamp that lights when the stream runs.

**Persona:** engineer + broadcaster. The screen is read as a status board: live values,
event feed, switches. Density is a feature.

**North star:** a night-studio control desk. Graphite surfaces, one warm tungsten lamp.
Quiet when idle, one thing lit when live.

**House rules (now enforced in code):**
- Flat surfaces with 1px hairlines. Shadows used only for popovers/modals.
- Radius by size: 6 for controls, 12 for cards, 16 for modals; never a pill.
- Weights 400–500. Hierarchy from size and ink colour, never from weight.
- Zero letter-spacing, no all-caps labels, no `font.bold`.
- Motion: 140–220ms `OutCubic`, opacity + position only. Press-scale ≤ 0.98, no hover
  scale, no infinite pulse animations.
- One accent per view; semantic colours (green/red) reserved for state, never decoration.

**Signature:** mono keycaps in every hotkey slot, and **one amber on-air dot that is lit
only when a stream is live**. Idle screens carry no accent at all — that is the tell.

## 2. Tokens (single source: `qml/components/ConnTheme.qml`)

Graphite ramp: page `#141415`, sidebar `#0f0f10`, card `#19191b`, raised `#232325`,
hairline `#2a2a2c`, active hairline `#3a3a3d`, strong `#4a4a4d`.
Ink: `#ededed` primary, `#a1a1a6` secondary, `#85858b` meta.
Accent: `#d9822b` fill, `#e0a45f` ink, `#b8681f` deep, `#8f5216` hairline, `#1a1208` ink
on the amber fill. Semantics: `#4cc38a` positive, `#e5484d` negative.
Type scale: title 28, card title 15, body 14, secondary 12, metric 22, status 12.
Font roles: `uiFont` = Geist/Inter/IBM Plex Sans/Segoe UI/DejaVu Sans; `monoFont` =
JetBrains Mono/Cascadia Mono/Consolas, used for every counted figure, the stream clock,
keycaps, step badges, footer counts.
The violet/teal family is gone from all views; platform identity hues stay muted
(`twBar`/`ytBar`/`tkBar`/`kkBar`) because they are data, not chrome.

## 3. Passes, in order

### Tokens
- Rewrote `_apply_dark_chrome` (QSS) in `ui/main_window.py` on the ramp: flat fills,
  hairline borders, amber primary/stop/quiet buttons, amber slider + checkbox, neutral
  scrollbars, mono `footCntVal` and `audioValueBox`, no gradient, no tracking, weights
  400–500.
- `ui/app_styles.py` rewritten: dialog gradient deleted, group boxes flat, control radii
  6, primary button amber fill with dark ink.
- Mass palette propagation over every QML file (`scratch/shots/recolor.py`, ~259 hexes
  mapped + hue-ramp conversion) and over the native files
  (`scratch/shots/recolor_py.py`: `main_window.py`, `docks_window.py`,
  `settings_window.py`, `soundpad_dock.py`, `widget_editor_window.py`, `sidebar.py`,
  `tray.py`).
- Every icon recolored: 100 files under `assets/nav/`, `assets/icons/`, `assets/metrics/`
  → `#85858b` stroke. Play/stop glyphs solid; added
  `stop_onair.svg` (dark glyph for the amber playing state).
- Icon family contract preserved: all chrome SVGs restored to the family stroke widths
  (`1.8` standard, `2.8` for chevron-down) — the recolor script had briefly flattened
  them to 1.5, which broke `tests/test_tts_page_redesign.py::test_tts_icon_family_shares_one_visual_system`.
- Radii normalized app-wide; every `radius: 999`/pill `radius: 12–14` on controls → 6.
- `font.bold` / DemiBold / 600–800 weights → `Font.Medium` / 500; `font-weight: bold` in
  QSS → 500.
- Added the `monoFont` / `uiFont` tokens and switched mono call sites to the token.

### Structure & layout
- Home (`ConnectionsView.qml`) composed as one surface: 37% platform cards / 63% live
  analytics on a splitter, neutral hairline handle, chevron handle instead of a pill.
- Big Picture keeps real desktop proportions: platforms 24 / chat 46 / analytics 30.
  `QQuickWidget` reports a zero size hint, so the panels also carry minimum widths
  (300 / 340) and the chat host 520 — without them the split collapsed and the chat
  took the full width, leaving both panels as empty black bands.
- Sidebar 256px, 34px rows; Settings nav 232px with 38px rows, selection as a flat
  raised row with amber ink (no gradient, no wash).
- Metric tiles (`AnalyticsPanel` `MetricTile`) reduced to 56px, radius 6, mono 18px
  figure with a 16px quiet icon — a caption line, not a glowing tile.
- Settings group boxes flat, title ink muted, radii 12.

**Composition (found from screenshot review, not from code):** every sparse page was
recomposed as a whole view — cards bound to the height they have to fill, headers added
where content floated on bare background, empty states centred in the space they own.

- **Music** (`_build_music_tab`): title block, a Now-playing card (key line + value), a
  Queue card with a real header (`Queue` + live count) and the list on a card surface;
  the empty hint is a stacked page inside the list area (`QStackedLayout`), swapped by
  `_refresh_music_tab_async` when data arrives. Five new l10n keys
  (`music.subtitle`, `music.now_playing`, `music.now_empty`, `music.queue_title`,
  `music.queue_empty`).
- **Chat** (`_build_chat_tab`): title block, toolbar on a card, the log in a card with
  the empty hint as a stacked overlay (`_update_chat_empty_state` on document change).
  Two new keys: `chat.subtitle`, `chat.empty_hint`. Reparenting for Big Picture keeps
  the toolbar under the title and the view inside the card.
- **Layouts** (`WidgetsView.qml`): the browser item fills the page and the grid rows
  share the spare height (`rows` / `cardHeight` computed from `layoutGridHost.height`),
  so one layout plus the create card read as a complete grid; the scene preview scales
  into the taller card.
- **Actions** (`ActionsView.qml`): the builder column tracks the viewport height and the
  onboarding card fills it, with a spacer pair centring the action block (the card
  floated at the top of a half-empty pane before).
- **Widgets** (`WidgetsView.qml`): the empty gallery hint floats over the centre of the
  gallery card instead of sitting at its bottom edge.
- **Settings** (`_build_settings_tab`): section cards capped at 880px and left-aligned —
  one form column with a clean right margin instead of a card stretching to 1000px.
- **Home** (`PlatformCardsPanel.qml`): the platform accent stripe is inset past the
  corner radius (`cardRadius + 2`), so a straight edge no longer paints outside the
  rounded corner; the four `_status_*` fields start empty (the "—" placeholder is gone)
  and the footer tooltip falls back to the localized "Disabled" label.

### Copy
- `ui.brand_tagline` = "Керування живими стрімами / Live stream control desk" (product
  line, not a slogan) and is now passed to the splash.
- Live state is "Ефір / Live" (`connections.status_live`), footer platform line and
  `connections.system_ok` rewritten to plain statements.
- `actions.min_price` + new `actions.coins_unit` — coin amounts without emoji.
- Soundpad strings de-shouted: "Now playing", "Playing", "Soundpad idle".
- Widget-editor back button localized (`widgets.common.back`).
- Deleted the gallery promo strip keys (`widgets.gallery.promo_title`,
  `widgets.gallery.promo_sub`) and its UI; the strip's counts survive as one mono
  caption line in `WidgetsView.qml`.

### Type
- Page titles 28px/500; card titles 15px/500; every uppercase tracked label removed;
  `letterSpacing` = 0 everywhere (QML + QSS).
- Counted figures, the 22px stream clock, keycaps, step badges and footer counts use
  `monoFont`.

### Motion
- Removed every hover-scale, glow ring, accent wash and `accentFlow` shimmer:
  `CheremshaCategoryChip`, `CheremshaKeycap`, `CheremshaSoundCard`, `CheremshaSoundRow`,
  `SoundpadLibraryPanel`, `CheremshaSourceCard`, `CheremshaServiceCard`,
  `CheremshaWidgetRow`, `CheremshaModal` gradient signature line, `SideCollapseHandle`.
- All `Animation.Infinite` pulses deleted (sound card, sound row, hotkey listening,
  now-playing). Status is shown by state, not by breathing.
- Kept: 120–220ms `OutCubic` state animations, press-scales, 97→100% entrance fades on
  page navigation.

### Details
- Primary buttons: flat amber fill, dark ink `#1a1208`, amber hairline.
- Selection roles: sidebar strip, slider sub-page, checkbox, settings nav row, dock
  status pill (amber fill + dark ink when enabled, graphite + hairline when disabled).
- Empty states read as stages, not decorations (`SoundpadEmptyState`, widget editor
  preview — graphite tile + hairline + line icon, no amber wash).
- Header/typographic glyphs (`✓`, `✕`, `❐`) kept; no emoji in app chrome.

### Visuals
- Logo redrawn flat: `assets/mark.svg` (geometric mark, no gloss, no gradient) rendered
  to `assets/icon.png` (6.6KB, replacing the 1.3MB glossy cat).
- Splash rebuilt in code: quiet wordmark high-left, tagline, hairline, amber dot with the
  localized startup phase, amber progress bar, mono percentage, scene band reserved on the
  right.

### Native chrome sweep (found by scanning the tree, not by looking at renders)

The QSS layer hides the slop well on screen (navy at 10% luminance reads as charcoal), so
the scan was done in the source, file by file:

- `MainWindow._apply_dark_chrome` — the stylesheet that paints sidebar, footer, brand,
  nav, group boxes, scrollbars, sliders, checkboxes and buttons: every navy/violet/teal
  value replaced on the ramp, the six `qlineargradient` backgrounds flattened, the active
  nav row flattened to `#232325` + amber left stripe, weights 400–500, letter-spacing
  removed, `setBold(True)` on the two Twitch/YouTube login labels deleted.
- `ui/app_styles.py`, `ui/chat_popout.py`, `ui/cheremsha_switch.py`, `ui/chat_formatting.py`,
  `ui/widgets_qml_api.py`, `updates/updater.py` and the three Qt docks
  (`docks/activity_dock.py`, `docks/multichat_dock.py`, `docks/online_dock.py`) recolored
  with the same map; the updater card gradient flattened.
- `scratch/shots/recolor.py` map extended with the missing surfaces
  (`#070910`, `#0b1220`, `#1a2030`, `#1f2937`, `#1e2535`, `#161c28`, `#2a3446`, `#2b3444`,
  `#1e3a5f`) and the crimson family (`#231419`, `#5b2b33`, `#7f3540`, `#2e1a20`, `#1a0f13`,
  `#fda4af`), and `recolor_py.py` targets extended to the files above.
- Mechanical pass over the chrome: `font-weight: 600/700/800` → 500, `letter-spacing`
  removed.
- Post-sweep scan: no off-ramp hex, no gradient, no 600+ weight and no letter-spacing
  left in `ui/`, `docks/`, `updates/`. `overlays/` (OBS browser output) untouched by design.

### Image
The image tool is out of credits on this account ("Insufficient credits"), so the scene
was not generated. The splash already reserves a slot: drop the file at
`src/stream_cheremsha/assets/splash_scene.png` and it appears in the right band
(invisible while missing). The band is **240×360 at the right edge of the 640×360 splash**
with `PreserveAspectCrop`, so the file must be **portrait 2:3** — the crop keeps the centre.
Prompts to run:

**A. Studio at night (primary, 2:3 portrait)**

> A quiet, vertical cinematic photograph for a desktop app splash band: a small
> broadcasting studio at night, seen from behind the control desk. One warm tungsten lamp
> glows amber on the desk edge in the upper third of the frame; dark graphite walls, deep
> charcoal desk surfaces, a single small amber illuminated "on air" lamp glowing in the
> distance, three dark monitors showing nothing but faint self-emission. Heavy soft
> shadows, no people, no faces. Moody, calm, professional. Shot on 35mm film, Kodak Portra
> tone, deep near-black blacks, one warm amber highlight, soft grain, shallow depth of field.
> Composition: the lamp and the lit desk edge sit in the upper third, empty dark shadow in
> the lower third. Strictly no blue, no purple, no neon, no magenta, no teal, no text, no
> logos, no watermark. Aspect ratio 2:3, 800×1200.

**B. On-air lamp close-up (fallback if A crops badly)**

> Extreme close-up of a small amber illuminated "on air" indicator lamp mounted on a dark
> graphite studio wall, glowing warm tungsten, the glow fading into deep charcoal shadow,
> one dust-lit cable, no text, no letters, no people, no blue, no purple, no neon. Vertical
> 2:3 portrait, 35mm film look, Portra tone, deep blacks, soft grain, shallow depth of field.
> 800×1200.

**Negative prompt (both):** blue, purple, violet, teal, magenta, pink, neon, gradient,
glow rings, lens flare, cartoon, illustration, 3D render, text, letters, watermark, logo,
people, faces, hands, busy composition, cluttered desk, high-key lighting.

**Placement**: save as `src/stream_cheremsha/assets/splash_scene.png` (PNG, portrait 2:3,
e.g. 800×1200). The band is invisible while the file is missing, and crops from the centre,
so keep the amber highlight in the upper middle and the darkest mass at the bottom.

## 4. Kept as product features (user scope: app UI only)

The overlay widgets and their themes are **not** part of this pass — they are the product's
OBS output. Widget schema defaults (`theme`, `transition`, `enable_glow`,
`enable_particles`, `enable_crt`, `enable_glitch`, `enable_breathing_glow`,
`enable_energy_flow`, `enable_light_sweep`, `enable_micro_glitch`, `enable_sparks`,
`particles_enabled`, `glitch_enabled`), the neon/synthwave/toxic/ice/amber theme names, the
pet body/ear/collar colours, username and rank colours, `CAM // 01`, `SIGNAL // SYSTEM`,
`FOLLOW GOAL`, `BATTLE ROYALE` and every other widget default were restored to HEAD — 37
schema lines and 11 config-fallback assignments reverted in `WidgetsView.qml`. Nothing under
`overlays/` was touched at any point. The pet persona lines, the Telegram bot copy, widget
names and the Ukrainian identity all stay as they were: they are the product, not slop.
The only widget-page change is app chrome: the gallery promo strip (its own UI block in the
Widgets page) was deleted and its counts kept as one mono caption line.

## 5. Second pass — the rest of the UI/UX ugliness

The first pass fixed palette, motion and composition. The second pass audited what the
renders did not show: controls that read as slabs, accents painted where they carry no
meaning, and native widgets with no arrow/indicator styling at all. The audit was run
objectively, not by eye: `scratch/shots/amber_scan.py` counts amber pixels grouped into
24 px cells per page, so a page's accent load is a number, and the same number can be
measured after the fixes.

| page | amber cells before | after | remaining amber sits on |
| --- | --- | --- | --- |
| TTS | 183 | 24 | `Play test phrase` CTA |
| Soundpad | 54 | 22 | `Add sound` CTA, brand mark, playing stripe |
| Docks | 49 | 6 | brand mark, live/primary |
| Layouts | 45 | 37 | `Create layout` CTA, brand mark |
| Widgets | 36 | 20 | `Create widget` CTA, brand mark |
| Donations | 30 | 30 | two `Configure` CTAs (product action) |
| Actions | 28 | 22 | `Add rule` CTA |
| Settings | 7 | 9 | brand mark, selection, `Save changes` |
| Home / Chat / Music / Big Picture | 4–9 | 4–6 | brand mark |
| splash | 7 | 7 | on-air dot, progress fill, brand mark |

After the pass, the only amber left in the app is the brand mark, one primary CTA per
page, and a live / playing / selected state — exactly the rule the direction set.

**What was fixed in this pass:**
- **Native widget gaps** in `_apply_dark_chrome`: comboboxes, spinboxes and dropdowns had
  no arrow at all (default Qt arrow on a dark field). Added a chevron family
  (`chevron_url`/`chevron_up_url`, stroke 2.8, `#85858b`) for
  `QComboBox::down-arrow`, `QAbstractComboBox::drop-down`, `QSpinBox::up-/down-button` and
  `::up-/down-arrow`; the checkbox indicator now has a hairline border and a fill
  (`#4a4a4d` + `#19191b`, amber when checked) so an unchecked box reads as a box.
- **Sliders**: every slider fill was amber. `CheremshaSlider` default fill → `#85858b`,
  handle → ink with a white focus ring; the QSS `QSlider::sub-page` for the volume and
  speech-rate sliders → `#4a4a4d`/`#85858b`. Fill colour is no longer a decoration for
  "there is a slider here".
- **Card icon tiles**: the accent tiles at the top of every service card, widget row,
  multichat/activity dock card, Soundpad header and empty state were painted amber. They
  are now surface steps (`#19191b`/`#232325` with a hairline) and the glyph ink is
  `#85858b`/`#a1a1a6`. Amber is left only where a state is live: the playing keycap
  stripe in `CheremshaSoundRow`/`CheremshaSoundCard` (`root.playing ? "#d9822b" :
  "#3a3a3d"`).
- **Data tags**: `catColor` in `CheremshaSoundRow`/`CheremshaSoundCard` painted every
  "Меми" category tag amber. A data label is not a state, so the whole tag family is one
  surface step (`#232325`) with a hairline and `#85858b`/`#a1a1a6` ink.
- **Filter chips** (`CheremshaCategoryChip`, `CheremshaFilterChip`, the gallery chips): an
  active chip is a raised surface with a hairline and bright ink, not an amber slab, and
  the count is drawn only when it is non-zero ("All" no longer renders `All 0`).
- **Buttons as slabs**: `Play test phrase` / `Stop speech` stretched across the whole
  speech-rate row; they now sit in one row that hugs its content. Chat in Big Picture
  keeps the full-length labels in a narrow panel, so the BP keys are short
  ("Send test", "Clear"), the toolbar labels are dropped and the combo (280→170) and the
  size spin (84→70) are sized to their content by `_apply_chat_toolbar_density(bp)`.
- **Keycaps**: the hover border was amber (a keycap is not a CTA) → `#4a4a4d`, and an
  unbound key now shows a muted `—` instead of nothing.
- **Settings**: the header row, the nav and the section cards did not share a left edge
  and the form stretched to 1360 px; the body is wrapped in `settings_wrap` (max 1240 px)
  so header, search and form align, the language label sits above a 320 px combo, and
  `settings.saved` is a hairline status chip in the header that is retranslated with the
  rest of the page.
- **Music**: the transport buttons floated as three slabs with a bare slider; they are now
  one hairline bar (`QFrame#musicTransportBar`) with the label `Volume` and a live mono
  percentage readout.
- **Donations**: `CheremshaServiceCard` stretched to the full row height with its content
  top-aligned, so `Configure` sat at the bottom of a black void; both cards and the grid
  are `Layout.fillHeight: false` + `Qt.AlignTop` now.
- **Layout previews**: captions (`Set page`/`Primary`/`Active`) were painted on every
  preview tile, including the tiles too small to read them. A delegate-level overlap test
  (`isTop()`) plus `width > 60 && height > 22` gates them, the preview accent is the
  neutral ramp, and `layoutBrowserGrid.cardHeight` is capped at 480 so a single layout
  card no longer paints a 700 px empty tile.
- **Type/copy**: "Layouts N" (which read as "1 Layouts") → `widgets.layouts.stat_layouts`
  ("Total layouts" / "Всього сцен"); the settings intro is a plain two-sentence
  explanation of what the page controls; `audio.flush_queues` is "Stop speech" with the
  completion toast moved to `audio.flush_queues_done`; the Big Picture URL bar now says
  "No overlay base URL" instead of an empty field.
- **Copy button** on a source card: it read as primary amber next to a primary amber
  `Save`/`Connect`; it is a ghost button now.
- **Decorative borders on chrome controls**: the splitter handle, the widget-editor
  slider, the gallery search field, the grid/list view toggle, the create-new tiles and the
  online-preview bar all used amber borders/fills. They use the neutral ramp now
  (`#4a4a4d` focus, `#3a3a3d` hairline, `#85858b` fill); amber is left on primary CTAs,
  checkboxes, selection and live state. `#6b4a22` (an off-ramp brown hover) is gone.
- **Claims dropped after checking**: Soundpad keycaps and the splash progress fill were
  already neutral (pixel-sampled), the duplicate Soundpad rows are shipped demo data, and
  the chat "font popup" in the Big Picture screenshot is an open `QFontComboBox` popup.
  The clipped analytics panel in the first Big Picture shot was a capture artifact: the
  harness captured the offscreen "fullscreen" state at 800×800, so the splitter overflowed.
  `capture.py` now resizes to 1680×1050 after `_enter_big_picture()` and the split reads
  24 / 46 / 30 as in the app.

## 6. Verification

- 12 tabs + splash render headless with no QML errors:
  `QT_QPA_PLATFORM=offscreen .venv/bin/python scratch/shots/capture.py` →
  `scratch/shots/out/tab00…tab11.png` (1680×1050, tab11 1416×774), and
  `scratch/shots/shoot_splash.py` → `out/splash.png`.
  Tab order: 0 Home, 1 Settings, 2 Chat, 3 Audio, 4 Donations, 5 Widgets, 6 Layouts,
  7 Docks, 8 Actions, 9 Music, 10 Big Picture, 11 Soundpad.
  The harness enters Big Picture through `_enter_big_picture()` and then forces the window
  back to 1680×1050, because the offscreen plugin reports a tiny virtual screen for
  "fullscreen" — without that resize the three-panel split is judged at 800×800 and the
  analytics panel looks clipped.
- **Every screenshot was read as an image** and reviewed page by page; all composition
  fixes listed above came from the renders, not from reading code.
- `ruff check src` → 25 errors, HEAD → 26 (the pass fixed one long line; all remaining
  are pre-existing: E501 in `overlays/`+`actions/`+`tts`, two import-sort I001, and 3
  `F811` duplicate definitions in `main_window.py`). `ruff check tests` → 11 on HEAD and
  11 in the tree: no new lint errors.
- Tests: `tests/test_l10n.py` → 5 passed; `test_tts_page_redesign.py` +
  `test_settings_lazy_warm.py` + `test_soundpad_qml_api.py` +
  `test_music_queue_controller.py` + `test_points_settings_dialog.py` +
  `test_actions_qml_api_save_guard.py` → 40 passed.
  Full suite, offscreen: **1174 passed** with the three X-dependant modules ignored
  (`test_soundpad_engine.py`, `test_soundpad_hotkeys.py`, `test_simulate_keystrokes.py` —
  `pynput` raises at import without an X connection). The same suite on HEAD in the same
  environment (plus `test_production_qsettings_guard.py`, which fails collection in a
  headless sandbox on HEAD) → **1168 passed**: no test regressed, and the pass added the
  l10n keys the new UI uses.
- Icon family contract kept: every chrome SVG stays at the family stroke widths
  (1.8 standard, 2.8 chevron), recolored to `#85858b`. The spinbox up arrow reuses the
  existing `assets/icons/chevron-up.svg` from that family (recolored, not new); the
  combobox arrow uses `chevron-down.svg`.
- Palette scan: no off-ramp hue, no gradient, no 600+ weight and no letter-spacing remains
  in QML chrome, `ui/`, `docks/` or `updates/`. Platform brand hues (Twitch purple,
  YouTube red, TikTok/Kick marks) stay as muted data hues.
- Accent load scan (`scratch/shots/amber_scan.py`): after the second pass every remaining
  amber cluster sits on a primary CTA, a selection, a live state, the brand mark or the
  playing stripe — see the table in §5.
- 168 files changed (2372 insertions / 2832 deletions). Original glossy logo preserved
  at `scratch/shots/icon_glossy_original.png`.
- Widget schema defaults verified byte-identical to HEAD: 37 `c(...)` schema lines and 11
  `if (!obj.x) obj.x = …` fallback assignments in `WidgetsView.qml` compared against
  `git show HEAD:…` — themes, transitions, glow/particles/CRT/glitch/breathing/sparks
  toggles, all colour defaults and all widget title strings match HEAD.

This ships as ordinary project code: no marker, comment or asset in the tree says
"AI-clean".
