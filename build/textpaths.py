#!/usr/bin/env python3
"""Convert a string into SVG path data for a given font, so the README holds no
dependency on a font being installed on the reader's machine."""

from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen


def text_paths(woff_path, text, size, tracking=0.0):
    """Return (path_d, advance_width, bbox) for `text` rendered at `size` px.

    tracking is a fraction of font size added between glyphs.
    Coordinates have y pointing DOWN (SVG convention), origin at baseline-left.
    """
    font = TTFont(woff_path)
    upem = font["head"].unitsPerEm
    glyphset = font.getGlyphSet()
    cmap = font.getBestCmap()
    hmtx = font["hmtx"]

    scale = size / upem
    tracking_units = tracking * size / scale  # in font units

    pen_paths = []
    x = 0.0
    for ch in text:
        gname = cmap.get(ord(ch))
        if gname is None:
            x += size * 0.3
            continue
        pen = SVGPathPen(glyphset)
        # flip y: SVG y grows downward
        tpen = TransformPen(pen, (scale, 0, 0, -scale, x, 0))
        glyphset[gname].draw(tpen)
        d = pen.getCommands()
        if d:
            pen_paths.append(d)
        adv = hmtx[gname][0]
        x += adv * scale + tracking_units * scale

    total = x - tracking_units * scale
    return " ".join(pen_paths), total


if __name__ == "__main__":
    d, w = text_paths("/tmp/fontwork/package/files/space-grotesk-latin-700-normal.woff",
                      "SAI HIREN", 100, tracking=0.02)
    print("width", round(w, 1), "d length", len(d))
