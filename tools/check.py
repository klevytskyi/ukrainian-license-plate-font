"""Verify public fonts and their specimen. SPDX-License-Identifier: MIT"""
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.ttLib import TTFont
from xml.etree import ElementTree

from build import FAMILY, LATIN, ORDER, ROOT, STEM, UKRAINIAN, character_map

license_text = (ROOT / "OFL.txt").read_text(encoding="utf-8").strip()
advances = []
for ext in ("otf", "ttf"):
    with TTFont(ROOT / "fonts" / (STEM + "." + ext)) as font:
        names = font["name"]
        assert names.getDebugName(1) == FAMILY
        assert names.getDebugName(6) == STEM
        assert names.getDebugName(13) == license_text
        assert font["OS/2"].fsType == 0
        assert font["head"].unitsPerEm == 1000 and font["OS/2"].sCapHeight == 700
        assert font.getGlyphOrder() == ORDER
        cmap, glyphs = font.getBestCmap(), font.getGlyphSet()
        assert cmap == character_map() and len(cmap) == 86
        assert "W" not in ORDER and cmap[32] == cmap[160] == "space"
        for cyr, lat in zip(UKRAINIAN, "ABEIKMHOPCTX", strict=True):
            assert cmap[ord(cyr)] == cmap[ord(lat)] == cmap[ord(cyr.lower())]
        for char in LATIN + "0123456789":
            glyph = glyphs[cmap[ord(char)]]
            bounds, commands = BoundsPen(glyphs), RecordingPen()
            glyph.draw(bounds)
            glyph.draw(commands)
            assert bounds.bounds == (40, 0, glyph.width - 40, 700), (ext, char)
            loops = 3 if char in "B8" else 2 if char in "ADOPQR069" else 1
            for command in ("moveTo", "closePath"):
                assert sum(op == command for op, _ in commands.value) == loops, (ext, char)
        advances.append(font["hmtx"].metrics.copy())
        assert sum(glyphs[cmap[ord(c)]].width for c in "AA 1234 AA") == 4711
assert advances[0] == advances[1]
for name in ("sample", "glyphs"):
    svg = ElementTree.parse(ROOT / "docs" / (name + ".svg"))
    assert svg.find(".//{*}path") is not None
    assert not svg.findall(".//{*}image")
print("OK · 2 formats · 35 outlines · 86 code points · metrics · licence · specimens")
