# Unslop run — control chrome (polish mode)

Direction
- Product: single-operator control desk for a Ukrainian streamer (chat, TTS, music, donations, OBS overlays).
- Character: calm, exact, on-air.
- World: broadcast studio desk — on-air lamp, faders, keycaps, rundown. Graphite ramp + amber stays.
- Moments: Big Picture desk (one chart, amber on the tracked series); Soundpad rows with real waveforms + keycaps.
- Signature: keycaps (`Ctrl+1`) + live status dot. Used consistently, nowhere else.

Confirmed decisions (user)
- Scope: all control chrome — QML components + native QSS (`main_window.py`, `app_styles.py`) + per-view fixes. Overlays/docks output out of scope.
- Primary button: keep amber fill with dark text; drop the same-hue border, hover = surface step, not brighter amber.
- Switch: one component, 40x22, r6, ink knob; on = amber fill `#d9822b` + knob `#1a1208`; no ON/OFF text, no amber borders.

Passes (finish each across the whole screen before the next)
1. Spacing — control heights 32-36, one padding per control family, nav rows 32-36, gaps 8/12.
2. Color — amber only on CTA/selection/live/brand; kill amber focus rings, checkbox amber, slider amber, brand glows, decorative header stripes.
3. Icons — text glyphs (`☰` `×` `↻` `→` `•••`) → the project's SVG line set; one size, one stroke, text-role color.
4. Copy — placeholders: `Search`, no ellipsis; labels no trailing periods.
5. Type — button text primary ink `#ededed`; one native button rule (drop the `#a1a1a6` variant).
6. Layout — `Open full log` compact right-aligned; button rows aligned to one column.
7. Details — radius scale: 8 controls, 12 cards, 14-16 modals; no pills on small controls; nested radius math.
8. Visuals — remove glow halos on brand glyphs; keep keycaps + waveforms.
9. Motion — hover surface step, press ≤ 0.98, 120-180ms, one `OutCubic`.

Audit signs (fixed list, tick when done)
- [x] Four switch styles: `CheremshaToggle.qml`, `ConnMainSwitch.qml`, `ConnPrefSwitch.qml`, `WidgetEditorControl.qml:137` (pill r12)
- [x] `ON`/`OFF` uppercase text next to toggles (`CheremshaToggle.qml:56`)
- [x] Same-hue border on primary amber buttons (`CheremshaServiceCard.qml:222`, `ActionsView.qml:1685`, `DonationsView.qml:110`, `DocksView.qml:124`)
- [x] Pill radius on small controls (`Copy URL` in Layouts, `Saved` in Settings, `ConnStatusBadge`, `SoundpadLibraryPanel.qml:150`, `CheremshaColorPicker.qml:169`)
- [x] Full-width ghost `Open full log →` band (`AnalyticsPanel.qml:533`)
- [x] Underlined link `Configure →` (`ConnLinkButton.qml:15`)
- [x] Two native button rules: `app_styles.py:53` vs `main_window.py:2789` (`#a1a1a6` text reads disabled; `Clear chat` same weight as primary)
- [x] Text glyphs as icons (`chat_popout.py:269/276`, TTS clear `×`, `↻` Refresh, `→`, `•••`)
- [x] Ellipsis placeholders + icon overlapping placeholder (`Search widgets...`, `Search settings...`, `Search sounds...`, `Search rules...`)
- [x] Brand glyph glow in Big Picture (`AnalyticsPanel.qml`)
- [x] Multi-hue card-header stripes (TTS tab)
- [x] Amber focus rings on secondary fields (`WidgetEditorControl.qml:27/79/98/694`, `SoundpadView.qml:934/1030`, `WidgetsView.qml:1670/1749/4327`)
- [x] Amber checkbox indicators (`WidgetsView.qml:1889`, `ActionsView.qml:2707`), amber slider track (`ActionsView.qml:2730`)
- [x] Cramped native spinbox arrow column (Chat tab `10 pt`)

Out of scope: `src/stream_cheremsha/overlays/*`, `src/stream_cheremsha/docks/*` (viewer-facing output), the logo mark (real brand).
