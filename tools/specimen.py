"""Render scalable specimens directly from the distributed font. SPDX-License-Identifier: MIT"""
from html import escape

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

from build import LATIN, ROOT, STEM, UKRAINIAN

SAMPLE = "AA 1234 AA"
DOCS = ROOT / "docs"
FONT = TTFont(ROOT / "fonts" / (STEM + ".otf"))
GLYPHS = FONT.getGlyphSet()
CMAP = FONT.getBestCmap()


def paths(text):
    """Use the actual hmtx advances and the default writing direction."""
    out, x = [], 0
    for ch in text:
        glyph = GLYPHS[CMAP[ord(ch)]]
        pen = SVGPathPen(GLYPHS)
        glyph.draw(pen)
        if pen.getCommands():
            out.append(f'<path transform="translate({x} 0)" d="{pen.getCommands()}"/>')
        x += glyph.width
    return "\n".join(out)


def save(name, height, title, body):
    (DOCS / (name + ".svg")).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="1440" height="{height}" '
        f'viewBox="0 0 1440 {height}" role="img">\n<title>{escape(title)}</title>\n'
        f'{body}\n</svg>\n', encoding="utf-8")


def sample():
    save("sample", 420, SAMPLE, f"""
<defs>
  <linearGradient id="paper" x2="0" y2="1">
    <stop stop-color="#ffffff"/><stop offset="1" stop-color="#eaeef2"/>
  </linearGradient>
  <linearGradient id="back" x2="1" y2=".5">
    <stop stop-color="#17345e"/><stop offset="1" stop-color="#0a182d"/>
  </linearGradient>
  <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse">
    <path d="M28 0H0V28" stroke="#b8d9ff" stroke-opacity=".12" fill="none"/>
  </pattern>
  <clipPath id="face"><rect x="66" y="66" width="5068" height="988" rx="70"/></clipPath>
  <g id="sample" transform="translate(425 910) scale(1 -1)">
    {paths(SAMPLE)}
  </g>
</defs>
<rect width="1440" height="420" fill="url(#back)"/>
<rect width="1440" height="420" fill="url(#grid)"/>
<g transform="translate(96 73) scale(.24)">
  <rect x="8" y="44" width="5200" height="1120" rx="106" fill="#041022" opacity=".46"/>
  <rect y="14" width="5200" height="1120" rx="100" fill="#8b98a9"/>
  <rect width="5200" height="1120" rx="100" fill="url(#paper)"/>
  <g clip-path="url(#face)">
    <rect x="60" y="60" width="354" height="1000" fill="#104aaf"/>
    <path d="M113 221H367V305H113Z" fill="#0297e7"/>
    <path d="M113 305H367V389H113Z" fill="#ffda12"/>
    <path d="M114 714V827 C114 886 195 886 195 827V714 M232 868L285 714H301L354 868 M247 820H339"
      fill="none" stroke="white" stroke-width="24"/>
  </g>
  <rect x="48" y="48" width="5104" height="1024" rx="88" fill="none" stroke="#10151c" stroke-width="40"/>
  <use href="#sample" transform="translate(0 10)" fill="#aeb5be"/>
  <use href="#sample" fill="#10151c"/>
</g>""")


def sheet():
    body = ['<rect width="1440" height="800" fill="#f7f9fc"/>']
    for label, start in [("Латиниця / Latin", 0), ("Українські літери / Ukrainian", 350),
                         ("Цифри / Digits", 573)]:
        body.append(f'<rect x="49" y="{start+38}" width="7" height="25" fill="#075ac8"/>')
        body.append(f'<text x="72" y="{start+60}" fill="#234161" font-family="Arial,sans-serif" '
                    f'font-size="27" font-weight="bold">{label}</text>')
    for row, chars in [(163, LATIN[:13]), (284, LATIN[13:]), (519, UKRAINIAN),
                       (742, "0123456789")]:
        for i, ch in enumerate(chars):
            cx = 720+(i-(len(chars)-1)/2)*103
            width = GLYPHS[CMAP[ord(ch)]].width
            body.append(f'<g transform="translate({cx} {row}) scale(.115 -.115) translate({-width/2} 0)" '
                        f'fill="#101d30">{paths(ch)}</g>')
        body.append(f'<path d="M50 {row+12}H1390" stroke="#c9d6e5" stroke-width="2"/>')
    save("glyphs", 800, f"{LATIN} · {UKRAINIAN} · 0123456789", "\n".join(body))


if __name__ == "__main__":
    DOCS.mkdir(exist_ok=True)
    sample()
    sheet()
