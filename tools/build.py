"""Build the two desktop fonts from the same cubic paths. SPDX-License-Identifier: MIT"""
import json
from pathlib import Path

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.svgLib.path import parse_path

ROOT = Path(__file__).resolve().parents[1]
FAMILY = "Ukrainian License Plate Font"
STEM = "UkrainianLicensePlateFont-Regular"
VERSION = "1.101"
LATIN = "ABCDEFGHIJKLMNOPQRSTUVXYZ"
UKRAINIAN = "АВЕІКМНОРСТХ"
DIGITS = "zero one two three four five six seven eight nine".split()
ORDER = [".notdef", "space", *LATIN, *DIGITS]
# Fixed OpenType timestamp (1904 epoch) for byte-identical rebuilds.
TIMESTAMP = 3850070400


def character_map():
    cmap = {32: "space", 160: "space"}
    for text, equivalents in [(LATIN, LATIN), (UKRAINIAN, "ABEIKMHOPCTX")]:
        for ch, glyph in zip(text, equivalents, strict=True):
            cmap[ord(ch)] = cmap[ord(ch.lower())] = glyph
    cmap.update({ord(str(i)): name for i, name in enumerate(DIGITS)})
    return cmap


def draw(path, pen):
    # SVG closes a contour with a line. Font contours already close implicitly.
    recording = RecordingPen()
    parse_path(path, recording)
    for i, (op, points) in enumerate(recording.value):
        if op == "moveTo":
            start = points
        if op == "lineTo" and points == start and recording.value[i+1][0] == "closePath":
            continue
        getattr(pen, op)(*points)


def build(ttf):
    source = json.loads((ROOT / "sources/glyphs.json").read_text(encoding="utf-8"))
    if set(source) != set(ORDER[2:]):
        raise ValueError("The source must contain exactly the 35 registration glyphs.")
    license_text = (ROOT / "OFL.txt").read_text(encoding="utf-8").strip()
    notice = license_text.splitlines()[0]
    font = FontBuilder(1000, isTTF=ttf)
    font.font.recalcTimestamp = False
    head = font.font["head"]
    head.created = head.modified = TIMESTAMP
    head.fontRevision = float(VERSION)
    font.setupGlyphOrder(ORDER)
    font.setupCharacterMap(character_map())
    metrics = {".notdef": (500, 0), "space": (300, 0)}
    metrics.update({name: (item["advance"], 40) for name, item in source.items()})
    font.setupHorizontalMetrics(metrics)
    font.setupHorizontalHeader(ascent=780, descent=-120)
    font.setupNameTable(dict(
        copyright=notice,
        familyName=FAMILY, styleName="Regular", fullName=FAMILY + " Regular",
        psName=STEM, uniqueFontIdentifier=STEM + " " + VERSION,
        version="Version " + VERSION,
        description=("Independent digital reconstruction of Ukrainian registration lettering. "
                     "Based on the 70 mm grids in annexes 7 and 8 to the requirements "
                     "approved by Ukrainian MIA Order No. 166 of 2 March 2021."),
        licenseDescription=license_text,
        licenseInfoURL="https://openfontlicense.org/open-font-license-official-text/",
    ))
    font.setupOS2(sTypoAscender=780, sTypoDescender=-120, sTypoLineGap=0,
                  usWinAscent=800, usWinDescent=150, sCapHeight=700,
                  achVendID="UKRP", fsType=0)
    font.setupPost()
    outlines = {}
    for name in ORDER:
        pen = TTGlyphPen(None) if ttf else T2CharStringPen(metrics[name][0], None)
        if name in source:
            target = Cu2QuPen(pen, max_err=0.35, reverse_direction=True) if ttf else pen
            draw(source[name]["path"], target)
        outlines[name] = pen.glyph() if ttf else pen.getCharString()
    if ttf:
        font.setupGlyf(outlines)
    else:
        font.setupCFF(STEM, {"FamilyName": FAMILY, "FullName": FAMILY + " Regular",
                             "Notice": notice, "version": VERSION}, outlines, {})
    output = ROOT / "fonts" / (STEM + (".ttf" if ttf else ".otf"))
    output.parent.mkdir(exist_ok=True)
    font.save(output)
    print(output.relative_to(ROOT))


if __name__ == "__main__":
    build(ttf=False)
    build(ttf=True)
