"""Diagrams for Part 2 (The Ancient Hunt)."""
import math

import numpy as np

from lib import (ACCENT, ACCENT_DEEP, INK, INK2, INK3, NAVY, PAPER, PART_COLOURS, RULE, TINT, TINT2,
                 SVG, Chart, f)

WATER = "#5B8DB8"


# ------------------------------------------------------------------ Rhind Problem 48: the octagon reading
def rhind_octagon() -> SVG:
    u = 4.6
    W, H = 2 * 9 * u + 22, 9 * u + 14
    s = SVG(W, H)
    x0, y0 = 2, 2
    # 9 x 9 square with the octagon and the circle
    for i in range(10):
        s.line(x0 + i * u, y0, x0 + i * u, y0 + 9 * u, stroke=RULE, sw=0.2)
        s.line(x0, y0 + i * u, x0 + 9 * u, y0 + i * u, stroke=RULE, sw=0.2)
    oct_pts = [(3, 0), (6, 0), (9, 3), (9, 6), (6, 9), (3, 9), (0, 6), (0, 3)]
    s.poly([(x0 + a * u, y0 + b * u) for a, b in oct_pts], fill=TINT2, stroke=ACCENT, sw=0.6)
    for tri in [[(0, 0), (3, 0), (0, 3)], [(9, 0), (6, 0), (9, 3)], [(9, 9), (6, 9), (9, 6)], [(0, 9), (3, 9), (0, 6)]]:
        s.poly([(x0 + a * u, y0 + b * u) for a, b in tri], fill=INK3, stroke="none", opacity=0.18)
    s.circle(x0 + 4.5 * u, y0 + 4.5 * u, 4.5 * u, stroke=INK, sw=0.5, stroke_dasharray="1 0.8")
    s.rect(x0, y0, 9 * u, 9 * u, stroke=INK, sw=0.5)
    s.text(x0 + 4.5 * u, y0 + 9 * u + 5, "octagon: 81 − 4 × 4½ = 63", size=6.4, anchor="middle", weight=650, fill=ACCENT_DEEP)
    s.text(x0 + 4.5 * u, y0 + 9 * u + 9.4, "circle of diameter 9: 63.6", size=6.4, anchor="middle", fill=INK2)
    # the 8 x 8 square
    x1 = x0 + 9 * u + 18
    yo = y0 + 0.5 * u
    for i in range(9):
        s.line(x1 + i * u, yo, x1 + i * u, yo + 8 * u, stroke=RULE, sw=0.2)
        s.line(x1, yo + i * u, x1 + 8 * u, yo + i * u, stroke=RULE, sw=0.2)
    s.rect(x1, yo, 8 * u, 8 * u, fill=TINT, stroke=NAVY, sw=0.6)
    s.text(x1 + 4 * u, y0 + 9 * u + 5, "Ahmes' square: 8 × 8 = 64", size=6.4, anchor="middle", weight=650, fill=NAVY)
    s.text(x0 + 9 * u + 9, y0 + 4.5 * u + 1.5, "≈", size=14, anchor="middle", weight=700, family="serif", fill=INK2)
    return s


# ------------------------------------------------------------------ Susa: hexagon perimeter against the circle
def susa_hexagon() -> SVG:
    W, H = 84, 46
    s = SVG(W, H)
    cx, cy, R = 20, 22, 17
    s.circle(cx, cy, R, fill=TINT, stroke=INK, sw=0.5)
    s.regular_polygon(cx, cy, R, 6, rot=0, fill="none", stroke=ACCENT, sw=0.6)
    for k in range(6):
        a = k * math.pi / 3
        s.line(cx, cy, cx + R * math.cos(a), cy + R * math.sin(a), stroke=ACCENT, sw=0.2, stroke_dasharray="0.7 0.6")
    s.text(cx, cy + R + 5.2, "hexagon inside a circle", size=6, anchor="middle", fill=INK2)
    # unrolled lengths, in diameters
    x0, scale = 43, 9.6
    rows = [("hexagon", 3.0, ACCENT, "3 d"), ("circle (Susa)", 3.125, NAVY, "3⅛ d"), ("circle (true)", math.pi, INK3, "3.1416 d")]
    for i, (lab, v, col, txt) in enumerate(rows):
        y = 9 + i * 11
        s.rect(x0, y, v * scale, 3.2, fill=col)
        s.text(x0, y - 1.4, lab, size=6, weight=650, fill=INK)
        s.text(x0 + v * scale + 1.2, y + 2.6, txt, size=6, fill=INK2, family="mono")
    s.text(x0, 42, "ratio 0;57,36 = 24⁄25", size=6.4, weight=700, fill=ACCENT_DEEP)
    return s


# ------------------------------------------------------------------ Solomon's molten sea: a reconstruction
def molten_sea() -> SVG:
    W, H = 100, 52
    s = SVG(W, H)
    # side section of a flared basin on oxen (simplified: a bowl)
    cx, top, depth = 30, 12, 24
    outer = 25        # outer brim radius (10 cubits across -> 5 cubits; drawn scale 5 mm per cubit)
    inner = 23.9      # inner radius at the rim (30/pi/2 = 4.77 cubits)
    lip = 1.2
    bowl_o = f"M{cx - outer} {top} C{cx - outer + 2} {top + depth * 0.9} {cx + outer - 2} {top + depth * 0.9} {cx + outer} {top}"
    s.path(bowl_o + f" L{cx + outer + lip} {top - 0.8} L{cx - outer - lip} {top - 0.8} Z", fill="#B98545", stroke=INK, sw=0.4)
    bowl_i = f"M{cx - inner} {top + 0.2} C{cx - inner + 2} {top + depth * 0.82} {cx + inner - 2} {top + depth * 0.82} {cx + inner} {top + 0.2} Z"
    s.path(bowl_i, fill=WATER, stroke="none", opacity=0.75)
    s.line(cx - outer - lip, top - 4, cx + outer + lip, top - 4, stroke=INK, sw=0.3)
    s.line(cx - outer - lip, top - 5.4, cx - outer - lip, top - 2.6, stroke=INK, sw=0.3)
    s.line(cx + outer + lip, top - 5.4, cx + outer + lip, top - 2.6, stroke=INK, sw=0.3)
    s.text(cx, top - 6, "10 cubits from brim to brim", size=6.2, anchor="middle", weight=650)
    s.text(cx, top + 7, "a line of 30 cubits", size=6, anchor="middle", fill="#ffffff", weight=700)
    s.text(cx, top + 10.6, "round the inside?", size=6, anchor="middle", fill="#ffffff", weight=600)
    # top view
    tx, ty = 80, 25
    s.circle(tx, ty, 16, fill="#B98545", stroke=INK, sw=0.4)
    s.circle(tx, ty, 16 * 9.549 / 9.883, fill=WATER, stroke=PAPER, sw=0.3, opacity=0.9)
    s.text(tx, ty + 1.2, "seen from above", size=5.6, anchor="middle", fill="#ffffff", weight=650)
    s.text(tx, ty + 22, "a hand's breadth thick", size=5.8, anchor="middle", fill=INK2)
    return s


# ------------------------------------------------------------------ Antiphon and Bryson
def antiphon_bryson() -> SVG:
    W, H = 178, 46
    s = SVG(W, H)
    R = 16
    for i, n in enumerate([4, 8, 16, 32]):
        cx, cy = 22 + i * 44.5, 20
        s.regular_polygon(cx, cy, R / math.cos(math.pi / n), n, rot=-math.pi / 2 + math.pi / n, fill=TINT2, stroke=ACCENT, sw=0.35)
        s.circle(cx, cy, R, fill=PAPER, stroke=INK, sw=0.5)
        s.regular_polygon(cx, cy, R, n, rot=-math.pi / 2 + math.pi / n, fill=TINT, stroke=NAVY, sw=0.35)
        lo = n / 2 * math.sin(2 * math.pi / n)
        hi = n * math.tan(math.pi / n)
        s.text(cx, 42, f"{n} sides", size=7.5, anchor="middle", weight=750, family="tight")
        s.text(cx, 46, f"area {lo:.3f} to {hi:.3f}", size=6, anchor="middle", fill=INK2, family="mono")
    return s


# ------------------------------------------------------------------ Hippocrates' lunes
def lunes() -> SVG:
    W, H = 84, 50
    s = SVG(W, H)
    cx, cy, R = 42, 40, 30          # big semicircle on the hypotenuse
    A, B, C = (cx - R, cy), (cx + R, cy), (cx, cy - R)
    r = R / math.sqrt(2)            # semicircles on the legs
    # the two lunes: small semicircle outside the big arc
    for P, Q in [(A, C), (C, B)]:
        mx, my = (P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2
        d_small = f"M{f(P[0])} {f(P[1])} A{f(r)} {f(r)} 0 0 1 {f(Q[0])} {f(Q[1])}"
        d_big_back = f"A{f(R)} {f(R)} 0 0 0 {f(P[0])} {f(P[1])} Z"
        s.path(d_small + " " + d_big_back, fill=ACCENT, stroke="none", opacity=0.85)
    s.poly([A, B, C], fill=NAVY, stroke="none", opacity=0.85)
    s.path(f"M{f(A[0])} {f(A[1])} A{R} {R} 0 0 1 {f(B[0])} {f(B[1])}", stroke=INK, sw=0.4)
    for P, Q in [(A, C), (C, B)]:
        s.path(f"M{f(P[0])} {f(P[1])} A{f(r)} {f(r)} 0 0 1 {f(Q[0])} {f(Q[1])}", stroke=INK, sw=0.4)
    s.line(A[0], A[1], B[0], B[1], stroke=INK, sw=0.4)
    s.text(cx, cy - R / 3 + 2, "triangle", size=6.5, anchor="middle", fill="#ffffff", weight=700)
    s.text(cx - R * 0.86, cy - R * 0.8, "lune", size=6.5, anchor="middle", fill="#ffffff", weight=700)
    s.text(cx + R * 0.86, cy - R * 0.8, "lune", size=6.5, anchor="middle", fill="#ffffff", weight=700)
    s.text(cx, cy + 6, "the two crescents together have exactly the area of the triangle", size=5.8, anchor="middle", fill=INK2)
    return s


# ------------------------------------------------------------------ Archimedes' screw (cut-away)
def archimedes_screw() -> SVG:
    W, H = 84, 48
    s = SVG(W, H)
    ang = math.radians(-28)
    L, r = 66, 6.5
    ox, oy = 8, 42
    ux, uy = math.cos(ang), math.sin(ang)
    nx, ny = -uy, ux
    P = lambda t, v: (ox + ux * t + nx * v, oy + uy * t + ny * v)
    # water in the lower tank and at the top
    s.rect(0, 40, 26, 8, fill=WATER, opacity=0.55)
    s.rect(60, 6, 24, 6, fill=WATER, opacity=0.55)
    # tube
    s.poly([P(0, -r), P(L, -r), P(L, r), P(0, r)], fill=TINT, stroke=INK, sw=0.4)
    # helix: front strands solid, back dashed
    turns = 5.5
    pts_f, pts_b = [], []
    for i in range(400):
        t = L * i / 399
        th = 2 * math.pi * turns * i / 399
        pt = P(t, r * math.cos(th))
        (pts_f if math.sin(th) > 0 else pts_b).append((pt, i))
    def runs(pts):
        out, cur, last = [], [], None
        for p, i in pts:
            if last is not None and i != last + 1:
                out.append(cur); cur = []
            cur.append(p); last = i
        if cur:
            out.append(cur)
        return out
    for run in runs(pts_b):
        if len(run) > 1:
            s.poly(run, closed=False, stroke=INK3, sw=0.3, stroke_dasharray="0.7 0.6")
    # water pockets
    for k in range(5):
        t0 = L * (k + 0.55) / turns
        a, b = P(t0 - 2.5, r * 0.9), P(t0 + 2.5, r * 0.9)
        s.poly([a, b, P(t0 + 3, r * 0.2), P(t0 - 3, r * 0.2)], fill=WATER, stroke="none", opacity=0.8)
    for run in runs(pts_f):
        if len(run) > 1:
            s.poly(run, closed=False, stroke=ACCENT_DEEP, sw=0.55)
    # handle
    hx, hy = P(L, 0)
    s.line(hx, hy, hx + 5, hy - 2, stroke=INK, sw=0.8)
    s.circle(hx + 5, hy - 2, 1.2, fill=INK, stroke="none")
    s.text(hx + 7.5, hy - 3.6, "turn", size=6, weight=650, fill=INK)
    s.text(1, 47, "water in", size=6, weight=650, fill=INK)
    s.text(82, 16, "water out", size=6, weight=650, fill=INK2, anchor="end")
    return s


# ------------------------------------------------------------------ sphere in a cylinder (hat-box)
def sphere_cylinder() -> SVG:
    W, H = 74, 74
    s = SVG(W, H)
    cx, cy, R = 37, 37, 24
    e = 0.28            # ellipse squash for the 3-D look
    # cylinder body
    s.rect(cx - R, cy - R, 2 * R, 2 * R, fill=TINT, stroke="none")
    # hat-box band between heights z1 and z2 (in units of R, measured from the centre, upwards)
    z1, z2 = 0.25, 0.55
    y1, y2 = cy - z1 * R, cy - z2 * R
    s.rect(cx - R, y2, 2 * R, y1 - y2, fill=ACCENT, opacity=0.35)
    # sphere
    s.circle(cx, cy, R, fill=PAPER, stroke=INK, sw=0.5)
    # band on the sphere: between the two circles of latitude
    r1, r2 = R * math.sqrt(1 - z1 ** 2), R * math.sqrt(1 - z2 ** 2)
    band = (f"M{f(cx - r1)} {f(y1)} A{f(r1)} {f(r1 * e)} 0 0 0 {f(cx + r1)} {f(y1)} "
            f"A{R} {R} 0 0 0 {f(cx + r2)} {f(y2)} A{f(r2)} {f(r2 * e)} 0 0 1 {f(cx - r2)} {f(y2)} "
            f"A{R} {R} 0 0 0 {f(cx - r1)} {f(y1)} Z")
    s.path(band, fill=ACCENT, stroke="none", opacity=0.85)
    for rr, yy in [(r1, y1), (r2, y2)]:
        s.path(f"M{f(cx - rr)} {f(yy)} A{f(rr)} {f(rr * e)} 0 0 0 {f(cx + rr)} {f(yy)}", stroke=ACCENT_DEEP, sw=0.35)
        s.line(cx - R, yy, cx - rr - 0.6, yy, stroke=ACCENT_DEEP, sw=0.25, stroke_dasharray="0.8 0.6")
        s.line(cx + rr + 0.6, yy, cx + R, yy, stroke=ACCENT_DEEP, sw=0.25, stroke_dasharray="0.8 0.6")
    # equator
    s.path(f"M{cx - R} {cy} A{R} {R * e} 0 0 0 {cx + R} {cy}", stroke=INK3, sw=0.3)
    s.path(f"M{cx - R} {cy} A{R} {R * e} 0 0 1 {cx + R} {cy}", stroke=INK3, sw=0.25, stroke_dasharray="0.8 0.7")
    # cylinder outline: top and bottom ellipses
    s.ellipse = None
    s.path(f"M{cx - R} {cy - R} A{R} {R * e} 0 0 0 {cx + R} {cy - R} A{R} {R * e} 0 0 0 {cx - R} {cy - R} Z", fill=TINT2, stroke=INK, sw=0.45, opacity=0.9)
    s.path(f"M{cx - R} {cy + R} A{R} {R * e} 0 0 0 {cx + R} {cy + R}", stroke=INK, sw=0.45)
    s.line(cx - R, cy - R, cx - R, cy + R, stroke=INK, sw=0.45)
    s.line(cx + R, cy - R, cx + R, cy + R, stroke=INK, sw=0.45)
    s.text(cx + R + 1.5, (y1 + y2) / 2 + 1, "equal", size=6, weight=700, fill=ACCENT_DEEP)
    s.text(cx + R + 1.5, (y1 + y2) / 2 + 4.2, "areas", size=6, weight=700, fill=ACCENT_DEEP)
    return s


def ratio_bars() -> SVG:
    W, H = 84, 30
    s = SVG(W, H)
    rows = [("volume", "⁴⁄₃πr³", "2πr³"), ("surface", "4πr²", "6πr²")]
    for i, (lab, a, b) in enumerate(rows):
        y = 4 + i * 13
        s.text(0, y + 3.4, lab, size=6.6, weight=700, family="tight")
        x0, full = 18, 60
        s.rect(x0, y, full, 4.6, fill=TINT2)
        s.rect(x0, y, full * 2 / 3, 4.6, fill=ACCENT)
        s.text(x0 + 1.4, y + 3.4, f"sphere {a}", size=5.8, fill="#ffffff", weight=650)
        s.text(x0 + full - 1.2, y + 3.4, f"cylinder {b}", size=5.8, anchor="end", fill=INK, weight=650)
        s.text(x0 + full * 2 / 3, y + 8.4, "⅔", size=7, anchor="middle", weight=800, family="serif", fill=ACCENT_DEEP)
    return s


# ------------------------------------------------------------------ Cavalieri slices for the maths box
def cavalieri() -> SVG:
    W, H = 84, 34
    s = SVG(W, H)
    r = 13
    y0 = 30
    z = 6.5
    # hemisphere
    cx = 17
    s.path(f"M{cx - r} {y0} A{r} {r} 0 0 1 {cx + r} {y0} Z", fill=TINT, stroke=INK, sw=0.4)
    rr = math.sqrt(r * r - z * z)
    s.line(cx - rr, y0 - z, cx + rr, y0 - z, stroke=ACCENT, sw=1.2)
    # cylinder minus inverted cone (apex at bottom centre)
    cx2 = 60
    s.rect(cx2 - r, y0 - r, 2 * r, r, fill=TINT, stroke=INK, sw=0.4)
    s.poly([(cx2, y0), (cx2 - r, y0 - r), (cx2 + r, y0 - r)], fill=PAPER, stroke=INK, sw=0.4)
    s.line(cx2 - r, y0 - z, cx2 - z, y0 - z, stroke=ACCENT, sw=1.2)
    s.line(cx2 + z, y0 - z, cx2 + r, y0 - z, stroke=ACCENT, sw=1.2)
    s.line(2, y0 - z, 82, y0 - z, stroke=ACCENT, sw=0.2, stroke_dasharray="0.8 0.8")
    s.text(cx, y0 + 3.6, "hemisphere", size=6, anchor="middle", fill=INK2)
    s.text(cx2, y0 + 3.6, "cylinder minus cone", size=6, anchor="middle", fill=INK2)
    s.text(38.5, y0 - z - 1.4, "height z", size=5.6, anchor="middle", fill=ACCENT_DEEP, weight=650)
    return s


# ------------------------------------------------------------------ ancient values at a glance
ANCIENT = [
    ("Babylon, Bible, China", 3.0, None),
    ("Susa tablet", 3.125, None),
    ("Rhind Papyrus", 256 / 81, None),
    ("Archimedes", 223 / 71, 22 / 7),
    ("Ptolemy", 377 / 120, None),
]


def ancient_values() -> SVG:
    W, H = 178, 40
    s = SVG(W, H)
    v0, v1 = 2.99, 3.17
    X = lambda v: 4 + (v - v0) / (v1 - v0) * 148
    y = 24
    s.line(X(v0), y, X(v1), y, stroke=INK, sw=0.35)
    for k in range(0, 18):
        v = 3.0 + k * 0.01
        big = k % 5 == 0
        s.line(X(v), y - (1.4 if big else 0.7), X(v), y + (1.4 if big else 0.7), stroke=INK, sw=0.25)
        if big:
            s.text(X(v), y + 5, f"{v:.2f}", size=6, anchor="middle", fill=INK2, family="mono")
    col = PART_COLOURS[1]
    # pi itself: a line below the axis
    s.line(X(math.pi), y, X(math.pi), y + 10, stroke=INK, sw=0.5)
    s.text(X(math.pi), y + 14, "π", size=9, anchor="middle", weight=800, family="serif")
    # values
    s.dot(X(3.0), y, 1.3, fill=col)
    s.text(X(3.0), y - 4, "3: Babylon, the Bible, early China", size=6.2, anchor="start", weight=650)
    s.dot(X(3.125), y, 1.3, fill=col)
    s.text(X(3.125) - 1.5, y - 4, "3⅛: Susa tablet", size=6.2, anchor="end", weight=650)
    s.dot(X(256 / 81), y, 1.3, fill=col)
    s.text(X(256 / 81) + 1.5, y - 4, "3.1605: Rhind Papyrus", size=6.2, anchor="start", weight=650)
    a, b = 223 / 71, 22 / 7
    s.rect(X(a), y - 1.8, X(b) - X(a), 3.6, fill=col, opacity=0.6)
    s.line((X(a) + X(b)) / 2, y - 2, (X(a) + X(b)) / 2, y - 11, stroke=INK3, sw=0.2)
    s.text((X(a) + X(b)) / 2, y - 12.5, "Archimedes: between 3.1408 and 3.1429", size=6.2, anchor="middle", weight=650)
    s.dot(X(377 / 120), y, 0.9, fill=NAVY)
    s.line(X(377 / 120) + 0.8, y + 1, X(377 / 120) + 6, y + 9, stroke=INK3, sw=0.2)
    s.text(X(377 / 120) + 6.8, y + 11, "3.14167: Ptolemy", size=6.2, anchor="start", weight=650)
    return s


if __name__ == "__main__":
    rhind_octagon().save("p2-rhind-octagon.svg")
    susa_hexagon().save("p2-susa.svg")
    molten_sea().save("p2-molten-sea.svg")
    antiphon_bryson().save("p2-antiphon.svg")
    lunes().save("p2-lunes.svg")
    archimedes_screw().save("p2-screw.svg")
    sphere_cylinder().save("p2-sphere-cylinder.svg")
    ratio_bars().save("p2-ratios.svg")
    cavalieri().save("p2-cavalieri.svg")
    ancient_values().save("p2-ancient-values.svg")
    for name, a, b in ANCIENT:
        print(f"{name:<22} {a:.6f}" + (f" – {b:.6f}" if b else ""))


def fence_gap() -> SVG:
    """A round field 100 m across fenced with pi = 3: the fence falls 14 m short."""
    W, H = 70, 64
    s = SVG(W, H)
    cx, cy, R = 35, 30, 24
    s.circle(cx, cy, R, fill="#DDE8C8", stroke="none")
    frac = 300 / (100 * math.pi)
    a0 = -math.pi / 2 + (1 - frac) * math.pi        # gap centred at the top
    a1 = a0 + frac * 2 * math.pi
    P = lambda a: (cx + R * math.cos(a), cy + R * math.sin(a))
    large = 1 if frac > 0.5 else 0
    s.path(f"M{f(P(a0)[0])} {f(P(a0)[1])} A{R} {R} 0 {large} 1 {f(P(a1)[0])} {f(P(a1)[1])}", stroke="#6B4A2A", sw=1.4)
    s.path(f"M{f(P(a1)[0])} {f(P(a1)[1])} A{R} {R} 0 0 1 {f(P(a0)[0])} {f(P(a0)[1])}", stroke="#B0304A", sw=0.5,
           stroke_dasharray="0.8 0.7")
    for a in (a0, a1):
        px, py = P(a)
        s.line(cx + (R - 2.4) * math.cos(a), cy + (R - 2.4) * math.sin(a), cx + (R + 2.4) * math.cos(a),
               cy + (R + 2.4) * math.sin(a), stroke="#B0304A", sw=0.8)
    gx, gy = P(-math.pi / 2)
    s.text(gx, gy - 3.4, "14 m short!", size=7.4, anchor="middle", weight=800, fill="#B0304A", family="tight")
    s.line(cx - R, cy, cx + R, cy, stroke=INK, sw=0.3)
    s.text(cx, cy - 1.6, "100 m", size=6.6, anchor="middle", weight=650)
    s.text(cx, cy + R + 6, "300 m of fence (π = 3) round a field", size=6, anchor="middle", fill=INK2)
    s.text(cx, cy + R + 9.6, "that needs 314 m", size=6, anchor="middle", fill=INK2)
    return s


def three_problems() -> SVG:
    """The three classical construction problems."""
    W, H = 178, 36
    s = SVG(W, H)
    # 1. squaring the circle
    s.circle(14, 15, 10, fill=TINT2, stroke=INK, sw=0.4)
    side = 10 * math.sqrt(math.pi)
    s.text(30.5, 17, "→", size=11, anchor="middle", fill=INK2)
    s.rect(37, 15 - side / 2, side, side, fill="none", stroke=ACCENT, sw=0.5, stroke_dasharray="1 0.8")
    s.text(42 + side / 2 - 5, 17.4, "?", size=10, anchor="middle", weight=800, fill=ACCENT_DEEP, family="serif")
    # 2. doubling the cube
    def cube(x, y, a, col, dash=None):
        d = a * 0.45
        s.poly([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], fill=col, stroke=INK if not dash else ACCENT, sw=0.4,
               stroke_dasharray=dash)
        s.poly([(x, y), (x + d, y - d), (x + a + d, y - d), (x + a, y)], fill=col, stroke=INK if not dash else ACCENT, sw=0.4,
               stroke_dasharray=dash)
        s.poly([(x + a, y), (x + a + d, y - d), (x + a + d, y + a - d), (x + a, y + a)], fill=col,
               stroke=INK if not dash else ACCENT, sw=0.4, stroke_dasharray=dash)
    cube(70, 12, 11, TINT2)
    s.text(91, 19, "→", size=11, anchor="middle", fill=INK2)
    cube(97, 9, 11 * 2 ** (1 / 3), "none", "1 0.8")
    # 3. trisecting an angle
    ox, oy = 136, 27
    ang = math.radians(66)
    L = 30
    s.line(ox, oy, ox + L, oy, stroke=INK, sw=0.5)
    s.line(ox, oy, ox + L * math.cos(ang), oy - L * math.sin(ang), stroke=INK, sw=0.5)
    for k in (1, 2):
        a = ang * k / 3
        s.line(ox, oy, ox + L * 0.95 * math.cos(a), oy - L * 0.95 * math.sin(a), stroke=ACCENT, sw=0.45, stroke_dasharray="1 0.8")
    s.path(f"M{f(ox + 8)} {f(oy)} A8 8 0 0 0 {f(ox + 8 * math.cos(ang))} {f(oy - 8 * math.sin(ang))}", stroke=INK2, sw=0.3)
    for x, lab in [(30, "Squaring the circle"), (92, "Doubling the cube"), (150, "Trisecting an angle")]:
        s.text(x, 33.6, lab, size=6.8, anchor="middle", weight=750, family="tight")
    return s


if __name__ == "__main__":
    fence_gap().save("p2-fence-gap.svg")
    three_problems().save("p2-three-problems.svg")
