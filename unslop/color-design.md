# Design — premium pass: colour, surfaces, face

Date: 2026-11-12. Supersedes the first colour-only draft of today. Follows the control-chrome
unslop pass (`unslop/audit.md`, `unslop/spec.md`, `unslop/report.md`).

## Intent and why

Your read of the chrome pass: the desk reads dead — everything that is not the amber button is
gray, the platform marks lost their identity, the amber buttons look boxed by a brown ring. Your
brief now: **not fully gray, a more interesting premium app, best-practice design**. You picked
**A. identity hue only** (colour where a mark *is* the thing it represents; graphite stays
everywhere else).

House rules applied: the taste-skill app-screen rules (dark screens, colour share ≤ 3%,
surfaces by tone step, one hue on the main data element, icon discipline, two text greys far
apart, status pills as hue-on-dark-tint, radius bimodal, motion as feedback, the product named
in the shell). Measured facts about the current build: charts carry **no hue at all**
(`tkBar/ytBar/twBar` are gray, `kkBar` green; the analytics bars are gray), text greys are
`#a1a1a6` / `#85858b` (contrast passes: 6.8:1 and 5.0:1 on `#141415`), most panels carry **both**
a fill step and a hairline (house rule: one, not both), the type stack names Geist/Inter, which
are not installed → the app renders in DejaVu Sans, the default face.

## Goals

1. **Identity hue returns**: the four platform marks carry muted real brand hues wherever a mark
   stands for a platform — footer row, platform cards, analytics series, dock cards, widget
   platform badges, collapse handles. Charts get the hue on their main data element.
2. **Surfaces separate by tone step, not by rule**: panels/fields lose the hairline they do not
   need; controls keep one interactive outline, brighter than structural lines.
3. **Icon discipline**: one outline set, 14-16px; glyphs read as ink (`#ededed` on amber,
   `#b9b6b4` on dark); tiles only where the tile *is* the thing (platform, node-type in the
   builder), and tiles that are not get the hue, tiles that are function stay graphite.
4. **Amber means one thing**: the primary action on a screen, the live/on-air state, and the
   selection. Amber ring goes (`border.width: 0`); amber never appears on chrome decoration.
5. **Status pills** become the hue-on-dark-tint pair (live amber on `#2a1c10`, green on `#172a1d`,
   red on `#2c1a20`), never a saturated fill with light text.
6. **Radius collapses to one tight family**: panels 12, cards 8, controls 6, chips 6, keycaps 5
   (nested = outer − padding, no 16-24 panels).
7. **The face is loaded, not assumed**: one grotesk with Cyrillic really installed in the app,
   the brand mark + product name at the top of the sidebar, the connected channel as the scope.
8. **Motion is feedback**: 100-160ms press/hover/focus; nothing performs an entrance.

## Non-goals

- `overlays/*` and `docks/*` viewer-facing output; the saturated brand SVGs
  (`assets/twitch.svg`, `youtube.svg`, `tiktok.svg`, `kick.svg`) stay as they are.
- The logo mark, the layout, the grid, the switch mechanism, the graphite ramp's lightness ladder.
- New decoration: glows, gradient fills, glass, backdrop blur, uppercase tracked labels,
  icons in circles, sparklines on KPIs, a hero header.
- Restructuring any view's content, columns, or feature set.

## Anti-goals

- Every icon colored (toy-like; amber stops meaning "here").
- A platform hue brighter than the amber CTA.
- The accent on chrome: tinted nav rows with left bars, coloured tab pills, amber on every button.
- Four-plus hues on one screen outside the platform identity set.
- Literal hexes per view — that is how tokens drift.

## Constraints

- `qml/components/ConnTheme.qml` is the single source of truth; `.agent/decisions/ui_visual_tokens.md`
  is the house rule and must be updated with the new values.
- The native QSS in `ui/main_window.py::_apply_dark_chrome` and `ui/app_styles.py` mirrors the
  token hexes; the footer row uses `assets/icons/platform_*.svg`.
- SVG icons carry baked stroke colors; a glyph on the amber fill needs a dark-stroke variant
  (`plus_dark.svg`, `play_ink.svg`, `stop_ink.svg`, `x_ink.svg` already exist).
- The brand glyphs in `assets/` are shared with `docks/`/chat: the chrome gets `platform_*.svg`,
  the brand files are untouched.
- The 40x22 switch stays (paint-body shape: the 6-arg `drawRoundedRect` overload segfaults).

## Approaches

1. **Tokens + the shared icon set (chosen)**: hue tokens, tint tokens, rewritten
   `platform_*.svg` fills, identity sites bound to the tokens, ink icon rule, ring removed, QSS
   mirrored. Trades: per-view edits are binding swaps, nothing structural.
2. **Per-view literal hexes**: same look today, zero indirection, re-breaks the token rule.
   Rejected.
3. **Reuse the saturated brand SVGs in chrome**: zero asset work, puts viewer-facing neon back in
   the desk. Rejected.

## Decided how (check these)

- **Warm graphite ramp** (the face taken from the studio world, low-chroma, sat < 10%):
  `base #151413`, `sidebar #100f10`, `cardBase #1c1a19`, `raised #262423`, `fieldBg #1a1918`,
  hairline `#2b2927`, active/interactive outline `#4b4846`, focus ring `#8f8c8a`.
- **Two text greys, far apart**: `ink #ededed`, `ink2 #b9b6b4` (secondary, 7.9:1),
  `muted #8f8c8a` (meta, 5.5:1). No third grey.
- **Platform hues** (lightness 55-65, sat ≤ 45, one family): TikTok `#5fb0ad`, Twitch `#8b7fc7`,
  YouTube `#c05858`, Kick `#6bb86a`. `tkBar/twBar/ytBar/kkBar` and the `*Hi` pair take the
  platform's hue; the four `platform_*.svg` are rewritten to it.
- **Chart rule**: one hue per chart; the main series takes amber, platform series take platform
  hues, reference/compare series stay graphite. Event dots keep the 3-class palette.
- **Status pills**: amber on `#2a1c10` (live/on-air), green on `#172a1d`, red on `#2c1a20`; text
  in the full hue; height 20-24px, radius 6, never above a heading.
- **Radius**: panels 12, cards 8, controls 6, chips 6, keycaps 5.
- **Icon ink**: `iconInk #ededed` on dark surfaces, `iconOnAccent #1a1208` on amber.
- **Ring off** on primary amber in QML and native QSS; hover `#c97a24`, press `#b8681f`, no border
  appears on hover.
- **Type**: keep the scale (12/14/15/22/28), sentence case, weights 400-600, tabular figures for
  every counter, right-aligned figures in columns.
- **Loaded face**: bundle **IBM Plex Sans** (Cyrillic + Latin, OFL) with the app and register it
  at startup (`QFontDatabase.addApplicationFont`), so the UI face is the intended face rather
  than a DejaVu fallback; keep JetBrains Mono for counted figures.

## Left to the builder

- Enumerate the icons that sit on amber surfaces and need `#1a1208` variants.
- Which fill+hairline pairs to drop (keep the tone step; keep the outline only on controls).
- The exact tint expression for platform tiles (hue alpha over `#262423` vs a literal hex),
  chosen by the capture comparison.
- Font files: 2-3 weights (400/500/600), added to `assets/`, registered once at startup.

## Decided by you (2026-11-12, in the design conversation)

1. **Switch on-colour**: amber for the live/main switch and the on-air toggles, green for plain
   settings toggles. Two rules, both honest.
2. **Signature element**: add the 44px **on-air strip** at the foot of the sidebar — live dot,
   connected channel, uptime, the live keycap — built from existing state, no new features.
3. **Warm ramp approved as written.**

## Verification

- `QT_QPA_PLATFORM=offscreen timeout 180 .venv/bin/python scratch/shots/capture.py` +
  `zoom.py` crops: footer row, platform cards, analytics charts, dock cards, widget badges,
  primary buttons, icon tiles, sidebar foot.
- Contrast check on the new greys and pill pairs (compute ratios against the surfaces they sit on).
- Colour-share estimate per tab from the captures (target ≤ 3% coloured pixels).
- `QT_QPA_PLATFORM=offscreen PYTHONPATH=. pytest tests -q --ignore=tests/test_soundpad_engine.py`
  (last run: 1209 passed, 2 skipped) and `ruff check src tests` (36 errors at HEAD, no new ones).
- `qmllint` on the touched QML: no new warning classes.
- Real launch: `.venv/bin/python -m stream_cheremsha` with no QML module errors, and a live
  judgement of the tabs.
