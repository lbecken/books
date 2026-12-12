"""Tiny SVG toolkit for the book's diagrams.

Coordinates are in millimetres (the viewBox is in mm and the SVG is sized in mm), so a
diagram drawn 80 wide is exactly 80 mm wide on the page. Colours are CSS variables
(var(--accent), var(--ink) ...) so a diagram takes on the colour of the part it sits in.
Text uses the book's fonts because the SVG is inlined into the page.
"""
from __future__ import annotations

import math
from pathlib import Path
from xml.sax.saxutils import escape

PT = 0.352778  # 1 pt in mm
OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams"

ACCENT = "var(--accent)"
ACCENT_DEEP = "var(--accent-deep)"
TINT = "var(--tint)"
TINT2 = "var(--tint-2)"
INK = "var(--ink)"
INK2 = "var(--ink-2)"
INK3 = "var(--ink-3)"
NAVY = "var(--navy)"
PAPER = "var(--paper)"
RULE = "var(--rule)"

PART_COLOURS = ["#C8323F", "#A35F17", "#16806F", "#2D58A6", "#7B3E97",
                "#2E7A3C", "#C4501A", "#0B6A8A", "#B02E77", "#8A6A00"]


def f(x: float) -> str:
    s = f"{x:.3f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


class SVG:
    def __init__(self, w: float, h: float, cls: str = "dg"):
        self.w, self.h, self.cls = w, h, cls
        self.items: list[str] = []
        self.defs: list[str] = []

    # ----- primitives -----
    def add(self, s: str) -> "SVG":
        self.items.append(s)
        return self

    def attrs(self, **kw) -> str:
        out = []
        for k, v in kw.items():
            if v is None:
                continue
            k = k.rstrip("_").replace("_", "-")
            out.append(f'{k}="{f(v) if isinstance(v, (int, float)) else escape(str(v), {chr(34): "&quot;"})}"')
        return " ".join(out)

    def line(self, x1, y1, x2, y2, stroke=INK, sw=0.3, **kw):
        return self.add(f"<line {self.attrs(x1=x1, y1=y1, x2=x2, y2=y2, stroke=stroke, stroke_width=sw, **kw)}/>")

    def circle(self, cx, cy, r, fill="none", stroke=INK, sw=0.3, **kw):
        return self.add(f"<circle {self.attrs(cx=cx, cy=cy, r=r, fill=fill, stroke=stroke, stroke_width=sw, **kw)}/>")

    def rect(self, x, y, w, h, fill="none", stroke="none", sw=0.3, **kw):
        return self.add(f"<rect {self.attrs(x=x, y=y, width=w, height=h, fill=fill, stroke=stroke, stroke_width=sw, **kw)}/>")

    def poly(self, pts, fill="none", stroke=INK, sw=0.3, closed=True, **kw):
        tag = "polygon" if closed else "polyline"
        p = " ".join(f"{f(x)},{f(y)}" for x, y in pts)
        kw.setdefault("stroke_linejoin", "round")
        return self.add(f"<{tag} {self.attrs(points=p, fill=fill, stroke=stroke, stroke_width=sw, **kw)}/>")

    def path(self, d, fill="none", stroke=INK, sw=0.3, **kw):
        kw.setdefault("stroke_linejoin", "round")
        kw.setdefault("stroke_linecap", "round")
        return self.add(f"<path {self.attrs(d=d, fill=fill, stroke=stroke, stroke_width=sw, **kw)}/>")

    def text(self, x, y, s, size=7, anchor="start", weight=500, fill=INK, family=None, italic=False,
             cls=None, raw=False, **kw):
        style = f"font-size:{f(size * PT)}px;font-weight:{weight}"
        if family == "serif":
            style += ";font-family:var(--serif)"
        elif family == "mono":
            style += ";font-family:var(--mono)"
        elif family == "tight":
            style += ";font-family:var(--sans-tight)"
        if italic:
            style += ";font-style:italic"
        body = s if raw else escape(s)
        return self.add(f"<text {self.attrs(x=x, y=y, text_anchor=anchor, fill=fill, class_=cls, style=style, **kw)}>{body}</text>")

    def group(self, inner: "SVG", tx=0.0, ty=0.0, scale=1.0):
        t = f"translate({f(tx)} {f(ty)})" + (f" scale({f(scale)})" if scale != 1 else "")
        self.items.append(f'<g transform="{t}">' + "".join(inner.items) + "</g>")
        self.defs.extend(inner.defs)
        return self

    # ----- helpers -----
    def regular_polygon(self, cx, cy, r, n, rot=-math.pi / 2, **kw):
        pts = [(cx + r * math.cos(rot + 2 * math.pi * k / n), cy + r * math.sin(rot + 2 * math.pi * k / n)) for k in range(n)]
        return self.poly(pts, **kw)

    def arrow(self, x1, y1, x2, y2, stroke=INK, sw=0.3, head=1.6):
        self.line(x1, y1, x2, y2, stroke=stroke, sw=sw)
        a = math.atan2(y2 - y1, x2 - x1)
        p1 = (x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4))
        p2 = (x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4))
        return self.poly([(x2, y2), p1, p2], fill=stroke, stroke="none")

    def dot(self, x, y, r=0.7, fill=ACCENT, stroke=PAPER, sw=0.25):
        return self.circle(x, y, r, fill=fill, stroke=stroke, sw=sw)

    def svg(self) -> str:
        defs = f"<defs>{''.join(self.defs)}</defs>" if self.defs else ""
        return (f'<svg xmlns="http://www.w3.org/2000/svg" class="{self.cls}" viewBox="0 0 {f(self.w)} {f(self.h)}" '
                f'width="{f(self.w)}mm" height="{f(self.h)}mm">{defs}{"".join(self.items)}</svg>')

    def save(self, name: str) -> Path:
        OUT.mkdir(parents=True, exist_ok=True)
        p = OUT / name
        p.write_text(self.svg())
        return p
