pragma Singleton
import QtQuick

QtObject {
    // Warm graphite ramp: the night broadcast desk. Surfaces carry a hair of the amber lamp
    // (saturation under 10%), and separate by tone step, not by a rule.
    readonly property color base: "#151413"          // page background
    readonly property color sidebar: "#100f10"        // deepest: the shell around the desk
    readonly property color cardBase: "#1c1a19"       // card surface, one step above base
    readonly property color raised: "#262423"         // raised control surface
    readonly property color fieldBg: "#1a1918"        // text enters here: below cardBase
    readonly property color cardEdge: "#2b2927"       // structural hairline (dividers, rows)
    readonly property color cardTop: "#4b4846"        // interactive outline: fields, controls
    readonly property color focusRing: "#8f8c8a"      // focus is the muted ink, one step brighter
    readonly property color divider: "#2b2927"        // same value as cardEdge: one line role
    readonly property color scrim: "#000000"          // modal veil and drop shadows over the page

    // Two text greys, far apart (1.78x in luminance): hierarchy from tone, no third grey.
    readonly property color ink: "#ededed"            // primary text role
    readonly property color ink2: "#b9b6b4"           // secondary text role (9.1:1 on base)
    readonly property color muted: "#8f8c8a"          // meta and captions (5.5:1 on base)

    // One accent: the warm on-air lamp. Amber means primary CTA, live, selection, brand - nothing
    // else. The fill takes its own dark ink; the ring is off (see accentBtn* and iconOnAccent).
    readonly property color accent: "#d9822b"
    readonly property color accentInk: "#e0a45f"      // the accent as text on dark (8.4:1)
    readonly property color accentHover: "#c97a24"    // hover is a surface step, never brighter
    readonly property color accentDeep: "#bd6d22"     // press, darker, and keeps the ink 4.6:1
    readonly property color accentFg: "#1a1208"       // ink on the amber fill (6.3:1)

    // Semantic tones, toned down to sit inside the ramp.
    readonly property color positive: "#4cc38a"
    readonly property color negative: "#e5484d"
    readonly property color negativeOnTint: "#ef6b70"  // negative text on its own dark tint (5.5:1)

    // Platform identity hues: muted brand hues, lightness 55-65, saturation <= 45, so none of
    // them outshines the amber lamp. The mark is the thing it represents: footer, cards, charts.
    readonly property color tkBar: "#66b7b4"          // TikTok teal
    readonly property color tkHi: "#66b7b4"
    readonly property color twBar: "#8b7fc7"          // Twitch purple
    readonly property color twHi: "#8b7fc7"
    readonly property color ytBar: "#c16767"          // YouTube red
    readonly property color ytHi: "#c16767"
    readonly property color kkBar: "#6bb86a"          // Kick green
    readonly property color kkHi: "#6bb86a"

    // Tiles where the tile IS the platform: the hue at 12% over raised, written as the literal
    // that survives the capture comparison (alpha blending does not render on a dark fill).
    readonly property color tkTint: "#2e3634"
    readonly property color twTint: "#322f37"
    readonly property color ytTint: "#392c2c"
    readonly property color kkTint: "#2e362c"

    // Status pills: the hue on its own dark tint, never a saturated fill with light text.
    readonly property color pillLiveBg: "#2a1c10"
    readonly property color pillPositiveBg: "#172a1d"
    readonly property color pillNegativeBg: "#2c1a20"

    // Icon ink: one rule - ink reads on dark, dark ink reads on the amber fill.
    readonly property color iconInk: "#ededed"
    readonly property color iconOnAccent: "#1a1208"

    // One tight radius family: panels 12, cards 8, controls 6, chips 6, keycaps 5.
    // Nested inner = outer - padding. Nothing above 12, no pills on controls.
    readonly property int panelRadius: 12
    readonly property int cardRadius: 8
    readonly property int fieldRadius: 6
    readonly property int buttonRadius: 6
    readonly property int chipRadius: 6
    readonly property int keycapRadius: 5

    // One control language: heights and the switch shape (the native paint body is the same).
    readonly property int controlH: 34
    readonly property int compactH: 32
    readonly property int switchW: 40
    readonly property int switchH: 22
    readonly property int switchKnob: 14
    readonly property int switchKnobRadius: 7
    readonly property int iconPx: 14
    readonly property int iconGap: 8

    // Button states are surface steps; the accent never gets brighter on hover, and the
    // primary button has no ring: border.width 0, colour change is the whole feedback.
    readonly property color btnRest: raised
    readonly property color btnHover: "#2b2927"
    readonly property color btnPress: cardBase
    readonly property color btnEdge: cardEdge
    readonly property color btnEdgeHover: cardTop
    readonly property color accentBtnRest: accent
    readonly property color accentBtnHover: accentHover
    readonly property color accentBtnPress: accentDeep
    readonly property real pressScale: 0.98

    // Spacing on the 4px scale.
    readonly property int pageOuter: 24
    readonly property int colGap: 24
    readonly property int cardGap: 12
    readonly property int cardPad: 20
    readonly property int sectionSpacing: 24
    readonly property int metricGap: 8
    readonly property int rowH: 36
    readonly property int eventRowH: 36

    // Type scale: hierarchy from size and color, weights 400-500.
    readonly property int titlePx: 28
    readonly property int cardTitlePx: 15
    readonly property int bodyPx: 14
    readonly property int secondaryPx: 12
    readonly property int metricPx: 22
    readonly property int statusPx: 12

    // Live / online surfaces: the hue on its own dark tint, the same pair rule as the pills.
    readonly property color liveBg: pillLiveBg
    readonly property color liveEdge: pillLiveBg
    readonly property color liveFg: accentInk
    readonly property color onlineBg: pillPositiveBg
    readonly property color onlineEdge: pillPositiveBg
    readonly property color onlineFg: positive

    // Font roles: the bundled UI face (registered at startup), and the mono face for figures.
    readonly property string uiFont: "IBM Plex Sans, DejaVu Sans, sans-serif"
    readonly property string monoFont: "JetBrains Mono, Cascadia Mono, Consolas, monospace"
}
