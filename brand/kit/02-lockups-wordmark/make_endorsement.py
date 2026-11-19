#!/usr/bin/env python3
"""Draw the Unconventionalists endorsement as outlines, for a venture (brand guidelines v1.1, "Ventures").

The endorsement is one line: the parent's rocket (medium cut) at 2.2 em, "an" in the venture's interface face,
"Unconventionalists" in Libre Caslon Text at 1.2 em, "company" in the venture's face, and the venture's number
("No. 01"). Everything is outlined, so the file needs no font to render.

  python3 make_endorsement.py --face Venture-Regular.ttf --number 1 --colour "#5b6170" --out venture-endorsement.svg
  python3 make_endorsement.py --word --out unconventionalists-word.svg

--word writes the outlined word alone, in currentColor, for the web: set it at a height of 1.476em with
vertical-align: -0.312em beside live text, and the venture never loads Caslon for one word.

Needs Python 3 with fontTools and uharfbuzz (pip install fonttools uharfbuzz). Run it from the kit's
02-lockups-wordmark folder, or pass --kit with the kit's folder.
"""
import argparse
import os
import re
import sys

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))


def shape(font_path, text, size, x0, baseline, a_int=False):
    """Outline `text` set in the font at `size` px, its baseline at `baseline`, starting at x0. Returns (path, x_end)."""
    blob = hb.Blob.from_file_path(font_path)
    face = hb.Face(blob)
    font = hb.Font(face)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": True})
    tt = TTFont(font_path)
    gs = tt.getGlyphSet()
    order = tt.getGlyphOrder()
    scale = size / tt["head"].unitsPerEm
    pen = SVGPathPen(gs, ntos=lambda v: str(round(v)) if a_int else f"{v:.1f}".rstrip("0").rstrip("."))
    x = 0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        name = order[info.codepoint]
        t = TransformPen(pen, (scale, 0, 0, -scale, x0 + (x + pos.x_offset) * scale, baseline - pos.y_offset * scale))
        gs[name].draw(t)
        x += pos.x_advance
    return pen.getCommands(), x0 + x * scale


def rocket(kit, x, top, height):
    """The rocket, medium cut, from the kit's own master, scaled to `height` px with its box's left edge at x."""
    src = open(os.path.join(kit, "01-marks", "rocket-e11-medium-slate.svg"), encoding="utf-8").read()
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', src).group(1).split()]
    inner = src[src.index(">", src.index("<svg")) + 1:src.rindex("</svg>")]
    s = height / vb[3]
    return f'<g transform="translate({x:.1f} {top:.1f}) scale({s:.4f})" style="color:currentColor">{inner}</g>', vb[2] * s


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--face", help="the venture's interface face, a .ttf or .otf (static regular weight)")
    ap.add_argument("--number", type=int, help="the venture's number, given in order of launch (1 gives No. 01)")
    ap.add_argument("--colour", default="currentColor", help='the venture\'s muted text colour, e.g. "#5b6170"')
    ap.add_argument("--word", action="store_true", help="write the outlined word alone, for the web")
    ap.add_argument("--kit", default=os.path.abspath(os.path.join(HERE, "..")), help="the brand kit's folder")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    caslon = os.path.join(a.kit, "04-fonts", "LibreCaslonTextRegular.ttf")

    if a.word:
        # Font units: the box runs from the ascender (970) to the descender (260), so at 1.2em of the text it is
        # 1.476em tall and sits 0.312em below the baseline.
        d, end = shape(caslon, "Unconventionalists", 1000, 0, 0, a_int=True)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -970 {end:.0f} 1230" role="img" '
               f'aria-label="Unconventionalists"><path fill="currentColor" d="{d}"/></svg>\n')
        open(a.out, "w", encoding="utf-8").write(svg)
        print(f"Wrote {a.out}: {len(svg.encode())} bytes")
        return 0

    if not a.face or a.number is None:
        sys.exit("--face and --number are needed for a venture's line (or --word for the word alone)")
    em, pad = 100.0, 50.0
    height = em * 3.0
    baseline = pad + em * 1.33
    mark, mark_w = rocket(a.kit, pad, pad, em * 2.2)
    x = pad + mark_w + em * 0.45
    parts = []
    space = em * 0.28
    d, x = shape(a.face, "an", em, x, baseline); parts.append(d); x += space
    d, x = shape(caslon, "Unconventionalists", em * 1.2, x, baseline); parts.append(d); x += space
    d, x = shape(a.face, f"company · No. {a.number:02d}", em, x, baseline); parts.append(d)
    width = x + pad
    colour = a.colour
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width:.0f} {height:.0f}" width="{width:.0f}" '
           f'height="{height:.0f}" role="img" aria-label="an Unconventionalists company, No. {a.number:02d}" '
           f'style="color:{colour}">{mark}<path fill="currentColor" d="{" ".join(parts)}"/></svg>\n')
    open(a.out, "w", encoding="utf-8").write(svg)
    print(f"Wrote {a.out}: {width:.0f} x {height:.0f}, {len(svg.encode())} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
