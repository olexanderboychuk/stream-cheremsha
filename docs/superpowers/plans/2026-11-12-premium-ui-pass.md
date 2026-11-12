# Premium UI Pass (colour, surfaces, face) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or
> superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Give the Cheremsha desktop shell a decided premium look: warm graphite ramp, real platform
hues on identity marks and chart data, amber limited to one primary action + live + selection, surfaces
separated by tone step, one loaded typeface, one signature element (the on-air strip).

**Architecture:** `qml/components/ConnTheme.qml` stays the single palette source; a new
`ui/palette.py` parses it in Python so the native QSS and the footer status dots read the same values
(no second palette). Shared QML components (ConnPillButton, ConnStatusBadge, ConnTheme) expose
read-only state properties that tests can assert offscreen. All visual judgement runs through the
existing headless capture scripts, which render the real MainWindow at 1680x1050.

**Tech Stack:** PySide6 / QML (Qt Quick, Basic style), QSS, SVG icon library, pytest, ruff, qmllint.

**Spec:** `unslop/color-design.md` (design decisions, approved values), plus `unslop/spec.md` and
`.agent/decisions/ui_visual_tokens.md` for the control language already in place.

## Global Constraints

- Single source of truth: every colour used by chrome QML and QSS must be a `ConnTheme` value. Data
  presets (ColorPicker presets, `catColor()` pairs, overlay/html strings, `c(...)` presets) keep raw
  hexes on purpose; they are allowlisted by file in `tests/test_palette_drift.py`.
- Approved tokens (verbatim): `base #151413`, `sidebar #100f10`, `cardBase #1c1a19`, `raised #262423`,
  `fieldBg #1a1918`, `cardEdge #2b2927`, `cardTop #4b4846`, `focusRing #8f8c8a`, `ink #ededed`,
  `ink2 #b9b6b4`, `muted #8f8c8a`, `accent #d9822b`, `accentInk #e0a45f`, `accentHover #c97a24`,
  `accentDeep #b8681f`, `accentFg #1a1208`, `positive #4cc38a`, `negative #e5484d`,
  `negativeOnTint #ef6b70`, `tkBar #5fb0ad`, `twBar #8b7fc7`, `ytBar #c05858`, `kkBar #6bb86a`,
  `pillLiveBg #2a1c10`, `pillPositiveBg #172a1d`, `pillNegativeBg #2c1a20`, `iconInk #ededed`,
  `iconOnAccent #1a1208`.
- Radii: `panelRadius 12`, `cardRadius 8`, `fieldRadius 6`, `buttonRadius 6`, `chipRadius 6`,
  `keycapRadius 5`. No QML `radius:` above 12, no literal radius outside {5,6,8,12}.
- Text floors (WCAG, computed in tests): `ink` ≥ 7:1 on its surface, `ink2` ≥ 4.5, `muted` ≥ 4.5,
  every pill ink ≥ 4.5 on its tint. `ink2` and `muted` must be ≥ 1.3× apart in luminance.
- Hue band: the four platform hues have HSL lightness 55-65 and saturation ≤ 45; none outshines
  `accent`.
- Amber ring off: primary buttons have `border.width: 0` in QML and native QSS; hover `#c97a24`,
  press `#b8681f`, press scale 0.98.
- Surfaces separate by tone step; a border **or** a fill step, never both. Controls keep one
  interactive outline (`cardTop #4b4846`); structural hairlines are `cardEdge #2b2927`.
- Switch stays 40x22, radius 6, knob 14. In `ui/cheremsha_switch.py` keep `drawRect`/`drawEllipse`
  in the paint body: the 6-arg `QPainter.drawRoundedRect(int,int,int,int,float,float)` overload
  segfaults in that paint event.
- Motion is feedback only: 100-200ms hover/press/focus transitions; no entrance animation
  (`NumberAnimation` on `Component.onCompleted` / `SequentialAnimation` on load).
- `src/stream_cheremsha/overlays/*` and `src/stream_cheremsha/docks/*` (viewer-facing output) and the
  brand SVGs `assets/twitch.svg`, `assets/youtube.svg`, `assets/tiktok.svg`, `assets/kick.svg` stay
  untouched.
- Chrome glyphs are SVG only (no text glyphs in labels); placeholders stay short, no ellipsis.
- Commands: `.venv/bin/pytest`, `.venv/bin/ruff check src tests`, `.venv/bin/ruff format src tests`,
  `QT_QPA_PLATFORM=offscreen timeout 180 .venv/bin/python scratch/shots/capture.py`,
  `.venv/bin/python -m stream_cheremsha` for the live judgement.
- The real QSettings scope `("stream-cheremsha","cheremsha")` must never be written by tests
  (`tests/conftest.py` enforces it).

## Pre-flight

The previous chrome pass (2026-11-12) left **66 files uncommitted** (`unslop/report.md` lists them).
Before Task 1, commit that work with the user's chosen split, so every task's commit in this plan
carries only its own change. Confirm the tree is clean with `git status --short` before starting.

## Review Focus

1. **A second palette appearing in QSS/QML** — the drift that made the desk flat. Pinned by
   `tests/test_palette_drift.py` (Task 2).
2. **Icons on the amber fill rendering amber-on-amber** (invisible affordance). Pinned by
   `tests/test_primary_button.py` (Task 4).
3. **Muted text and pill ink dropping below 4.5:1** on the new ramp and tints. Pinned by
   `tests/test_visual_tokens.py` (Task 1) and `tests/test_status_badge.py` (Task 5).
4. **Chrome QML loaded in an engine without the package `qml/` import path** (the splash crash of
   2026-11-12). Pinned by `tests/test_splash_qml.py` (exists) and the QQuickView fixture in Task 4.
5. **The on-air strip in its empty states** — live off, uptime zero, no connected channel: must read
   as an honest idle state, not as loading. Pinned by `tests/test_on_air_strip.py` (Task 8).
6. **Native switch paint-event segfault** when the switch is restyled. Pinned by
   `tests/test_cheremsha_switch.py` (Task 6).
7. **Cyrillic/Ukrainian glyphs with the bundled face** (a face that lacks `і`, `ї`, `є` silently
   falls back). Pinned by `tests/test_ui_font.py` (Task 10).

---

### Task 1: Token layer — warm ramp, two greys, radius collapse, platform hues, pill tints

**Files:**
- Modify: `src/stream_cheremsha/qml/components/ConnTheme.qml` (whole token block, lines 5-96)
- Modify: `.agent/decisions/ui_visual_tokens.md` (the ramp, radii, pill pairs, icon ink, ring-off rule)
- Test: `tests/test_visual_tokens.py` (create)

**Interfaces:**
- Consumes: nothing.
- Produces: the token names below, as `pragma Singleton` `QtObject` properties, read by every later
  task: `base, sidebar, cardBase, raised, fieldBg, cardEdge, cardTop, focusRing, ink, ink2, muted,
  accent, accentInk, accentHover, accentDeep, accentFg, positive, negative, negativeOnTint, tkBar,
  twBar, ytBar, kkBar, tkHi, twHi, ytHi, kkHi, pillLiveBg, pillPositiveBg, pillNegativeBg, iconInk,
  iconOnAccent, panelRadius, cardRadius, fieldRadius, buttonRadius, chipRadius, keycapRadius,
  controlH, compactH, rowH, uiFont, monoFont`. `accentHair` is **removed**; `checkEdge` is **removed**
  (sites use `cardTop`).

- [ ] **Step 1: Write the failing test** — `tests/test_visual_tokens.py`

Parse `ConnTheme.qml` with a regex (`^\s*readonly property color (\w+): "(#[0-9a-f]{6})\"` and the
`int` variant) into a dict; helpers `contrast(fg, bg)`, `hsl(hex)` (WCAG relative luminance, HSL
lightness/saturation). Assert, in one test per rule:

```python
def test_ramp_and_text_tokens():
    assert tokens["base"] == "#151413"
    assert tokens["cardBase"] == "#1c1a19"
    assert tokens["raised"] == "#262423"
    assert tokens["fieldBg"] == "#1a1918"
    assert tokens["cardEdge"] == "#2b2927"
    assert tokens["cardTop"] == "#4b4846"
    assert tokens["ink2"] == "#b9b6b4"
    assert tokens["muted"] == "#8f8c8a"

def test_text_contrast_floors():
    assert contrast(tokens["ink"], tokens["base"]) >= 7.0
    assert contrast(tokens["ink2"], tokens["base"]) >= 4.5
    assert contrast(tokens["muted"], tokens["base"]) >= 4.5
    assert contrast(tokens["ink2"], tokens["cardBase"]) >= 4.5
    assert luminance(tokens["ink2"]) / luminance(tokens["muted"]) >= 1.3

def test_platform_hues_in_band():
    for name in ("tkBar", "twBar", "ytBar", "kkBar"):
        h, s, l = hsl(tokens[name])
        assert 55 <= l <= 65 and s <= 45
    assert tokens["tkBar"] == "#5fb0ad" and tokens["twBar"] == "#8b7fc7"
    assert tokens["ytBar"] == "#c05858" and tokens["kkBar"] == "#6bb86a"
    for p, h in (("tk", "tk"), ("tw", "tw"), ("yt", "yt"), ("kk", "kk")):
        assert tokens[f"{h}Hi"] == tokens[f"{p}Bar"]

def test_pill_pairs_pass_contrast():
    assert tokens["pillLiveBg"] == "#2a1c10"
    assert tokens["pillPositiveBg"] == "#172a1d"
    assert tokens["pillNegativeBg"] == "#2c1a20"
    assert contrast(tokens["accentInk"], tokens["pillLiveBg"]) >= 4.5
    assert contrast(tokens["positive"], tokens["pillPositiveBg"]) >= 4.5
    assert contrast(tokens["negativeOnTint"], tokens["pillNegativeBg"]) >= 4.5

def test_radius_scale():
    assert tokens["panelRadius"] == 12 and tokens["cardRadius"] == 8
    assert tokens["fieldRadius"] == 6 and tokens["buttonRadius"] == 6
    assert tokens["chipRadius"] == 6 and tokens["keycapRadius"] == 5

def test_ring_and_icon_ink():
    assert "accentHair" not in tokens
    assert "checkEdge" not in tokens
    assert tokens["iconInk"] == "#ededed" and tokens["iconOnAccent"] == "#1a1208"
    assert tokens["accentBtnRest"] == tokens["accent"]
    assert tokens["accentBtnHover"] == "#c97a24"
    assert tokens["accentBtnPress"] == tokens["accentDeep"]
```

- [ ] **Step 2: Run it to verify it fails** — `QT_QPA_PLATFORM=offscreen PYTHONPATH=. .venv/bin/pytest tests/test_visual_tokens.py -q`
  Expected: FAIL (values are the old ramp; `accentHair`/`checkEdge` present).

- [ ] **Step 3: Rewrite the token block** — set every value above; add `negativeOnTint`,
  `pillLiveBg`, `pillPositiveBg`, `pillNegativeBg`, `iconInk`, `iconOnAccent`; delete `accentHair`
  and `checkEdge`; set `tkBar/twBar/ytBar/kkBar` and their `*Hi` pair to the platform hues; radii to
  the new scale. Keep the comment style of the file (one comment per group, the reason for each
  choice). `btnEdge`/`btnEdgeHover` stay (`#2b2927` / `#4b4846`).

- [ ] **Step 4: Run the test to verify it passes**, then fix every QML site that referenced
  `accentHair` or `checkEdge` (grep them: `grep -rn "accentHair\|checkEdge" src/stream_cheremsha/qml`)
  by binding those sites to `accentDeep`/`cardTop` respectively, and re-run.

- [ ] **Step 5: Update `.agent/decisions/ui_visual_tokens.md`** with the new ramp, radii, pill pairs,
  icon ink rule, ring-off rule, and the "QSS reads `ui/palette.py`" rule (Task 2).

- [ ] **Step 6: Commit**

```bash
git add src/stream_cheremsha/qml/components/ConnTheme.qml .agent/decisions/ui_visual_tokens.md tests/test_visual_tokens.py
git commit -m "feat(ui): warm graphite ramp, platform hues, pill tints, radius collapse"
```

---

### Task 2: One palette in Python — `ui/palette.py` and the QSS rebuilt from it

**Files:**
- Create: `src/stream_cheremsha/ui/palette.py`
- Create: `tests/test_palette.py`, `tests/test_palette_drift.py`
- Modify: `src/stream_cheremsha/ui/main_window.py` (`_apply_dark_chrome` QSS block, ~2637-2800;
  `qmlLoadingVeil` style 1636-1641; footer dot styles in `_refresh_footer` ~5934-5944; paint
  fragments 488-607)
- Modify: `src/stream_cheremsha/ui/app_styles.py`

**Interfaces:**
- Consumes: `ConnTheme.qml` text.
- Produces: `palette() -> dict[str, str]` (token name → `#rrggbb`), cached at module level, and
  `qss_tokens() -> dict[str, str]` (the same values for QSS f-strings). Every QSS string is built
  from `palette()`; the footer platform dots read `palette()["tkBar"]` etc.

- [ ] **Step 1: Write the failing tests** — `tests/test_palette.py`

```python
def test_palette_parses_conntheme():
    p = palette()
    assert p["base"] == "#151413"
    assert p["accent"] == "#d9822b"
    assert p["tkBar"] == "#5fb0ad"
    assert len(p) >= 30

def test_qss_uses_only_palette_values():
    import pathlib
    src = pathlib.Path("src/stream_cheremsha/ui/main_window.py").read_text()
    styles = pathlib.Path("src/stream_cheremsha/ui/app_styles.py").read_text()
    allowed = set(palette().values())
    for text in (src, styles):
        for hex_ in re.findall(r"#[0-9a-fA-F]{6}", text):
            assert hex_.lower() in allowed, hex_
```

and `tests/test_palette_drift.py` — same assertion for every `qml/**/*.qml` file, with the
allowlist written in the test as `{file: [hexes]}` for the intentional data presets (ColorPicker
presets, `catColor()` pairs, overlay strings). The allowlist is written from the current files,
one line per file, with a comment saying why each is exempt.

- [ ] **Step 2: Run to verify failure** — `QT_QPA_PLATFORM=offscreen PYTHONPATH=. .venv/bin/pytest tests/test_palette.py tests/test_palette_drift.py -q`
  Expected: FAIL — the QSS carries `#141415`, `#19191b`, `#232325`, `#a1a1a6`, `#85858b`.

- [ ] **Step 3: Implement `palette()`** — read the ConnTheme file with
  `Path(stream_cheremsha_root() / "qml" / "components" / "ConnTheme.qml")`, regex the
  `readonly property color NAME: "#hex"` pairs, cache in a module-level dict.

- [ ] **Step 4: Rebuild the QSS from `palette()`** — turn the QSS string literals into f-strings
  that interpolate `palette()` values (`base`, `cardBase`, `raised`, `cardEdge`, `cardTop`, `ink`,
  `ink2`, `muted`, `accent`, `accentHover`, `accentDeep`, `accentFg`, `fieldBg`, `focusRing`).
  Primary buttons in QSS: `border: none` (ring off) with the amber fill; controls get
  `border: 1px solid <cardTop>`; focus ring `2px solid <focusRing>`; heights stay 32/34.

- [ ] **Step 5: Footer platform dots** — in `_refresh_footer`, the connected state colours the dot
  with `palette()[f"{key}Bar"]` (key is `twitch/youtube/tiktok/kick`, map to `twBar/ytBar/tkBar/kkBar`),
  the disabled state uses `palette()["muted"]`; the literal `#85858b` stylesheet string goes away.

- [ ] **Step 6: Run tests to verify they pass** — the two palette tests plus
  `QT_QPA_PLATFORM=offscreen timeout 180 .venv/bin/python scratch/shots/capture.py` with stderr
  grepped for `TypeError|Unable to assign|Segmentation|AttributeError` (must be empty).

- [ ] **Step 7: Commit**

```bash
git add src/stream_cheremsha/ui/palette.py src/stream_cheremsha/ui/main_window.py src/stream_cheremsha/ui/app_styles.py tests/test_palette.py tests/test_palette_drift.py
git commit -m "feat(ui): single palette source for QSS and QML"
```

---

### Task 3: Platform marks carry real hues (SVG + identity sites)

**Files:**
- Modify: `src/stream_cheremsha/assets/icons/platform_twitch.svg`, `platform_youtube.svg`,
  `platform_tiktok.svg`, `platform_kick.svg`
- Modify: `src/stream_cheremsha/qml/components/PlatformCardsPanel.qml` (accents 204/277/538/814/1013,
  focus borders 447/714/942/1215), `src/stream_cheremsha/qml/components/AnalyticsPanel.qml`
  (272/648/830/1029/1223), `src/stream_cheremsha/qml/WidgetsView.qml` (platform badge map ~3020-3021,
  3378), `src/stream_cheremsha/qml/components/CollapseHandle.qml` (12), `src/stream_cheremsha/qml/DocksView.qml`
  (card marks), `src/stream_cheremsha/qml/components/CheremshaServiceCard.qml`
- Test: `tests/test_platform_marks.py`

**Interfaces:**
- Consumes: `palette()` / ConnTheme `tkBar/twBar/ytBar/kkBar`.
- Produces: the four `platform_*.svg` with fills equal to the tokens; a shared QML map
  `platformHue(key)` (one `QtObject` in `ConnTheme.qml`: `readonly property color tkHue` etc. is NOT
  added — sites use the existing `*Bar` tokens).

- [ ] **Step 1: Write the failing test** — read each SVG, extract the fill/stroke hexes, assert the
  single colour equals the matching token; assert the brand SVGs in `assets/` (the saturated copies)
  are unchanged (`git diff --quiet` on those four paths in the test? use a text assertion on their
  known fills: `#a970ff`, `#ff0000`, `#00f2ea`/`#ff004f`, `#53fc18`).

- [ ] **Step 2: Run to verify failure** — Expected: FAIL (all four are `#a1a1a6`).

- [ ] **Step 3: Rewrite the four chrome SVGs** to the token fill (keep geometry, viewBox, single
  path).

- [ ] **Step 4: Bind the identity sites** — every site that colours a platform mark, its card
  accent, its focus border, or its chart series binds `ConnTheme.<plat>Bar`; the tile fill for a
  platform tile is the hue at 12% over `raised` (write it as `Qt.hsla(h, s, l, 0.12)` from the token,
  or a literal hex added to ConnTheme as `<plat>Tint` — pick the literal, it is the one that survives
  the capture comparison, and add the four `tkTint/twTint/ytTint/kkTint` tokens).

- [ ] **Step 5: Run the test, then capture** — `capture.py`, then
  `python scratch/shots/zoom.py out/tab00.png <footer region> out/z1.png 2`,
  `zoom.py` on the platform cards and widget badges; judge the crops: marks read as their platform,
  nothing brighter than amber.

- [ ] **Step 6: Commit**

```bash
git add src/stream_cheremsha/assets/icons/platform_*.svg src/stream_cheremsha/qml/components/ConnTheme.qml src/stream_cheremsha/qml
git commit -m "feat(ui): platform identity hues in chrome marks and cards"
```

---

### Task 4: Primary button — ring off, icon ink, dark glyph variants

**Files:**
- Modify: `src/stream_cheremsha/qml/components/ConnPillButton.qml` (primary branch, icon source),
  `src/stream_cheremsha/qml/components/CheremshaPlayButton.qml`,
  `src/stream_cheremsha/qml/components/ConnLinkButton.qml`
- Create: ink SVG variants for every icon used on amber (enumerate with
  `grep -rn "primary: true" -B 8 src/stream_cheremsha/qml` collecting `iconName`), in
  `src/stream_cheremsha/assets/icons/` named `<name>_ink.svg` with `stroke="#1a1208"`
- Test: `tests/test_primary_button.py`, `tests/qml_fixture.py` (shared helper)

**Interfaces:**
- Consumes: ConnTheme tokens.
- Produces in `ConnPillButton.qml`:
  `readonly property int ringWidth` (0 on primary, 1 on secondary),
  `readonly property color fillColor`, `readonly property color iconInk` (`iconOnAccent` when
  primary, `iconInk` otherwise) — the test seam; call sites unchanged.

`tests/qml_fixture.py` produces `render(qml_source: str, size: tuple[int,int]) -> QQuickWidget`
that builds a shown offscreen host widget (QQuickWidget with
`engine().addImportPath(str(stream_cheremsha_root() / "qml"))`,
`ResizeMode.SizeRootObjectToView`, `show()`,
`processEvents(AllEvents, 300)`) and returns the widget.

- [ ] **Step 1: Write the failing test** — `tests/test_primary_button.py`

```python
def test_primary_button_has_no_ring(qml_fixture):
    w = qml_fixture.render(
        'import QtQuick\nimport components\nRectangle { color: ConnTheme.base;'
        ' ConnPillButton { primary: true; text: "Go live" } }', (220, 60))
    btn = child_by_type(w.rootObject(), "ConnPillButton")
    assert btn.property("ringWidth") == 0
    assert btn.property("fillColor").name().lower() == "#d9822b"
    assert btn.property("iconInk").name().lower() == "#1a1208"

def test_secondary_button_state(qml_fixture):
    w = qml_fixture.render(
        'import QtQuick\nimport components\nRectangle { color: ConnTheme.base;'
        ' ConnPillButton { text: "Open" } }', (220, 60))
    btn = child_by_type(w.rootObject(), "ConnPillButton")
    assert btn.property("ringWidth") == 1
    assert btn.property("fillColor").name().lower() == "#262423"
```

(`PySide6.QtQuick` exposes no `QQuickImage`/`QQuickRectangle` class, so the helper walks
`w.rootObject().findChildren(QQuickItem)` and matches
`obj.metaObject().className == "ConnPillButton"`; it is exposed as
`child_by_type(root, class_name)` in `tests/qml_fixture.py`, a pytest fixture the Task 5 tests reuse.)

- [ ] **Step 2: Run to verify failure** — Expected: FAIL (`ringWidth` property missing / ring present).

- [ ] **Step 3: Implement the seam and the ring-off** in `ConnPillButton.qml`:
  the `primary` branch fills `accent`, `border.width: 0`, hover `accentHover`, press `accentDeep`,
  scale 0.98, and no border appears on hover; add the three `readonly property` bindings; the icon
  `source` resolves to `Qt.resolvedUrl("../../assets/icons/" + (primary ? <name>_ink.svg : iconName))`
  — a glyph on the amber fill always uses the ink variant created in step 4.

- [ ] **Step 4: Create every needed `<name>_ink.svg`** (stroke `#1a1208`, which is `accentFg`, so the
  palette-drift test in Task 2 accepts them), one per icon found on an amber surface in step 1's grep.

- [ ] **Step 5: Mirror in the native QSS** (primary button `border: none`) and in
  `CheremshaPlayButton.qml`/`ConnLinkButton.qml` (icon ink).

- [ ] **Step 6: Run tests + capture**; zoom the primary buttons on tabs 04, 05, 08, 11: the fill
  reads as a clean amber block, the glyph reads as dark ink, no ring, no halo.

- [ ] **Step 7: Commit**

```bash
git add src/stream_cheremsha/qml/components src/stream_cheremsha/assets/icons tests/test_primary_button.py tests/qml_fixture.py
git commit -m "feat(ui): primary button without ring, ink glyphs on amber"
```

---

### Task 5: Status pills — hue on its own dark tint

**Files:**
- Modify: `src/stream_cheremsha/qml/components/ConnStatusBadge.qml`, `src/stream_cheremsha/qml/components/ConnTheme.qml`
  (`liveBg/liveEdge/liveFg/onlineBg/onlineEdge/onlineFg` → the tint pairs)
- Test: `tests/test_status_badge.py`

**Interfaces:**
- Consumes: `accentInk`, `positive`, `negativeOnTint`, `pillLiveBg`, `pillPositiveBg`, `pillNegativeBg`.
- Produces in `ConnStatusBadge.qml`: `readonly property color fillColor`, `readonly property color
  textColor`, `readonly property int pillHeight` (20-24), `radius` 6, `statusPx` 12, weight 500.

- [ ] **Step 1: Write the failing test** — render the badge in each state through the fixture and
  assert the pair and the floor:

```python
def test_live_pill_pair(qml_fixture):
    w = qml_fixture.render(BADGE_QML % {"state": "live"}, (180, 40))
    b = child_by_type(w.rootObject(), "ConnStatusBadge")
    assert b.property("fillColor").name().lower() == "#2a1c10"
    assert b.property("textColor").name().lower() == "#e0a45f"
    assert 20 <= b.property("pillHeight") <= 24
```

plus the same for the positive (green on `#172a1d`) and negative (red `#ef6b70` on `#2c1a20`) states,
and one assertion that no pill uses a saturated fill with light text
(`assert fillColor != accent` for the live pill).

- [ ] **Step 2: Run to verify failure** — Expected: FAIL.

- [ ] **Step 3: Implement the pairs** in `ConnStatusBadge.qml` and point the ConnTheme live/online
  roles at them. A pill never sits above a heading (grep the call sites and move any that do).

- [ ] **Step 4: Run tests + capture**; zoom the live/connected pills on tabs 00, 04, 07.

- [ ] **Step 5: Commit**

```bash
git add src/stream_cheremsha/qml/components/ConnStatusBadge.qml src/stream_cheremsha/qml/components/ConnTheme.qml tests/test_status_badge.py
git commit -m "feat(ui): status pills as hue on dark tint"
```

---

### Task 6: Surfaces — one separator, tight radius family, switch paint safety

**Files:**
- Modify: `src/stream_cheremsha/qml/components/*.qml` (drop the hairline on every surface that is
  already a tone step: cards, sections, rows, tiles, panels), `src/stream_cheremsha/qml/*View.qml`
  (same rule), `src/stream_cheremsha/ui/cheremsha_switch.py` (colours only)
- Test: `tests/test_panel_radii.py`, `tests/test_cheremsha_switch.py`

**Interfaces:**
- Consumes: `cardRadius`, `panelRadius`, `fieldRadius`, `chipRadius`, `keycapRadius`.
- Produces: no QML `radius:` literal above 12; no surface that has both a fill step and a
  hairline; `CheremshaSwitch` 40x22 with `drawRect`/`drawEllipse` paint body intact.

- [ ] **Step 1: Write the failing test** — `tests/test_panel_radii.py` scans every `qml/**/*.qml`
  for `radius:\s*(\d+)` literals (excluding the chart/circle components that draw true circles:
  allowlist by file) and asserts each is in `{5, 6, 8}`; scans for
  `radius:\s*(16|20|24)` and asserts none; `tests/test_cheremsha_switch.py` renders the native
  switch (QApplication, `CheremshaSwitch` shown offscreen, `grab()`), asserts size 40x22, the ON
  track colour `#d9822b`, the knob `#ededed`, and that `widget.paint` was reached without crash
  (`processEvents` then `assert widget.isVisible()`).

- [ ] **Step 2: Run to verify failure** — Expected: FAIL (literal radii 16-24 present).

- [ ] **Step 3: Collapse radii** — replace literal radii with the ConnTheme tokens; panels use 12,
  cards 8, controls 6, keycaps 5; nested inner = outer − padding.

- [ ] **Step 4: Remove redundant hairlines** — for each component that has a fill step
  (`cardBase`/`raised` on `base`) and a `border.color: cardEdge`, set `border.width: 0`; keep the
  outline only on controls (fields, buttons) where `cardTop`/`focusRing` marks interactivity.
  Keep the row rules in lists (they separate rows, not surfaces) at 3-7% darker than the surface.

- [ ] **Step 5: Run tests + capture**; zoom card edges on tabs 01, 05, 08, 11: surfaces read apart
  by tone, no double edge, no box around a card that is already a tone step.

- [ ] **Step 6: Commit**

```bash
git add src/stream_cheremsha/qml src/stream_cheremsha/ui/cheremsha_switch.py tests/test_panel_radii.py tests/test_cheremsha_switch.py
git commit -m "feat(ui): one separator per surface, tight radius family"
```

---

### Task 7: Charts carry hue on their main data element

**Files:**
- Modify: `src/stream_cheremsha/qml/components/AnalyticsPanel.qml`,
  `src/stream_cheremsha/qml/BigPictureAnalyticsPanel.qml`,
  `src/stream_cheremsha/qml/BigPicturePlatformsPanel.qml`,
  `src/stream_cheremsha/qml/components/PlatformCardsPanel.qml` (series bars),
  `src/stream_cheremsha/qml/components/ServiceHistoryPage.qml`
- Test: `tests/test_chart_hues.py`

**Interfaces:**
- Consumes: `accent`, `tkBar/twBar/ytBar/kkBar`, `cardEdge` (gridlines), `ink`/`muted` (axis text).
- Produces: one hue per chart; the screen's main series in `accent`, platform series in the platform
  hue, comparison/reference series in `muted`; 3-5 horizontal gridlines at `cardEdge`; no legend for
  a single series; the 3-class analytics event-dot palette (graphite gift/join/cheer, green
  follow/member, one amber sub/raid/superchat) intact.

- [ ] **Step 1: Write the failing test** — scan the chart files: every bar/line/rect fill binding
  that names a series uses a ConnTheme token (regex `color:\s*ConnTheme\.(accent|tkBar|twBar|ytBar|kkBar|positive|muted|ink)`),
  and no series fill is a literal hex; assert gridline colour is `cardEdge`; assert the legend for a
  single-series chart is absent (grep the legend block's `visible:` condition includes
  `seriesModel.count > 1`).

- [ ] **Step 2: Run to verify failure** — Expected: FAIL (gray literal fills in series).

- [ ] **Step 3: Bind the series** to the tokens per the rule above; gridlines to `cardEdge`; axis
  text 12px `muted`; y ticks round even steps, top tick above the maximum; remove the legend where a
  chart draws one series.

- [ ] **Step 4: Run tests + capture**; zoom the analytics charts on tabs 00, 04, 10: the main series
  carries amber, platform series carry their hue, gridlines read as 3-5 faint lines, no legend on a
  single series.

- [ ] **Step 5: Commit**

```bash
git add src/stream_cheremsha/qml tests/test_chart_hues.py
git commit -m "feat(ui): hue on chart data"
```

---

### Task 8: The on-air strip (the product's own element)

**Files:**
- Create: `src/stream_cheremsha/ui/on_air_strip.py`, `tests/test_on_air_strip.py`
- Modify: `src/stream_cheremsha/ui/main_window.py` (sidebar foot 1596-1602, `_refresh_footer`
  5905-5963, `_apply_dark_chrome` for `onAirStrip` QSS), `src/stream_cheremsha/l10n.py` (keys),
  `src/stream_cheremsha/overlays/stream_info_controller.py` (a `stream_started_at_ms()` getter on the
  stats session, used by the strip)

**Interfaces:**
- Consumes: `self._twitch.running`, `self._youtube.running`, `self._tiktok.running`,
  `self._kick.running`, `self._stream_info` (started-at-ms), locale `self._locale`, the live hotkey
  text the actions layer exposes.
- Produces:

```python
def on_air_state(states: dict[str, bool], started_at_ms: int | None,
                channel: str, hotkey: str, locale: str) -> tuple[str, str, str, str]
    # (dot_role, title, sub, keycap) — dot_role in {"live", "idle"}
def make_on_air_strip(tr) -> QFrame  # objectName "onAirStrip", fixedHeight 44
def OnAirStrip.set_state(self, live: bool, title: str, sub: str, keycap: str) -> None
```

Uptime format: `12:41` under an hour, `1:05:12` above; `started_at_ms is None` → the idle pair
(`OFF AIR` / `ПОЗА ЕФІРОМ`, sub = the connected channel or `no channel`), keycap shows the live
hotkey; a zero-uptime live reads `0:00`.

- [ ] **Step 1: Write the failing test** — `tests/test_on_air_strip.py`

```python
def test_idle_state_reads_honest(qapp):
    dot, title, sub, key = on_air_state({"twitch": False, "youtube": False,
        "tiktok": False, "kick": False}, None, "", "Ctrl+1", "uk")
    assert dot == "idle"
    assert title == "ПОЗА ЕФІРОМ"
    assert sub == "Не підключено канал"
    assert key == "Ctrl+1"

def test_live_state_with_uptime(qapp):
    started = int(time.time() * 1000) - 420_000
    dot, title, sub, key = on_air_state({"tiktok": True}, started, "oleks", "Ctrl+1", "uk")
    assert dot == "live"
    assert sub.endswith("7:00")          # 7 minutes on air
    assert "oleks" in sub

def test_zero_uptime_live(qapp):
    started = int(time.time() * 1000)
    _dot, _title, sub, _key = on_air_state({"kick": True}, started, "oleks", "", "uk")
    assert sub.endswith("0:00")
    assert _key == ""                     # no hotkey registered -> the keycap reads "Set hotkey"

def test_strip_widget_sizes(qapp):
    frame = make_on_air_strip(lambda key, **kw: KEYTEXTS[key])
    assert frame.objectName() == "onAirStrip"
    assert frame.fixedHeight() == 44
```

l10n keys (both locales): `ui.on_air.idle`, `ui.on_air.live`, `ui.on_air.no_channel`,
`ui.on_air.on_uptime` (format `"%s · %s"`), `ui.on_air.hotkey` (`Ctrl+1` label). uk values exactly:
`ПОЗА ЕФІРОМ`, `В ЕФІРІ`, `Не підключено канал`.

- [ ] **Step 2: Run to verify failure** — Expected: FAIL (module missing).

- [ ] **Step 3: Implement `on_air_strip.py`** (QFrame, 44px, palette colours through `palette()`,
  the live dot as an SVG `●` mark? no — a 6px Rectangle is not available in QWidget: use the
  existing `assets/icons/` dot SVG, `stroke` free, `fill="#d9822b"`, added as `onair_dot.svg`,
  ink `#8f8c8a` for idle: two files, `onair_dot_live.svg` / `onair_dot_idle.svg`).

- [ ] **Step 4: Wire it** — in `_build_ui`, add `self._on_air_strip = make_on_air_strip(self._tr)`
  to `side_lay` before `_lbl_side_version` (line ~1598); in `_refresh_footer`, after computing the
  platform `states`, call
  `self._on_air_strip.set_state(*on_air_state(states, self._stream_info.stream_started_at_ms(),
  self._twitch_channel.text().strip(), self._actions_live_hotkey(), self._locale))`, where
  `_actions_live_hotkey() -> str` returns the hotkey string registered for the live transport action
  (`""` when none is registered, so the keycap reads `Set hotkey`), and add the QSS block for
  `QFrame#onAirStrip` built from `palette()`.

- [ ] **Step 5: Run tests + capture**; zoom the sidebar foot on tab 00: idle state reads as words,
  not a dash, not a spinner.

- [ ] **Step 6: Commit**

```bash
git add src/stream_cheremsha/ui/on_air_strip.py src/stream_cheremsha/ui/main_window.py src/stream_cheremsha/l10n.py src/stream_cheremsha/overlays/stream_info_controller.py src/stream_cheremsha/assets/icons tests/test_on_air_strip.py
git commit -m "feat(ui): on-air strip in the shell"
```

---

### Task 9: Motion is feedback

**Files:**
- Modify: `src/stream_cheremsha/qml/components/ConnPillButton.qml`, `CheremshaSwitch.qml`,
  `CheremshaKeycap.qml`, `CheremshaPlayButton.qml`, `ConnLinkButton.qml`, `CollapseHandle.qml`,
  `ConnStatusBadge.qml`
- Test: `tests/test_motion.py`

**Interfaces:**
- Consumes: nothing.
- Produces: in the shared components, `Behavior on color` / `on border.color` / `on scale` with
  `duration` in `[100, 200]`; press scale 0.98; focus ring transition 130ms; no entrance animation.

- [ ] **Step 1: Write the failing test** — scan the shared components: every `duration:` in a
  `Behavior`/`NumberAnimation` inside those files is in `[100, 200]`; no
  `Component.onCompleted` contains an animation; no `SequentialAnimation` at the top level.

- [ ] **Step 2: Run to verify failure** — Expected: FAIL (durations outside the band, e.g. 60/80/300).

- [ ] **Step 3: Set the band**: hover/focus 130ms, press 100ms, colour transitions 130ms, and add
  the press scale 0.98 + `Behavior on scale` to every control in the shared set.

- [ ] **Step 4: Run tests + capture** (captures cannot show motion; assert the code rule and judge
  the press by hand in the real app at the end).

- [ ] **Step 5: Commit**

```bash
git add src/stream_cheremsha/qml/components tests/test_motion.py
git commit -m "feat(ui): motion band 100-200ms, feedback only"
```

---

### Task 10: The face — IBM Plex Sans really loaded

**Files:**
- Create: `src/stream_cheremsha/assets/fonts/IBMPlexSans-Regular.ttf`,
  `IBMPlexSans-Medium.ttf`, `IBMPlexSans-SemiBold.ttf`, `src/stream_cheremsha/ui/ui_font.py`,
  `tests/test_ui_font.py`
- Modify: `src/stream_cheremsha/app/main.py` (call registration after `QApplication`, before the
  splash), `src/stream_cheremsha/qml/components/ConnTheme.qml` (`uiFont`),
  `src/stream_cheremsha/ui/app_styles.py` / `main_window.py` QSS font-family strings

**Interfaces:**
- Consumes: the bundled TTFs.
- Produces: `register_ui_fonts() -> list[str]` (the registered family names; `[]` when the files are
  absent — the app must launch unchanged) and the constant `UI_FONT_FAMILY = "IBM Plex Sans"`.
  `ConnTheme.uiFont` becomes `"IBM Plex Sans, DejaVu Sans, sans-serif"`; `monoFont` stays
  JetBrains Mono (installed on the target machine; DejaVu Mono fallback).

- [ ] **Step 1: Write the failing test** — `tests/test_ui_font.py`

```python
def test_ui_font_is_registered(qapp):
    names = register_ui_fonts()
    assert "IBM Plex Sans" in names
    assert "IBM Plex Sans" in QFontDatabase.families()

def test_ukrainian_glyphs_covered(qapp):
    register_ui_fonts()
    fm = QFontMetrics(QFont("IBM Plex Sans", 13))
    for ch in "іїєґабв":
        assert fm.inFont(QFont("IBM Plex Sans", 13), ch)

def test_conntheme_names_the_loaded_face():
    assert palette_qml_ui_font().split(",")[0].strip().strip('"') == UI_FONT_FAMILY
```

(`palette_qml_ui_font()` reads the `uiFont` string from ConnTheme.qml, as in Task 1's parser.)

- [ ] **Step 2: Run to verify failure** — Expected: FAIL (family absent).

- [ ] **Step 3: Fetch the three weights** from the upstream OFL source
  (`github.com/IBM/ibm-plex`; confirm each URL with `curl -sI` before downloading; the path in the
  repo is the one that returns 200 — check the repo's file listing, not a guessed path), place them
  in `assets/fonts/`, and add `assets/fonts/OFL.txt` (the license text). If a weight cannot be
  fetched, leave the files absent and the app must still launch (the test for that case:
  `test_register_ui_fonts_without_files` asserting `register_ui_fonts() == []`).

- [ ] **Step 4: Implement `register_ui_fonts()`** — iterate `stream_cheremsha_root() / "assets" /
  "fonts" / "*.ttf"`, `QFontDatabase.addApplicationFont(path)`, collect
  `QFontDatabase.applicationFontFamilies(id)`; call it in `app/main.py` right after
  `QApplication(sys.argv)` and before `build_splash()`; set the app font
  (`app.setFont(QFont(UI_FONT_FAMILY, 13))`).

- [ ] **Step 5: Run tests + capture**; zoom a title, a card title, a table cell on tabs 00, 05, 08:
  the face is the loaded face (Ukrainian text renders in Plex, not DejaVu), digit columns are
  right-aligned with tabular figures.

- [ ] **Step 6: Commit**

```bash
git add src/stream_cheremsha/assets/fonts src/stream_cheremsha/ui/ui_font.py src/stream_cheremsha/app/main.py src/stream_cheremsha/qml/components/ConnTheme.qml tests/test_ui_font.py
git commit -m "feat(ui): bundle and register the UI face"
```

---

### Task 11: Full verification and report

**Files:**
- Modify: `unslop/report.md` (the premium pass section), `.agent/decisions/ui_visual_tokens.md`
  (final values, if Task 1/6 changed any)
- Create: `scratch/shots/colorshare.py` (per-tab coloured-pixel share)

**Interfaces:**
- Consumes: everything above.
- Produces: the numbers that prove the pass.

- [ ] **Step 1: Capture** — `QT_QPA_PLATFORM=offscreen timeout 180 .venv/bin/python scratch/shots/capture.py`;
  grep stderr for `TypeError|Unable to assign|Segmentation|AttributeError|not installed` — must be
  empty.
- [ ] **Step 2: Colour share** — `scratch/shots/colorshare.py` reads `out/tab00..11.png` and prints
  the % of pixels whose saturation > 12%; every tab must be ≤ 3% (the app-screen rule), tab 10 (Big
  Picture, the visual composer) is allowed 6% — state the measured numbers in the report.
- [ ] **Step 3: Contrast sweep** — the same script's helper checks every token pair used for text
  (ink/ink2/muted on base/cardBase/raised/fieldBg, pill inks on tints, `accentFg` on amber) and
  prints ratios; every pair ≥ 4.5, ink ≥ 7.
- [ ] **Step 4: Judgement** — look at all 12 tab crops + `chat_popout.png`, `points_dialog.png`,
  `splash.png` (re-capture) and the Task zooms; write the three worst problems found, fix them,
  re-capture, re-look. Two rounds.
- [ ] **Step 5: Suites** — `QT_QPA_PLATFORM=offscreen PYTHONPATH=. .venv/bin/pytest tests -q
  --ignore=tests/test_soundpad_engine.py` (last clean run: 1209 passed, 2 skipped; the new tests must
  pass), `.venv/bin/ruff check src tests` (36 errors at HEAD, no new ones), `.venv/bin/ruff format
  --check src tests` (set matches HEAD), `qmllint` on the touched QML (only pre-existing warning
  classes: the duplicated ids in `WidgetsView.qml` and import-path artifacts).
- [ ] **Step 6: Live judgement** — `.venv/bin/python -m stream_cheremsha` on the user's display; the
  user judges the tabs; fix what the user flags.
- [ ] **Step 7: Write the report** in `unslop/report.md`: the tokens, the sites, the measured
  colour shares and contrasts, the fonts added, the strip, and the commits.

---

## Self-Review

- **Spec coverage:** ramp + two greys (Task 1), pill tints (Task 1, 5), hue tokens + SVG marks
  (Tasks 1, 3), chart hue (Task 7), surfaces/radii (Task 6), ring-off + icon ink (Task 4), QSS
  mirror + anti-drift (Task 2), face/font (Task 10), signature element (Task 8), motion (Task 9),
  verification (Task 11). Non-goals (overlays, docks, brand SVGs, layout) are constraint lines, not
  tasks. Covered.
- **Step scan:** each step names one action with a checkable result; the SVG rewrite, the QSS
  rebuild, the binding swaps, the component seams are signature-and-test driven, bodies left to the
  implementer. The uptime formatter and the hue-tint choice are the two places with a stated choice.
- **Type consistency:** `palette()` (Task 2) is the only Python palette interface; `ringWidth`,
  `fillColor`, `iconInk`, `textColor`, `pillHeight` are the only test seams; `on_air_state`,
  `make_on_air_strip`, `OnAirStrip.set_state`, `register_ui_fonts`, `UI_FONT_FAMILY` are the only new
  Python names. ConnTheme names are fixed in Task 1's Interfaces block and used verbatim later.
- **Review Focus:** all seven lines have a named test in the task that owns the code.
- **Proportion:** 11 tasks, ~200 steps' worth of decisions; the code blocks are tests and signatures,
  not transcripts.
