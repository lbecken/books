"""Diagrams for Part 7, spreads 7.1-7.4: radians, waves, spheres and doughnuts, the ellipse."""
import math

import mpmath

from lib import (ACCENT, ACCENT_DEEP, INK, INK2, INK3, NAVY, PAPER, PART_COLOURS, RULE, TINT, TINT2,
                 SVG, Chart, f)

mpmath.mp.dps = 30


# ------------------------------------------------------------------ 7.1 six radii fit round the rim, with 0.283 to spare
def radian_wrap() -> SVG:
    W, H = 86, 80
    s = SVG(W, H)
    cx, cy, r = 43, 41, 30
    s.circle(cx, cy, r, stroke=INK3, sw=0.4, stroke_dasharray="1 0.8")
    for k in range(6):
        a0, a1 = k * 1.0, (k + 1) * 1.0
        col = ACCENT if k % 2 == 0 else NAVY
        pts = [(cx + r * math.cos(a0 + (a1 - a0) * t / 40), cy - r * math.sin(a0 + (a1 - a0) * t / 40)) for t in range(41)]
        s.poly(pts, closed=False, stroke=col, sw=1.6)
        am = (a0 + a1) / 2
        s.text(cx + (r + 4.6) * math.cos(am), cy - (r + 4.6) * math.sin(am) + 1.6, f"{k + 1}", size=7, anchor="middle",
               weight=800, family="tight", fill=col)
    # the gap
    a0, a1 = 6.0, 2 * math.pi
    pts = [(cx + r * math.cos(a0 + (a1 - a0) * t / 20), cy - r * math.sin(a0 + (a1 - a0) * t / 20)) for t in range(21)]
    s.poly(pts, closed=False, stroke=INK, sw=0.5)
    s.text(cx + r + 2.4, cy + 7.4, "0.283", size=5.6, weight=700, fill=INK2, family="tight")
    s.text(cx + r + 2.4, cy + 10.4, "left over", size=5.6, weight=700, fill=INK2, family="tight")
    # one radius, and the first radian wedge
    s.line(cx, cy, cx + r, cy, stroke=ACCENT_DEEP, sw=0.7)
    s.line(cx, cy, cx + r * math.cos(1), cy - r * math.sin(1), stroke=ACCENT_DEEP, sw=0.5, stroke_dasharray="1.2 0.7")
    s.path(f"M{f(cx + 8)} {f(cy)} A8 8 0 0 0 {f(cx + 8 * math.cos(1))} {f(cy - 8 * math.sin(1))}", stroke=ACCENT_DEEP, sw=0.4)
    s.text(cx + 10.4, cy - 4.2, "1 rad", size=5.8, weight=800, fill=ACCENT_DEEP, family="tight")
    s.text(cx + r / 2, cy + 3.8, "r", size=7, anchor="middle", italic=True, family="serif", weight=700, fill=ACCENT_DEEP)
    s.dot(cx, cy, 0.8, fill=INK)
    return s


# ------------------------------------------------------------------ 7.1 a dial of degrees and radians
def deg_rad_dial() -> SVG:
    W, H = 86, 80
    s = SVG(W, H)
    cx, cy, r = 43, 40, 26
    s.circle(cx, cy, r, fill=TINT, stroke=INK, sw=0.5)
    s.line(cx - r - 4, cy, cx + r + 4, cy, stroke=INK3, sw=0.3)
    s.line(cx, cy - r - 4, cx, cy + r + 4, stroke=INK3, sw=0.3)
    marks = [(0, "0", "0°"), (30, "π/6", "30°"), (45, "π/4", "45°"), (60, "π/3", "60°"), (90, "π/2", "90°"), (120, "2π/3", "120°"),
             (135, "3π/4", "135°"), (150, "5π/6", "150°"), (180, "π", "180°"), (210, "7π/6", "210°"), (225, "5π/4", "225°"),
             (240, "4π/3", "240°"), (270, "3π/2", "270°"), (300, "5π/3", "300°"), (315, "7π/4", "315°"), (330, "11π/6", "330°")]
    for deg, rad, dg in marks:
        a = math.radians(deg)
        x, y = cx + r * math.cos(a), cy - r * math.sin(a)
        s.line(cx + (r - 1.6) * math.cos(a), cy - (r - 1.6) * math.sin(a), x, y, stroke=INK, sw=0.35)
        s.dot(x, y, 0.75, fill=ACCENT if deg % 90 == 0 else NAVY)
        ro = r + 6.6
        s.text(cx + ro * math.cos(a), cy - ro * math.sin(a) + 1.0, rad, size=5.6, anchor="middle", weight=800, family="serif",
               fill=ACCENT_DEEP)
        ri = r - 5.6
        s.text(cx + ri * math.cos(a), cy - ri * math.sin(a) + 1.0, dg, size=4.2, anchor="middle", fill=INK2, family="tight")
    s.text(cx, cy + 1.6, "2π = 360°", size=6.2, anchor="middle", weight=800, family="tight")
    return s


# ------------------------------------------------------------------ 7.1 sin x is close to x for small angles (radians)
def small_angle() -> SVG:
    W, H = 86, 50
    s = SVG(W, H)
    ch = Chart(s, 10, 4, 72, 36, (0, 1.6), (0, 1.6))
    ch.grid(yticks=[0, 0.5, 1, 1.5], xticks=[0, 0.5, 1, 1.5], yfmt=lambda v: f"{v:g}", xfmt=lambda v: f"{v:g}", size=5.4)
    xs = [i / 100 for i in range(0, 161)]
    ch.line(xs, xs, stroke=INK3, sw=0.6)
    ch.line(xs, [math.sin(x) for x in xs], stroke=ACCENT, sw=0.9)
    s.text(ch.X(1.38), ch.Y(1.52), "y = x", size=6, weight=700, family="serif", italic=True, fill=INK2)
    s.text(ch.X(1.2), ch.Y(0.82), "y = sin x", size=6, weight=700, family="serif", italic=True, fill=ACCENT_DEEP)
    s.rect(ch.X(0), ch.Y(0.32), ch.X(0.3) - ch.X(0), ch.Y(0) - ch.Y(0.32), fill=ACCENT, stroke="none", opacity=0.12)
    s.text(ch.X(0.02), ch.Y(0.36), "almost equal", size=4.8, weight=700, fill=ACCENT_DEEP, family="tight")
    ch.labels("x in radians", "", size=5.4)
    return s


# ------------------------------------------------------------------ 7.2 a point going round a circle traces a sine wave
def circle_to_sine() -> SVG:
    W, H = 174, 58
    s = SVG(W, H)
    cx, cy, r = 24, 29, 20
    s.circle(cx, cy, r, fill=TINT, stroke=INK, sw=0.5)
    s.line(cx - r - 2, cy, cx + r + 2, cy, stroke=INK3, sw=0.3)
    th = math.radians(50)
    px, py = cx + r * math.cos(th), cy - r * math.sin(th)
    s.line(cx, cy, px, py, stroke=ACCENT_DEEP, sw=0.6)
    s.line(px, py, px, cy, stroke=ACCENT_DEEP, sw=0.4, stroke_dasharray="1 0.6")
    s.path(f"M{f(cx + 6)} {f(cy)} A6 6 0 0 0 {f(cx + 6 * math.cos(th))} {f(cy - 6 * math.sin(th))}", stroke=INK2, sw=0.35)
    s.text(cx + 7.6, cy - 2, "θ", size=6.4, italic=True, family="serif", weight=700)
    s.dot(px, py, 1.2, fill=ACCENT)
    s.text(px + 1, cy - 2, "sin θ", size=5.4, weight=700, fill=ACCENT_DEEP, family="tight")
    # the graph
    gx0, gx1 = 54, 170
    X = lambda t: gx0 + t / (2 * math.pi) * (gx1 - gx0)
    s.line(gx0, cy, gx1 + 2, cy, stroke=INK3, sw=0.3)
    s.line(gx0, cy - r - 2, gx0, cy + r + 2, stroke=INK3, sw=0.3)
    ts = [i * 2 * math.pi / 300 for i in range(301)]
    s.poly([(X(t), cy - r * math.sin(t)) for t in ts], closed=False, stroke=ACCENT, sw=0.9)
    s.line(px, py, X(th), py, stroke=ACCENT_DEEP, sw=0.3, stroke_dasharray="1 0.8")
    s.dot(X(th), py, 1.2, fill=ACCENT)
    for t, lab in [(math.pi / 2, "π/2"), (math.pi, "π"), (3 * math.pi / 2, "3π/2"), (2 * math.pi, "2π")]:
        s.line(X(t), cy - 1, X(t), cy + 1, stroke=INK, sw=0.35)
        s.text(X(t), cy + 5, lab, size=6, anchor="middle", weight=750, family="serif", fill=INK)
    s.text(gx1, cy - r - 3, "one full turn = 2π", size=5.8, anchor="end", weight=750, fill=INK2, family="tight")
    return s


# ------------------------------------------------------------------ 7.2 height of a seat on a big wheel
def ferris() -> SVG:
    W, H = 86, 50
    s = SVG(W, H)
    ch = Chart(s, 11, 4, 71, 36, (0, 60), (0, 110))
    ch.grid(yticks=[0, 50, 100], xticks=[0, 15, 30, 45, 60], yfmt=str, xfmt=str, size=5.4)
    ts = [i * 0.25 for i in range(241)]
    ch.line(ts, [55 - 50 * math.cos(2 * math.pi * t / 30) for t in ts], stroke=ACCENT, sw=0.9)
    ch.labels("minutes", "height (m)", size=5.4)
    s.text(ch.X(30), ch.Y(104), "one turn: 30 min", size=5.4, anchor="middle", weight=700, fill=ACCENT_DEEP, family="tight")
    return s


# ------------------------------------------------------------------ 7.2 two notes add up to a new wave
def two_waves() -> SVG:
    W, H = 86, 50
    s = SVG(W, H)
    ts = [i / 400 for i in range(401)]
    rows = [(lambda t: math.sin(2 * math.pi * 3 * t), INK3, "a low note"), (lambda t: 0.6 * math.sin(2 * math.pi * 5 * t), NAVY, "a higher note"),
            (lambda t: math.sin(2 * math.pi * 3 * t) + 0.6 * math.sin(2 * math.pi * 5 * t), ACCENT, "together")]
    for i, (fn, col, lab) in enumerate(rows):
        y0 = 8 + i * 15.5
        amp = 4.2 if i < 2 else 3.2
        s.line(20, y0, 84, y0, stroke=RULE, sw=0.25)
        s.poly([(20 + 64 * t, y0 - amp * fn(t)) for t in ts], closed=False, stroke=col, sw=0.7)
        s.text(18, y0 + 1.6, lab, size=5.2, anchor="end", weight=700, fill=col if i == 2 else INK2, family="tight")
    return s


# ------------------------------------------------------------------ 7.3 hat-box: matching bands on sphere and cylinder
def hatbox() -> SVG:
    W, H = 86, 72
    s = SVG(W, H)
    cx, cy, r = 43, 36, 30
    s.rect(cx - r, cy - r, 2 * r, 2 * r, fill=TINT, stroke=NAVY, sw=0.5)
    z1, z2 = 0.25, 0.6
    # cylinder band
    s.rect(cx - r, cy - z2 * r, 2 * r, (z2 - z1) * r, fill=NAVY, stroke="none", opacity=0.22)
    # sphere band
    pts = []
    for k in range(41):
        z = z1 + (z2 - z1) * k / 40
        pts.append((cx + r * math.sqrt(1 - z * z), cy - z * r))
    for k in range(41):
        z = z2 - (z2 - z1) * k / 40
        pts.append((cx - r * math.sqrt(1 - z * z), cy - z * r))
    s.poly(pts, fill=ACCENT, stroke="none", opacity=0.55)
    s.circle(cx, cy, r, stroke=ACCENT_DEEP, sw=0.6)
    for z in (z1, z2):
        s.line(cx - r - 4, cy - z * r, cx + r + 4, cy - z * r, stroke=INK, sw=0.3, stroke_dasharray="1.2 0.8")
    s.text(cx + r + 2, cy - (z1 + z2) / 2 * r + 1.6, "h", size=7, italic=True, family="serif", weight=700)
    s.text(cx, cy - (z1 + z2) / 2 * r + 1.8, "same area: 2πrh", size=5.8, anchor="middle", weight=800, fill="#ffffff", family="tight")
    s.line(cx, cy, cx + r, cy, stroke=INK2, sw=0.35)
    s.text(cx + r / 2, cy + 3.8, "r", size=6.6, anchor="middle", italic=True, family="serif")
    return s


# ------------------------------------------------------------------ 7.3 a doughnut: a circle swept round a circle (Pappus)
def torus_pappus() -> SVG:
    W, H = 86, 65
    s = SVG(W, H)
    cx, cy = 43, 30
    R, r = 20, 8
    # top view: two circles for the torus outline
    s.circle(cx, cy, R + r, fill=ACCENT, stroke="none", opacity=0.18)
    s.circle(cx, cy, R - r, fill=PAPER, stroke="none")
    s.circle(cx, cy, R + r, stroke=ACCENT_DEEP, sw=0.5)
    s.circle(cx, cy, R - r, stroke=ACCENT_DEEP, sw=0.5)
    s.circle(cx, cy, R, stroke=INK2, sw=0.4, stroke_dasharray="1.4 0.9")
    # the generating disc, and its centre
    s.circle(cx + R, cy, r, fill=NAVY, stroke="none", opacity=0.35)
    s.dot(cx + R, cy, 0.8, fill=INK)
    s.line(cx, cy, cx + R, cy, stroke=INK, sw=0.4)
    s.line(cx + R, cy, cx + R, cy - r, stroke=NAVY, sw=0.5)
    s.text(cx + R / 2, cy + 3.8, "R", size=6.6, anchor="middle", italic=True, family="serif", weight=700)
    s.text(cx + R + 1.4, cy - r / 2, "r", size=6.6, italic=True, family="serif", weight=700, fill=NAVY)
    s.dot(cx, cy, 0.8, fill=INK)
    s.text(cx, cy + R + 13, "dashed: the path of the centre, 2πR", size=5, anchor="middle", weight=700, fill=INK2, family="tight")
    return s


# ------------------------------------------------------------------ 7.3 a cone unrolled into a sector
def cone_net() -> SVG:
    W, H = 86, 54
    s = SVG(W, H)
    # cone
    ax, ay, base_y, rr = 18, 6, 38, 12
    s.path(f"M{f(ax - rr)} {f(base_y)} L{f(ax)} {f(ay)} L{f(ax + rr)} {f(base_y)}", fill=TINT, stroke=INK, sw=0.5)
    s.path(f"M{f(ax - rr)} {f(base_y)} A{f(rr)} 3 0 0 0 {f(ax + rr)} {f(base_y)}", fill=TINT, stroke=INK, sw=0.5)
    s.path(f"M{f(ax - rr)} {f(base_y)} A{f(rr)} 3 0 0 1 {f(ax + rr)} {f(base_y)}", stroke=INK, sw=0.35, stroke_dasharray="1 0.7")
    l = math.hypot(rr, base_y - ay)
    s.text(ax + rr / 2 + 2, (ay + base_y) / 2, "l", size=7, italic=True, family="serif", weight=700)
    s.text(ax, base_y + 6, "radius r", size=5.2, anchor="middle", fill=INK2)
    # unrolled sector: radius l, arc 2*pi*rr
    sx, sy = 58, 10
    ang = 2 * math.pi * rr / l
    a0 = math.pi / 2 + ang / 2
    a1 = math.pi / 2 - ang / 2
    p0 = (sx + l * math.cos(a0), sy + l * math.sin(a0))
    p1 = (sx + l * math.cos(a1), sy + l * math.sin(a1))
    s.path(f"M{f(sx)} {f(sy)} L{f(p0[0])} {f(p0[1])} A{f(l)} {f(l)} 0 0 0 {f(p1[0])} {f(p1[1])} Z", fill=ACCENT, stroke=ACCENT_DEEP, sw=0.5, opacity=0.5)
    s.text(sx, sy + l + 4.6, "arc = 2πr", size=5.6, anchor="middle", weight=700, fill=ACCENT_DEEP, family="tight")
    s.text(sx - 4, sy + l / 2, "l", size=7, italic=True, family="serif", weight=700)
    s.arrow(27, 10, 41, 10, stroke=INK2, sw=0.4)
    return s


# ------------------------------------------------------------------ 7.4 the gardener's ellipse: two pins and a loop of string
def gardener() -> SVG:
    W, H = 86, 52
    s = SVG(W, H)
    cx, cy, a, b = 43, 26, 36, 20
    c = math.sqrt(a * a - b * b)
    pts = [(cx + a * math.cos(t), cy - b * math.sin(t)) for t in [i * 2 * math.pi / 200 for i in range(201)]]
    s.poly(pts, fill=TINT, stroke=ACCENT_DEEP, sw=0.7)
    t = 1.0
    P = (cx + a * math.cos(t), cy - b * math.sin(t))
    F1, F2 = (cx - c, cy), (cx + c, cy)
    s.line(F1[0], F1[1], P[0], P[1], stroke=NAVY, sw=0.6)
    s.line(F2[0], F2[1], P[0], P[1], stroke=NAVY, sw=0.6)
    s.line(F1[0], F1[1], F2[0], F2[1], stroke=NAVY, sw=0.6)
    for F in (F1, F2):
        s.circle(F[0], F[1], 1.2, fill=INK, stroke=PAPER, sw=0.3)
    s.circle(P[0], P[1], 1.4, fill=ACCENT, stroke=PAPER, sw=0.3)
    s.text(P[0] + 2, P[1] - 1.6, "pencil", size=5.4, weight=700, fill=ACCENT_DEEP, family="tight")
    s.text(F1[0], F1[1] + 4.6, "pin", size=5.2, anchor="middle", fill=INK2)
    s.text(F2[0], F2[1] + 4.6, "pin", size=5.2, anchor="middle", fill=INK2)
    s.text(cx, cy + b + 4.8, "keep the loop of string tight and go round", size=5, anchor="middle", fill=INK2)
    return s


# ------------------------------------------------------------------ 7.4 how wrong are the perimeter formulas? (log scale)
def ellipse_errors() -> SVG:
    W, H = 86, 58
    s = SVG(W, H)
    ch = Chart(s, 13, 8, 68, 38, (0.05, 1.0), (-12, 0))
    ch.grid(yticks=[-12, -9, -6, -3, 0], xticks=[0.1, 0.25, 0.5, 0.75, 1.0],
            yfmt=lambda v: {0: "100%", -3: "0.1%", -6: "1 in 10⁶", -9: "1 in 10⁹", -12: "1 in 10¹²"}[int(v)], xfmt=lambda v: f"{v:g}", size=5)
    bs = [0.05 + i * 0.0125 for i in range(73)]

    def exact(b):
        return 4 * mpmath.ellipe(1 - b * b)
    forms = [("π(a + b)", lambda a, b, h: mpmath.pi * (a + b), INK3),
             ("Ramanujan I", lambda a, b, h: mpmath.pi * (3 * (a + b) - mpmath.sqrt((3 * a + b) * (a + 3 * b))), NAVY),
             ("Ramanujan II", lambda a, b, h: mpmath.pi * (a + b) * (1 + 3 * h / (10 + mpmath.sqrt(4 - 3 * h))), ACCENT)]
    for name, fn, col in forms:
        xs, ys = [], []
        for b in bs:
            if b >= 0.999:
                continue
            b = mpmath.mpf(b)
            h = ((1 - b) / (1 + b)) ** 2
            e = abs(fn(1, b, h) - exact(b)) / exact(b)
            if e > 0:
                xs.append(float(b)); ys.append(max(float(mpmath.log10(e)), -12))
        ch.line(xs, ys, stroke=col, sw=0.8)
    s.text(ch.X(0.55), ch.Y(-1.2), "π(a + b)", size=5.4, weight=750, fill=INK2, family="tight")
    s.text(ch.X(0.62), ch.Y(-4.9), "Ramanujan I", size=5.4, weight=750, fill=NAVY, family="tight")
    s.text(ch.X(0.12), ch.Y(-9.4), "Ramanujan II", size=5.4, weight=750, fill=ACCENT_DEEP, family="tight")
    ch.labels("b ÷ a (1 = a circle)", "relative error", size=5.2)
    return s


# ------------------------------------------------------------------ 7.4 the orbits of the Earth and Halley's comet, to scale
def orbits() -> SVG:
    W, H = 174, 50
    s = SVG(W, H)
    scale = 4.45                      # mm per au
    a, e = 17.8, 0.967
    b = a * math.sqrt(1 - e * e)
    c = a * e
    sunx, suny = 12, 22.5
    cx = sunx + c * scale
    pts = [(cx + a * scale * math.cos(t), suny - b * scale * math.sin(t)) for t in [i * 2 * math.pi / 400 for i in range(401)]]
    s.poly(pts, stroke=ACCENT, sw=0.6)
    s.circle(sunx, suny, 1.0 * scale, stroke=NAVY, sw=0.6)
    s.circle(sunx, suny, 1.2, fill="#F2B705", stroke="none")
    s.text(sunx, suny + 1.0 * scale + 4, "Sun", size=5, anchor="middle", weight=700, fill=INK2)
    s.text(sunx + 1.0 * scale + 1.2, suny - 3, "Earth's orbit", size=5.2, weight=700, fill=NAVY, family="tight")
    s.text(cx + a * scale - 2, suny - b * scale - 1.4, "Halley's comet: 0.59 to 35 au from the Sun", size=5.4, anchor="end",
           weight=750, fill=ACCENT_DEEP, family="tight")
    s.line(W - 2 - 10 * scale, H - 2, W - 2, H - 2, stroke=INK, sw=0.4)
    s.text(W - 2 - 5 * scale, H - 3.2, "10 au", size=4.8, anchor="middle", fill=INK2)
    return s


# ------------------------------------------------------------------ 7.2 exact values on the unit circle
def unit_exact() -> SVG:
    W, H = 86, 70
    s = SVG(W, H)
    ox, oy, r = 10, 62, 56
    s.path(f"M{ox + r} {oy} A{r} {r} 0 0 0 {ox} {oy - r}", stroke=INK, sw=0.5)
    s.line(ox - 2, oy, ox + r + 4, oy, stroke=INK3, sw=0.35)
    s.line(ox, oy + 2, ox, oy - r - 4, stroke=INK3, sw=0.35)
    pts = [(30, "(√3⁄2, ½)", "π/6"), (45, "(√2⁄2, √2⁄2)", "π/4"), (60, "(½, √3⁄2)", "π/3")]
    for deg, lab, rad in pts:
        a = math.radians(deg)
        x, y = ox + r * math.cos(a), oy - r * math.sin(a)
        s.line(ox, oy, x, y, stroke=ACCENT, sw=0.45)
        s.line(x, y, x, oy, stroke=ACCENT, sw=0.3, stroke_dasharray="1 0.7")
        s.dot(x, y, 1.1, fill=ACCENT_DEEP)
        s.text(x + 1.8, y - 1.2, lab, size=6, weight=750, family="serif", fill=INK)
        b = math.radians(deg - 7.5)                                # just below its line
        s.text(ox + 26 * math.cos(b), oy - 26 * math.sin(b) + 0.8, rad, size=5.6, anchor="middle", weight=750, fill=ACCENT_DEEP, family="serif")
    s.dot(ox + r, oy, 1.1, fill=NAVY); s.text(ox + r - 1, oy + 4.6, "(1, 0)", size=5.6, anchor="middle", family="serif")
    s.dot(ox, oy - r, 1.1, fill=NAVY); s.text(ox + 2, oy - r + 1.6, "(0, 1)", size=5.6, family="serif")
    return s


if __name__ == "__main__":
    radian_wrap().save("p7-radian-wrap.svg")
    deg_rad_dial().save("p7-dial.svg")
    small_angle().save("p7-small-angle.svg")
    circle_to_sine().save("p7-circle-sine.svg")
    ferris().save("p7-ferris.svg")
    two_waves().save("p7-two-waves.svg")
    hatbox().save("p7-hatbox.svg")
    torus_pappus().save("p7-torus.svg")
    cone_net().save("p7-cone-net.svg")
    gardener().save("p7-gardener.svg")
    ellipse_errors().save("p7-ellipse-errors.svg")
    orbits().save("p7-orbits.svg")
    unit_exact().save("p7-unit-exact.svg")
