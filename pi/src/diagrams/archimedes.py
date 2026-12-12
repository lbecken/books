"""Diagrams for the spread 'Trapping pi: the 96-sided polygon' (Part 2)."""
import math
from fractions import Fraction

from lib import ACCENT, ACCENT_DEEP, INK, INK2, INK3, NAVY, PAPER, RULE, TINT, TINT2, SVG


def bounds(n: int) -> tuple[float, float]:
    """Perimeters of the inscribed and circumscribed regular n-gons for a circle of diameter 1."""
    return n * math.sin(math.pi / n), n * math.tan(math.pi / n)


def polygons_row() -> SVG:
    """Four panels: the circle caught between inscribed and circumscribed 6-, 12-, 24- and 96-gons."""
    W, H = 178, 52
    s = SVG(W, H)
    ns = [6, 12, 24, 96]
    R = 16.0
    pitch = W / 4
    for i, n in enumerate(ns):
        cx, cy = pitch * i + pitch / 2, 19.5
        lo, hi = bounds(n)
        # outer polygon (circumscribed): vertex radius R / cos(pi/n), rotated so an edge is on top
        rot = -math.pi / 2 + math.pi / n
        s.regular_polygon(cx, cy, R / math.cos(math.pi / n), n, rot=rot, fill=TINT2, stroke=ACCENT, sw=0.35)
        s.circle(cx, cy, R, fill=PAPER, stroke=INK, sw=0.45)
        s.regular_polygon(cx, cy, R, n, rot=rot, fill=TINT, stroke=NAVY, sw=0.3)
        s.circle(cx, cy, 0.5, fill=INK, stroke="none")
        if n == 6:
            # show the six equilateral triangles
            for k in range(6):
                a = rot + 2 * math.pi * k / 6
                s.line(cx, cy, cx + R * math.cos(a), cy + R * math.sin(a), stroke=NAVY, sw=0.18, stroke_dasharray="0.8 0.6")
        s.text(cx, 43.2, f"{n} sides", size=9, anchor="middle", weight=750, family="tight")
        s.text(cx, 48.4, f"{lo:.4f} < π < {hi:.4f}", size=7.2, anchor="middle", weight=500, family="mono", fill=INK2)
        if i < 3:
            ax = pitch * (i + 1)
            s.arrow(ax - 3.5, cy, ax + 3.5, cy, stroke=INK3, sw=0.3, head=1.3)
            s.text(ax, cy - 2.4, "×2", size=6.5, anchor="middle", weight=700, family="tight", fill=INK3)
    return s


def hexagon_wedge() -> SVG:
    """One sixth of the hexagon picture, for the maths box: inner side = r, outer half-side = r/sqrt(3)."""
    W, H = 52, 40
    s = SVG(W, H)
    ox, oy, r = 26, 37, 30
    a1, a2 = -math.pi / 2 - math.pi / 6, -math.pi / 2 + math.pi / 6
    # circle arc
    s.path(f"M {ox + r*math.cos(a1-0.18):.3f} {oy + r*math.sin(a1-0.18):.3f} A {r} {r} 0 0 1 {ox + r*math.cos(a2+0.18):.3f} {oy + r*math.sin(a2+0.18):.3f}",
           stroke=INK, sw=0.45)
    A = (ox + r * math.cos(a1), oy + r * math.sin(a1))
    B = (ox + r * math.cos(a2), oy + r * math.sin(a2))
    t = r / math.cos(math.pi / 6)
    Ao = (ox + t * math.cos(a1), oy + t * math.sin(a1))
    Bo = (ox + t * math.cos(a2), oy + t * math.sin(a2))
    s.poly([(ox, oy), Ao, Bo], fill=TINT2, stroke=ACCENT, sw=0.35)
    s.poly([(ox, oy), A, B], fill=TINT, stroke=NAVY, sw=0.35)
    M = (ox, oy - r)
    s.line(ox, oy, *M, stroke=INK, sw=0.25, stroke_dasharray="0.8 0.6")
    # right-angle mark at the tangent point
    s.poly([(M[0], M[1] + 1.6), (M[0] + 1.6, M[1] + 1.6), (M[0] + 1.6, M[1])], closed=False, stroke=INK, sw=0.2)
    s.text(ox - 1.4, oy - r / 2, "r", size=8.5, anchor="end", family="serif", italic=True, weight=500)
    s.text((ox + A[0]) / 2 - 2.2, (oy + A[1]) / 2 + 1, "r", size=8.5, anchor="end", family="serif", italic=True, fill=NAVY)
    s.text(ox, A[1] + 3.6, "r", size=8.5, anchor="middle", family="serif", italic=True, fill=NAVY)
    s.text((M[0] + Bo[0]) / 2, M[1] - 1.6, "r/√3", size=7.5, anchor="middle", family="serif", italic=True, fill=ACCENT_DEEP)
    s.text(ox + 2.2, oy - 6.2, "30°", size=6.5, anchor="start", weight=600, family="tight")
    s.path(f"M {ox} {oy - 5} A 5 5 0 0 1 {ox + 5*math.sin(math.pi/6):.3f} {oy - 5*math.cos(math.pi/6):.3f}", stroke=INK, sw=0.2)
    s.text(ox, oy + 2.8, "centre", size=6, anchor="middle", fill=INK2)
    return s


def number_line() -> SVG:
    """Zoom on the number line between 3.140 and 3.144: Archimedes' fractions and the true 96-gon bounds."""
    W, H = 84, 25
    s = SVG(W, H)
    x0, x1, v0, v1 = 4, 80, 3.1400, 3.1440
    X = lambda v: x0 + (v - v0) / (v1 - v0) * (x1 - x0)
    y = 13
    lo96, hi96 = bounds(96)
    s.rect(X(223 / 71), y - 2.2, X(22 / 7) - X(223 / 71), 4.4, fill=TINT2)
    s.rect(X(lo96), y - 1.1, X(hi96) - X(lo96), 2.2, fill=ACCENT, opacity=0.35)
    s.line(x0, y, x1, y, stroke=INK, sw=0.35)
    for k in range(0, 5):
        v = 3.140 + k * 0.001
        s.line(X(v), y - 1.2, X(v), y + 1.2, stroke=INK, sw=0.25)
        s.text(X(v), y + 4.6, f"{v:.3f}", size=6, anchor="middle", fill=INK2, family="mono")
    for v, lab, up in [(223 / 71, "223⁄71", True), (math.pi, "π", True), (22 / 7, "22⁄7", True)]:
        s.line(X(v), y - 3.4, X(v), y + 0.2, stroke=ACCENT_DEEP if lab != "π" else INK, sw=0.4)
        s.text(X(v), y - 4.6, lab, size=8 if lab == "π" else 7, anchor="middle", weight=750,
               family="serif", fill=INK if lab == "π" else ACCENT_DEEP)
    s.text(X((lo96 + hi96) / 2), y + 9.8, "true 96-gon bounds (shaded)", size=5.8, anchor="middle", fill=INK2)
    return s


def rings_to_triangle() -> SVG:
    """Archimedes' Proposition 1: unroll the rings of a circle into a triangle of base 2*pi*r and height r."""
    W, H = 104, 40
    s = SVG(W, H)
    k = 8
    R = 17
    cx, cy = 20, 20
    cols = [ACCENT, TINT2]
    for i in range(k, 0, -1):
        s.circle(cx, cy, R * i / k, fill=cols[i % 2], stroke="none")
    s.circle(cx, cy, R, fill="none", stroke=INK, sw=0.4)
    s.line(cx, cy, cx, cy - R, stroke=INK, sw=0.3)
    s.text(cx + 1.2, cy - R / 2, "r", size=8, family="serif", italic=True, weight=600)
    s.arrow(40, 20, 47, 20, stroke=INK3, sw=0.35, head=1.4)
    s.text(43.5, 17.2, "unroll", size=6, anchor="middle", fill=INK2, weight=600)
    # triangle made of strips: ring i (radius ~ i/k R) becomes a strip of length 2*pi*(i/k)R
    base = 2 * math.pi * R * 0.5         # drawn at half scale horizontally so it fits
    tx, ty = 52, 37
    h = 2 * R / 1.0 * 0.85                # height drawn to the same scale as r
    h = R
    for i in range(k, 0, -1):
        y0 = ty - h * (k - i) / k
        y1 = ty - h * (k - i + 1) / k
        L0 = base * i / k
        L1 = base * (i - 1) / k
        s.poly([(tx, y0), (tx + L0, y0), (tx + L1, y1), (tx, y1)], fill=cols[i % 2], stroke="none")
    s.poly([(tx, ty), (tx + base, ty), (tx, ty - h)], fill="none", stroke=INK, sw=0.4)
    s.text(tx + base / 2, ty + 2.9, "base = circumference = 2πr", size=6.2, anchor="middle", weight=600, fill=INK)
    s.text(tx - 1.2, ty - h / 2 + 1, "r", size=8, anchor="end", family="serif", italic=True, weight=600)
    return s


if __name__ == "__main__":
    rings_to_triangle().save("archimedes-rings.svg")
    polygons_row().save("archimedes-polygons.svg")
    hexagon_wedge().save("archimedes-hexagon.svg")
    number_line().save("archimedes-numberline.svg")
    # Print the numbers used in the text, so they can be checked against the page.
    print(" n   inside     outside    gap")
    for n in [6, 12, 24, 48, 96, 192, 384, 768, 1536, 3072]:
        lo, hi = bounds(n)
        print(f"{n:5d} {lo:.6f}  {hi:.6f}  {hi - lo:.6f}")
    lo, hi = bounds(96)
    print("223/71 =", 223 / 71, " 22/7 =", 22 / 7)
    print("gap between 96-gons on a 0.9 m circle (mm):", 450 * (1 / math.cos(math.pi / 96) - math.cos(math.pi / 96)))
    print("perimeter difference on a 1 m circle (mm):", 1000 * (hi - lo))
    # Archimedes' recurrence, exactly as in the maths box (unit diameter)
    a, b = 2 * math.sqrt(3), 3.0
    for n in [6, 12, 24, 48, 96]:
        print(f"recurrence n={n}: outer {a:.6f} inner {b:.6f}")
        a = 2 * a * b / (a + b)
        b = math.sqrt(a * b)
    print("265/153 =", 265 / 153, " sqrt3 =", math.sqrt(3), " 1351/780 =", 1351 / 780)
