"""One-time palette propagation: violet/teal chrome -> graphite ramp + amber accent.

Applies to QML app chrome only (src/stream_cheremsha/qml). Overlay HTML in
overlays/ is untouched: those are OBS browser sources, the product's output.
"""

from pathlib import Path
import re

QML = Path("src/stream_cheremsha/qml")

# Text roles, surfaces, hairlines, accent, semantics.
HEX = {
    # primary / secondary / muted text
    "#f8fafc": "#ededed",
    "#f3f4f6": "#ededed",
    "#f2f4f8": "#ededed",
    "#f1f5f9": "#ededed",
    "#eef2f6": "#ededed",
    "#e6e6e6": "#ededed",
    "#e8eaed": "#ededed",
    "#d7deea": "#a1a1a6",
    "#c3cad7": "#a1a1a6",
    "#b8c0ce": "#a1a1a6",
    "#9aa5b8": "#a1a1a6",
    "#8fa8ff": "#a1a1a6",
    "#94a3b8": "#85858b",
    "#8b95a5": "#85858b",
    "#7c8aa0": "#85858b",
    "#64748b": "#85858b",
    "#5c677a": "#85858b",
    "#5b6474": "#85858b",
    # deepest surfaces
    "#0a0b0e": "#141415",
    "#080a0e": "#141415",
    "#080a0f": "#141415",
    "#0b0912": "#141415",
    "#0a0e18": "#141415",
    "#0b0f18": "#141415",
    "#0d0f14": "#141415",
    "#0b0e14": "#141415",
    "#0c0f16": "#141415",
    "#0f1219": "#141415",
    "#0d111a": "#141415",
    "#0f172a": "#141415",
    # card surfaces
    "#10141d": "#19191b",
    "#12161e": "#19191b",
    "#10141f": "#19191b",
    "#10141c": "#19191b",
    "#151b27": "#19191b",
    "#141a24": "#19191b",
    "#161b24": "#19191b",
    "#1c2536": "#19191b",
    # raised surfaces
    "#1a2130": "#232325",
    "#1a2230": "#232325",
    "#1c263c": "#232325",
    "#202a3a": "#232325",
    "#232b3d": "#232325",
    "#2a3348": "#232325",
    "#232c42": "#232325",
    "#1e293b": "#232325",
    # hairlines
    "#2a3142": "#2a2a2c",
    "#2f3a4d": "#2a2a2c",
    "#334155": "#2a2a2c",
    "#3b4458": "#2a2a2c",
    "#3d4a60": "#2a2a2c",
    "#1e2430": "#2a2a2c",
    "#1e2636": "#2a2a2c",
    "#1e2534": "#2a2a2c",
    "#252b38": "#2a2a2c",
    "#2b3446": "#2a2a2c",
    "#52607a": "#3a3a3d",
    "#4a5568": "#3a3a3d",
    # violet family -> warm amber
    "#8b5cf6": "#d9822b",
    "#a78bfa": "#e0a45f",
    "#7c3aed": "#b8681f",
    "#6d28d9": "#8f5216",
    "#9d71f7": "#d9822b",
    "#6366f1": "#b8681f",
    "#4c1d95": "#6b4a22",
    "#c4b5fd": "#e0a45f",
    "#8b54f5": "#d9822b",
    "#a855f7": "#85858b",
    "#f9a8d4": "#85858b",
    "#e879f9": "#85858b",
    "#c084fc": "#85858b",
    "#ec4899": "#85858b",
    "#f472b6": "#85858b",
    # warm accents
    "#fbbf24": "#d9822b",
    "#fcd34d": "#d9822b",
    "#facc15": "#d9822b",
    "#f59e0b": "#d9822b",
    "#fef3c7": "#e0a45f",
    # teal family -> ramp, amber where teal was the brand accent
    "#14b8a6": "#d9822b",
    "#0f766e": "#b8681f",
    "#0d9488": "#b8681f",
    "#2dd4bf": "#a1a1a6",
    "#5eead4": "#a1a1a6",
    "#22d3ee": "#85858b",
    "#67e8f9": "#85858b",
    "#06b6d4": "#85858b",
    "#93c5fd": "#85858b",
    # semantics, toned
    "#22c55e": "#4cc38a",
    "#4ade80": "#4cc38a",
    "#34d399": "#4cc38a",
    "#86efac": "#4cc38a",
    "#ef4444": "#e5484d",
    "#dc2626": "#e5484d",
    "#f87171": "#e08585",
    "#fca5a5": "#e08585",
    "#7f1d1d": "#4a2527",
    "#2a1216": "#23161a",
    "#1a3d2a": "#2a2a2c",
    "#0f2a1c": "#19191b",
    "#0e1a15": "#19191b",
    "#1f4d3f": "#2a2a2c",
    "#1d4744": "#6b4a22",
    "#3f6d66": "#4a3520",
    "#5eead4": "#a1a1a6",
    # second slate family used by Widgets / Soundpad / Actions views
    "#e8ecf5": "#ededed",
    "#b8c1cf": "#a1a1a6",
    "#9aa7bc": "#85858b",
    "#7f8aa3": "#85858b",
    "#4b5876": "#3a3a3d",
    "#3d4a63": "#3a3a3d",
    "#242b36": "#2a2a2c",
    "#26314a": "#2a2a2c",
    "#2d3748": "#2a2a2c",
    "#263246": "#232325",
    "#232d42": "#232325",
    "#1c2434": "#19191b",
    "#10141a": "#19191b",
    "#111827": "#141415",
    "#141c2c": "#232325",
    "#1d2340": "#232325",
    "#0a0f19": "#141415",
    "#c9d1e0": "#a1a1a6",
    "#101827": "#19191b",
    "#9aa4b8": "#85858b",
    "#0e1420": "#141415",
    "#0d1320": "#141415",
    "#121620": "#19191b",
    "#5b6472": "#85858b",
    "#c3cddc": "#a1a1a6",
    "#dbe2ec": "#ededed",
    "#1e1b4b": "#232325",
    "#4b5568": "#3a3a3d",
    "#0a0d12": "#141415",
    "#134e4a": "#232325",
    "#38bdf8": "#a1a1a6",
    "#1e2942": "#19191b",
    "#e5e7eb": "#ededed",
    "#242424": "#2a2a2c",
    "#1a2233": "#19191b",
    "#070910": "#141415",
    "#0b1220": "#141415",
    "#1a2030": "#2a2a2c",
    "#1f2937": "#2a2a2c",
    "#161c28": "#232325",
    "#1e2535": "#232325",
    "#231419": "#2a1719",
    "#2a3446": "#2a2a2c",
    "#2b3444": "#2a2a2c",
    "#2e1a20": "#351d1f",
    "#1a0f13": "#201214",
    "#5b2b33": "#6d3838",
    "#7f3540": "#854040",
    "#fda4af": "#e08a86",
    "#4b5563": "#85858b",
    "#4f46e5": "#b8681f",
    "#7d8aa0": "#85858b",
    "#e2e8f0": "#ededed",
    "#1e3a5f": "#8f5216",
}
RGB = {
    "rgba(139, 92, 246": "rgba(217, 130, 43",
    "rgba(139,92,246": "rgba(217,130,43",
    "rgba(103, 232, 249": "rgba(237, 237, 237",
    "rgba(103,232,249": "rgba(237,237,237",
    "rgba(34, 211, 238": "rgba(217, 130, 43",
    "rgba(34,211,238": "rgba(217,130,43",
    "rgba(76, 53, 171": "rgba(35, 35, 37",
    "rgba(76,53,171": "rgba(35,35,37",
}


def convert(text: str) -> str:
    def hex_sub(m):
        return HEX.get(m.group(0).lower(), m.group(0))

    out = re.sub(r"#[0-9a-fA-F]{6}", hex_sub, text)
    for a, b in RGB.items():
        out = out.replace(a, b)
    return out


changed = []
for f in sorted(QML.rglob("*.qml")):
    t = f.read_text()
    c = convert(t)
    if c != t:
        f.write_text(c)
        changed.append(f)
print(f"{len(changed)} files updated")
