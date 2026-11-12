# Cheremsha control language (post-unslop spec)

The token set is `src/stream_cheremsha/qml/components/ConnTheme.qml` (singleton, imported as
`import components`). Shared components live in the same folder:
`CheremshaSwitch.qml` (40x22, r6), `ConnPillButton.qml` (secondary + `primary:` amber),
`ConnLinkButton.qml`, `ConnStatusBadge.qml`, `CheremshaModal.qml`, `CheremshaKeycap.qml`,
`CheremshaPlayButton.qml`, `CheremshaCategoryChip.qml`, `CheremshaSlider.qml`.

Use the ConnTheme properties; do not hardcode a new hex that is not in ConnTheme.

## Buttons
- Secondary: fill `ConnTheme.btnRest` (#232325), hairline `ConnTheme.btnEdge` (#2a2a2c), text
  `ConnTheme.ink` (#ededed), radius `ConnTheme.buttonRadius` (8), height
  `ConnTheme.controlH` (34) in toolbars, `ConnTheme.compactH` (32) inside cards.
  Hover: fill `#2a2a2c` + hairline `#3a3a3d`. Press: fill `#19191b` + hairline `#3a3a3d`,
  scale 0.98. Disabled: fill `#232325`, text `#85858b`.
- Primary (amber): fill `#d9822b`, hairline `#8f5216` (`ConnTheme.accentHair`), text
  `#1a1208` (`ConnTheme.accentFg`). Hover `#c97a24`, press `#b8681f`. The accent never gets
  brighter on hover and never gets a same-hue border.
- Link: no fill, no underline, text `ConnTheme.ink2` → `ConnTheme.ink` on hover, optional
  trailing `arrow-right.svg`.
- One primary per section. Destructive actions stay secondary (never amber).

## Switches
Every switch is `CheremshaSwitch` (40x22, r6, knob 14x14 r4): off = fill `#232325` hairline
`#2a2a2c`, knob `#ededed`; on = fill `#d9822b`, hairline `#8f5216`, knob `#1a1208`.
Never a pill (radius = half the height), never an amber border on the knob, never `ON`/`OFF`
text, never `radius: 12` on a 24px switch.

## Fields, combos, spinboxes
Fill `ConnTheme.fieldBg` (#1a1a1c), radius `ConnTheme.fieldRadius` (6), hairline `#2a2a2c`,
hover hairline `#3a3a3d`, focus ring `ConnTheme.focusRing` (#85858b) — never amber.
Combo/spinbox indicators are `chevron-down.svg` / `chevron-up.svg` images at 14px
(`Qt.resolvedUrl("../../assets/icons/...")` inside `components/`, `"../assets/icons/..."` in
views). Text glyphs `⌄`, `↑`, `↓`, `+`, `−`, `✕`, `×`, `☰`, `⋯`, `•••`, `→`, `↻` become SVG
icons (`x.svg`, `plus.svg`, `chevron-*.svg`, `web_more.svg`, `web_refresh.svg`,
`arrow-right.svg`, `web_sliders`/`sliders.svg` for a panel-controls button).

## Amber discipline
Amber marks exactly: primary CTA, selection, live/connected state, brand. Remove amber from:
focus rings on secondary fields, checkbox indicators, slider tracks, card-header stripes,
hover borders on icon buttons, modal close hover, decorative stripes, brand logo glows.
Use surface steps `#19191b` / `#232325` / `#2a2a2c` / `#3a3a3d` / `#4a4a4d` and ink
`#ededed` / `#a1a1a6` / `#85858b`.

## Copy
Placeholders: short, no ellipsis (`Search`, `Search rules`, `nickname`, `channel`).
No exclamation marks, no trailing period on labels/buttons, no hype words.
Mock data stays plausible.

## Icons
14px (`ConnTheme.iconPx`), 8px gap to the label (`ConnTheme.iconGap`), color from the text
role. One set: `src/stream_cheremsha/assets/icons`. No emoji, no unicode glyph as an icon.

## Motion
120-160ms `Easing.OutCubic`, `Behavior` on color / border.color / opacity / x / scale only.
Press scale ≤ 0.98, no hover scale, no `Animation.Infinite`, no animating width/height.

## Layout discipline
Buttons in a row share one height and one gap. Full-width stretched ghost buttons become a
compact right-aligned button. Nested radius: inner = outer − padding, ≥ 4.

## Verify
`PATH=$PWD/.venv/bin .venv/bin/pyside6-qmllint <file.qml>` must produce no errors.
Only touch the files you are assigned. Do not touch `overlays/`, `docks/`, the logo, l10n
strings, or other views.
