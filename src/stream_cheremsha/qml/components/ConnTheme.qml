pragma Singleton
import QtQuick

QtObject {
    // Graphite ramp tinted a hair toward the studio world; one warm amber accent.
    readonly property color base: "#141415"          // page background
    readonly property color sidebar: "#0f0f10"
    readonly property color cardBase: "#19191b"
    readonly property color raised: "#232325"
    readonly property color cardEdge: "#2a2a2c"       // hairline
    readonly property color cardTop: "#3a3a3d"        // active hairline
    readonly property color ink: "#ededed"            // primary text role
    readonly property color ink2: "#a1a1a6"           // secondary text role
    readonly property color muted: "#85858b"          // meta and captions
    readonly property color fieldBg: "#1a1a1c"
    readonly property color divider: "#2a2a2c"

    // One accent: the warm on-air lamp. accentInk is the accent as text on dark.
    readonly property color accent: "#d9822b"
    readonly property color accentInk: "#e0a45f"
    readonly property color accentDeep: "#b8681f"
    readonly property color accentFg: "#1a1208"

    // Semantic tones, toned down to sit inside the ramp.
    readonly property color positive: "#4cc38a"
    readonly property color negative: "#e5484d"

    // Platform identity hues: data, not chrome. One leads, the rest stay quiet.
    readonly property color twBar: "#a1a1a6"
    readonly property color twHi: "#a1a1a6"
    readonly property color ytBar: "#85858b"
    readonly property color ytHi: "#a1a1a6"
    readonly property color tkBar: "#85858b"
    readonly property color tkHi: "#a1a1a6"
    readonly property color kkBar: "#4cc38a"
    readonly property color kkHi: "#a1a1a6"

    // Radius by size; nested inner = outer - padding, never below 4.
    readonly property int cardRadius: 12
    readonly property int fieldRadius: 6
    readonly property int chipRadius: 6
    readonly property int keycapRadius: 5
    readonly property int panelRadius: 16
    readonly property int buttonRadius: 8   // controls never go pill

    // One control language: heights and states.
    readonly property int controlH: 34
    readonly property int compactH: 32
    readonly property int switchW: 40
    readonly property int switchH: 22
    readonly property int switchKnob: 14
    readonly property int switchKnobRadius: 4
    readonly property int iconPx: 14
    readonly property int iconGap: 8

    // Button states are surface steps; the accent never gets brighter on hover.
    readonly property color btnRest: raised
    readonly property color btnHover: "#2a2a2c"
    readonly property color btnPress: cardBase
    readonly property color btnEdge: cardEdge
    readonly property color btnEdgeHover: cardTop
    readonly property color accentBtnRest: accent
    readonly property color accentBtnHover: "#c97a24"
    readonly property color accentBtnPress: accentDeep
    readonly property color accentHair: "#8f5216"
    readonly property color focusRing: muted
    readonly property color checkEdge: "#4a4a4d"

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

    // Live / online surfaces: flat raised surfaces with a hairline, no tinted fills.
    readonly property color liveBg: raised
    readonly property color liveEdge: cardTop
    readonly property color liveFg: accentInk
    readonly property color onlineBg: cardBase
    readonly property color onlineEdge: cardEdge
    readonly property color onlineFg: positive

    // Font roles: the UI face, and the monospace face for counted figures.
    readonly property string uiFont: "Geist, Inter, \"IBM Plex Sans\", \"Segoe UI\", \"DejaVu Sans\", sans-serif"
    readonly property string monoFont: "JetBrains Mono, Cascadia Mono, Consolas, monospace"
}
