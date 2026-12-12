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


# ---------------------------------------------------------------- charts
class Chart:
    """A simple line/scatter/bar chart in a box of w x h mm, drawn into an SVG.

    xs/ys map data to mm. Axis labels use the book's sans font. Log scales are supported.
    """

    def __init__(self, s: SVG, x0, y0, w, h, xlim, ylim, xlog=False, ylog=False):
        self.s, self.x0, self.y0, self.w, self.h = s, x0, y0, w, h
        self.xlim, self.ylim, self.xlog, self.ylog = xlim, ylim, xlog, ylog

    def _t(self, v, lim, log):
        if log:
            return (math.log10(v) - math.log10(lim[0])) / (math.log10(lim[1]) - math.log10(lim[0]))
        return (v - lim[0]) / (lim[1] - lim[0])

    def X(self, v):
        return self.x0 + self._t(v, self.xlim, self.xlog) * self.w

    def Y(self, v):
        return self.y0 + self.h - self._t(v, self.ylim, self.ylog) * self.h

    def grid(self, yticks=(), xticks=(), yfmt=str, xfmt=str, size=6):
        for v in yticks:
            self.s.line(self.x0, self.Y(v), self.x0 + self.w, self.Y(v), stroke=RULE, sw=0.18)
            self.s.text(self.x0 - 1.4, self.Y(v) + 0.9, yfmt(v), size=size, anchor="end", fill=INK2, family="tight")
        for v in xticks:
            self.s.line(self.X(v), self.y0 + self.h, self.X(v), self.y0 + self.h + 1, stroke=INK, sw=0.25)
            self.s.text(self.X(v), self.y0 + self.h + 3.6, xfmt(v), size=size, anchor="middle", fill=INK2, family="tight")
        self.s.line(self.x0, self.y0 + self.h, self.x0 + self.w, self.y0 + self.h, stroke=INK, sw=0.3)
        return self

    def labels(self, xlabel="", ylabel="", size=6):
        if xlabel:
            self.s.text(self.x0 + self.w / 2, self.y0 + self.h + 7.4, xlabel, size=size, anchor="middle", fill=INK2)
        if ylabel:
            self.s.text(self.x0, self.y0 - 2.2, ylabel, size=size, fill=INK2, weight=600)
        return self

    def line(self, xs, ys, stroke=ACCENT, sw=0.7, **kw):
        self.s.poly([(self.X(x), self.Y(y)) for x, y in zip(xs, ys)], closed=False, stroke=stroke, sw=sw, **kw)
        return self

    def dots(self, xs, ys, r=0.8, fill=ACCENT):
        for x, y in zip(xs, ys):
            self.s.dot(self.X(x), self.Y(y), r, fill=fill)
        return self

    def bars(self, xs, ys, width, fill=ACCENT, base=None):
        b = self.ylim[0] if base is None else base
        for x, y in zip(xs, ys):
            x0 = self.X(x) - width / 2
            self.s.rect(x0, min(self.Y(y), self.Y(b)), width, abs(self.Y(b) - self.Y(y)), fill=fill)
        return self

    def hline(self, v, stroke=INK, sw=0.4, dash=None, label=None, size=6):
        self.s.line(self.x0, self.Y(v), self.x0 + self.w, self.Y(v), stroke=stroke, sw=sw, stroke_dasharray=dash)
        if label:
            self.s.text(self.x0 + self.w, self.Y(v) - 1.2, label, size=size, anchor="end", fill=stroke, weight=650)
        return self
