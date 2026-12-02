"""Fetch and bundle the UI face.

The upstream source is Google Fonts' OFL copy of IBM Plex Sans (a variable font: wght 100-700,
wdth 75-100). Qt picks a style through the name table, so the bundle is three instantiated TTFs
made with fontTools from the upstream file: Regular 400, Medium 500, SemiBold 600, width fixed
at the default 100. `curl -sI` on each URL returns 200 (checked 2026-12-02); the license text
ships next to the fonts.

Run: `.venv/bin/python scratch/shots/fetch_plex.py`
"""

import subprocess
import urllib.request
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

VENDOR = Path("src/stream_cheremsha/assets/fonts")
BASE = "https://raw.githubusercontent.com/google/fonts/main/ofl/ibmplexsans/"
VF_URL = BASE + "IBMPlexSans%5Bwdth%2Cwght%5D.ttf"
OFL_URL = BASE + "OFL.txt"
WORK = Path("/tmp/opencode/plex-vf.ttf")

WEIGHTS = {
    400: ("IBMPlexSans-Regular.ttf", "Regular"),
    500: ("IBMPlexSans-Medium.ttf", "Medium"),
    600: ("IBMPlexSans-SemiBold.ttf", "SemiBold"),
}


def _url_ok(url: str) -> bool:
    out = subprocess.run(["curl", "-sI", "-m", "20", url], capture_output=True, text=True)
    return " 200 " in out.stdout.splitlines()[0]


def _as_static_weight(font: TTFont, wght: int, subfamily: str) -> None:
    """One family, three styles: Qt resolves a weight by the subfamily name + usWeightClass.

    `updateFontNames=True` writes each instance as its own family ("IBM Plex Sans Medium"),
    which Qt reads as three faces: `QFont("IBM Plex Sans", 13, 500)` would then synthesize a
    fake bold. The family stays `IBM Plex Sans`, the subfamily is the weight, and the
    weight class is the axis value.
    """
    name = font["name"]
    for plat, enc, lang in ((3, 1, 0x409), (1, 0, 0)):
        name.setName("IBM Plex Sans", 1, plat, enc, lang)
        name.setName(subfamily, 2, plat, enc, lang)
        name.setName(f"IBM Plex Sans {subfamily}", 4, plat, enc, lang)
    font["OS/2"].usWeightClass = wght


def main() -> None:
    for url in (VF_URL, OFL_URL):
        assert _url_ok(url), url
    if not WORK.exists():
        urllib.request.urlretrieve(VF_URL, WORK)
    VENDOR.mkdir(parents=True, exist_ok=True)
    for wght, (name, subfamily) in WEIGHTS.items():
        font = instantiateVariableFont(
            TTFont(str(WORK)), {"wght": wght, "wdth": 100}, updateFontNames=True
        )
        _as_static_weight(font, wght, subfamily)
        font.save(str(VENDOR / name))
    (VENDOR / "OFL.txt").write_text(urllib.request.urlopen(OFL_URL).read().decode())
    for name, subfamily in WEIGHTS.values():
        f = TTFont(str(VENDOR / name))
        names = {r.nameID: str(r) for r in f["name"].names if r.nameID in (1, 2, 6)}
        print(
            name,
            subfamily,
            names,
            "usWeightClass:",
            f["OS/2"].usWeightClass,
            "fvar axes:",
            len(f["fvar"].axes) if "fvar" in f else 0,
        )


if __name__ == "__main__":
    main()
