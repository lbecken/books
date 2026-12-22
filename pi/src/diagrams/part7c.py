"""Diagrams for Part 7, spreads 7.9-7.12: Euler's identity, Fourier, whole numbers, continued fractions."""
import cmath
import math

import mpmath

from lib import (ACCENT, ACCENT_DEEP, INK, INK2, INK3, NAVY, PAPER, PART_COLOURS, RULE, TINT, TINT2,
                 SVG, Chart, f)

mpmath.mp.dps = 50


# ------------------------------------------------------------------ 7.9 e^(i theta) on the unit circle
def euler_circle() -> SVG:
    W, H = 86, 76
    s = SVG(W, H)
    cx, cy, r = 43, 38, 27
    s.line(cx - r - 8, cy, cx + r + 8, cy, stroke=INK3, sw=0.35)
    s.line(cx, cy - r - 8, cx, cy + r + 8, stroke=INK3, sw=0.35)
    s.circle(cx, cy, r, fill=TINT, stroke=INK, sw=0.5)
    th = math.radians(40)
    px, py = cx + r * math.cos(th), cy - r * math.sin(th)
    s.line(cx, cy, px, py, stroke=NAVY, sw=0.7)
    s.line(px, py, px, cy, stroke=NAVY, sw=0.35, stroke_dasharray="1 0.6")
    s.dot(px, py, 1.2, fill=NAVY)
    s.text(px + 4.6, py - 4.2, 'e<tspan dy="-1" style="font-size:1.4px">iθ</tspan>', size=5.6, weight=750,
           fill=NAVY, family="serif", raw=True)
    s.path(f"M{f(cx + 7)} {f(cy)} A7 7 0 0 0 {f(cx + 7 * math.cos(th))} {f(cy - 7 * math.sin(th))}", stroke=INK2, sw=0.35)
    s.text(cx + 8.6, cy - 2.2, "θ", size=6.4, italic=True, family="serif", weight=700)
    # half-turn arc to -1
    pts = [(cx + (r + 3.2) * math.cos(t), cy - (r + 3.2) * math.sin(t)) for t in [i * math.pi / 60 for i in range(61)]]
    s.poly(pts, closed=False, stroke=ACCENT, sw=0.7)
    s.arrow(pts[-2][0], pts[-2][1], pts[-1][0], pts[-1][1] + 0.2, stroke=ACCENT, sw=0.7, head=1.8)
    for (x, y, lab, dx, dy, anc) in [(cx + r, cy, "1", 2, 4.4, "start"), (cx - r, cy, "−1", -2, 4.4, "end"), (cx, cy - r, "i", 1.6, -1.6, "start"),
                                     (cx, cy + r, "−i", 1.6, 4.4, "start")]:
        s.dot(x, y, 1.1, fill=ACCENT_DEEP if lab == "−1" else INK)
        s.text(x + dx, y + dy, lab, size=7, anchor=anc, weight=800, family="serif", fill=ACCENT_DEEP if lab == "−1" else INK)
    s.text(cx, cy - r - 6.4, 'half a turn: e<tspan dy="-1" style="font-size:1.5px">iπ</tspan><tspan dy="1"> = −1</tspan>', size=6, anchor="middle",
           weight=800, fill=ACCENT_DEEP, family="serif", raw=True)
    return s


# ------------------------------------------------------------------ 7.9 (1 + i pi/n)^n spiralling to -1
def spiral_minus1() -> SVG:
    W, H = 86, 70
    s = SVG(W, H)
    u = 15
    ox, oy = 52, 54
    X = lambda z: ox + z.real * u
    Y = lambda z: oy - z.imag * u
    s.line(X(complex(-2.6, 0)), Y(0), X(complex(1.6, 0)), Y(0), stroke=INK3, sw=0.35)
    s.line(X(0), Y(complex(0, -0.3)), X(0), Y(complex(0, 3.3)), stroke=INK3, sw=0.35)
    s.circle(X(0), Y(0), u, stroke=INK3, sw=0.3, stroke_dasharray="1 0.8")
    for n, col in ((2, INK3), (4, PART_COLOURS[1]), (10, NAVY), (100, ACCENT)):
        z, pts = complex(1, 0), [complex(1, 0)]
        for _ in range(n):
            z *= complex(1, math.pi / n)
            pts.append(z)
        s.poly([(X(p), Y(p)) for p in pts], closed=False, stroke=col, sw=0.6 if n < 100 else 0.8)
        if n <= 10:
            for p in pts:
                s.dot(X(p), Y(p), 0.55, fill=col)
        end = pts[-1]
        s.text(X(end) - (1.4 if n < 100 else 2), Y(end) - (1.6 if n < 100 else -4.4), f"n = {n}", size=5, anchor="end", weight=750, fill=col, family="tight")
    s.dot(X(complex(-1, 0)), Y(0), 1.3, fill=ACCENT_DEEP)
    s.text(X(complex(-1, 0)), Y(0) + 4.6, "−1", size=6.6, anchor="middle", weight=800, family="serif", fill=ACCENT_DEEP)
    s.text(X(complex(1, 0)) + 1, Y(0) + 4.6, "1", size=6.6, anchor="middle", weight=800, family="serif")
    return s


# ------------------------------------------------------------------ 7.9 roots of unity: chords of a heptagon multiply to 7
def heptagon_chords() -> SVG:
    W, H = 86, 64
    s = SVG(W, H)
    n = 7
    cx, cy, r = 32, 32, 26
    pts = [(cx + r * math.cos(2 * math.pi * k / n), cy - r * math.sin(2 * math.pi * k / n)) for k in range(n)]
    s.circle(cx, cy, r, stroke=INK3, sw=0.35)
    s.poly(pts, fill=TINT, stroke=INK, sw=0.45)
    prod = 1.0
    for k in range(1, n):
        s.line(pts[0][0], pts[0][1], pts[k][0], pts[k][1], stroke=ACCENT, sw=0.6)
        prod *= abs(1 - cmath.exp(2j * math.pi * k / n))
    for k, (x, y) in enumerate(pts):
        s.dot(x, y, 1.0, fill=ACCENT_DEEP if k == 0 else NAVY)
    s.text(pts[0][0] + 2, pts[0][1] + 1.6, "1", size=6.6, weight=800, family="serif")
    s.text(64, 22, "the 6 chords", size=5.6, weight=750, family="tight")
    s.text(64, 27, "from one corner", size=5.6, weight=750, family="tight")
    s.text(64, 33, "multiply to", size=5.6, fill=INK2, family="tight")
    s.text(64, 42, f"{prod:.0f}", size=14, weight=800, fill=ACCENT_DEEP, family="serif")
    print("heptagon chord product", prod)
    return s


# ------------------------------------------------------------------ 7.10 building a square wave out of sine waves
def square_wave() -> SVG:
    W, H = 174, 60
    s = SVG(W, H)
    ch = Chart(s, 8, 4, 162, 46, (-2 * math.pi, 2 * math.pi), (-1.35, 1.35))
    s.line(ch.X(-2 * math.pi), ch.Y(0), ch.X(2 * math.pi), ch.Y(0), stroke=INK3, sw=0.3)
    # the square wave
    sq = []
    for k in range(-2, 2):
        x0 = k * math.pi
        v = 1 if k % 2 == 0 else -1
        sq += [(ch.X(x0), ch.Y(v)), (ch.X(x0 + math.pi), ch.Y(v))]
    s.poly(sq, closed=False, stroke=INK3, sw=1.4, opacity=0.6)
    xs = [-2 * math.pi + i * 4 * math.pi / 1200 for i in range(1201)]
    for N, col, sw in ((1, PART_COLOURS[1], 0.5), (3, NAVY, 0.55), (10, ACCENT, 0.7)):
        ys = [4 / math.pi * sum(math.sin((2 * k + 1) * x) / (2 * k + 1) for k in range(N)) for x in xs]
        ch.line(xs, ys, stroke=col, sw=sw)
    for k, lab in ((-2, "−2π"), (-1, "−π"), (0, "0"), (1, "π"), (2, "2π")):
        s.text(ch.X(k * math.pi), ch.Y(0) + 4.2, lab, size=5.6, anchor="middle", family="serif", weight=700, fill=INK2)
    # legend
    for i, (lab, col) in enumerate((("1 wave", PART_COLOURS[1]), ("3 waves", NAVY), ("10 waves", ACCENT), ("square wave", INK3))):
        x = 10 + i * 30
        s.rect(x, H - 4.4, 5, 1.4, fill=col)
        s.text(x + 6.4, H - 2.9, lab, size=5.2, weight=700, family="tight")
    s.text(ch.X(math.pi / 2), ch.Y(1.18) - 2.8, "overshoot 1.179", size=5, anchor="middle", weight=750, fill=ACCENT_DEEP, family="tight")
    return s


# ------------------------------------------------------------------ 7.10 circles on circles (epicycles) draw a wave
def epicycles() -> SVG:
    W, H = 86, 54
    s = SVG(W, H)
    t = 0.75
    u = 15
    cx, cy = 22, 27
    x, y = cx, cy
    for k in range(4):
        n = 2 * k + 1
        r = 4 / (math.pi * n) * u
        s.circle(x, y, r, stroke=[NAVY, ACCENT, PART_COLOURS[1], INK3][k], sw=0.45)
        nx, ny = x + r * math.cos(n * t), y - r * math.sin(n * t)
        s.line(x, y, nx, ny, stroke=INK, sw=0.45)
        s.dot(x, y, 0.5, fill=INK)
        x, y = nx, ny
    s.dot(x, y, 1.0, fill=ACCENT_DEEP)
    # trace of the height to the right
    gx0 = 48
    s.line(x, y, gx0, y, stroke=ACCENT_DEEP, sw=0.3, stroke_dasharray="1 0.7")
    ts = [i * 2 * math.pi / 300 for i in range(301)]
    pts = []
    for i, tt in enumerate(ts):
        yy = cy - u * 4 / math.pi * sum(math.sin((2 * k + 1) * (t - tt * 0.6)) / (2 * k + 1) for k in range(4))
        pts.append((gx0 + i * 36 / 300, yy))
    s.poly(pts, closed=False, stroke=ACCENT, sw=0.7)
    s.text(gx0 + 18, H - 2, "the tip's height", size=5.2, anchor="middle", fill=INK2, family="tight")
    return s


# ------------------------------------------------------------------ 7.11 the coprime grid
def coprime_grid() -> SVG:
    N = 40
    W, H = 86, 88.6
    s = SVG(W, H)
    c = 2.0
    ox, oy = 4, 4
    cnt = 0
    for a in range(1, N + 1):
        for b in range(1, N + 1):
            g = math.gcd(a, b) == 1
            cnt += g
            s.rect(ox + (a - 1) * c, oy + (N - b) * c, c - 0.25, c - 0.25, fill=NAVY if g else TINT, stroke="none")
    s.text(ox, H - 0.4, f"{cnt} of {N * N} pairs share no factor: {cnt / N / N:.3f}", size=5.2, weight=700, fill=INK2, family="tight")
    print("coprime 40:", cnt, cnt / 1600, math.sqrt(6 / (cnt / 1600)))
    return s


# ------------------------------------------------------------------ 7.11 counting grid points inside a circle (with the sandwich)
def lattice_sandwich() -> SVG:
    W, H = 86, 86
    s = SVG(W, H)
    r = 6
    u = 6.2
    cx, cy = 43, 43
    cnt = 0
    for m in range(-r - 1, r + 2):
        for n in range(-r - 1, r + 2):
            inside = m * m + n * n <= r * r
            x, y = cx + m * u, cy - n * u
            if inside:
                cnt += 1
                s.rect(x - u / 2, y - u / 2, u, u, fill=ACCENT, stroke=PAPER, sw=0.2, opacity=0.25)
            s.circle(x, y, 0.7 if inside else 0.45, fill=ACCENT_DEEP if inside else INK3, stroke="none")
    s.circle(cx, cy, r * u, stroke=NAVY, sw=0.7)
    for rr in (r - math.sqrt(2) / 2, r + math.sqrt(2) / 2):
        s.circle(cx, cy, rr * u, stroke=INK2, sw=0.35, stroke_dasharray="1.2 0.8")
    print("lattice r=6:", cnt, math.pi * 36)
    return s


# ------------------------------------------------------------------ 7.12 zooming in on pi: the convergents
def cf_zooms() -> SVG:
    W, H = 174, 58
    s = SVG(W, H)
    pi = math.pi
    rows = [((3.12, 3.16), [(22 / 7, "22/7"), (333 / 106, "333/106")]),
            ((3.1415, 3.1417), [(333 / 106, "333/106"), (355 / 113, "355/113")]),
            ((3.141592, 3.1415934), [(355 / 113, "355/113"), (103993 / 33102, "103993/33102")])]
    x0, x1 = 20, 170
    for i, ((lo, hi), marks) in enumerate(rows):
        y = 10 + i * 18
        X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
        s.line(x0, y, x1, y, stroke=INK, sw=0.4)
        s.text(x0 - 2, y + 1.4, f"×{[1, 200, 30000][i]:,}" if i else "zoom 1", size=5, anchor="end", fill=INK2, weight=700, family="tight")
        s.text(x0, y + 5.6, f"{lo:.8g}", size=4.6, fill=INK3, family="mono")
        s.text(x1, y + 5.6, f"{hi:.8g}", size=4.6, anchor="end", fill=INK3, family="mono")
        s.line(X(pi), y - 4, X(pi), y + 2, stroke=ACCENT, sw=0.9)
        s.text(X(pi), y - 5, "π", size=7, anchor="middle", weight=800, family="serif", fill=ACCENT_DEEP)
        for v, lab in marks:
            if lo <= v <= hi:
                s.dot(X(v), y, 1.2, fill=NAVY)
                # neighbours on the first line get labels pointing away from each other; near the end of a line, above it
                anchor = {"22/7": "start", "333/106": "end"}[lab] if i == 0 else "middle"
                s.text(X(v) + {"start": -1, "end": 1}.get(anchor, 0), y - 2.8 if X(v) < x0 + 14 else y + 5.4, lab, size=5.6, anchor=anchor, weight=750, family="tight", fill=NAVY)
    return s


# ------------------------------------------------------------------ 7.12 how well do fractions approximate pi? (effective exponents)
def exponent_scatter() -> SVG:
    W, H = 86, 52
    s = SVG(W, H)
    cf = []
    x = mpmath.pi
    for _ in range(26):
        a = int(mpmath.floor(x)); cf.append(a); x = 1 / (x - a)
    h0, h1, k0, k1 = 1, cf[0], 0, 1
    pts = []
    for a in cf[1:]:
        h0, h1 = h1, a * h1 + h0
        k0, k1 = k1, a * k1 + k0
        err = abs(mpmath.pi - mpmath.mpf(h1) / k1)
        pts.append((k1, float(-mpmath.log(err) / mpmath.log(k1))))
    ch = Chart(s, 11, 4, 70, 36, (0, 13), (1.5, 8))
    ch.grid(yticks=[2, 4, 6, 8], xticks=[1, 4, 7, 10, 13], yfmt=str, xfmt=lambda v: f"10{''.join('⁰¹²³⁴⁵⁶⁷⁸⁹'[int(d)] for d in str(int(v)))}", size=5.2)
    ch.hline(2, stroke=NAVY, sw=0.5, dash="1.2 0.8")
    ch.hline(7.103, stroke=ACCENT, sw=0.5, dash="1.2 0.8")
    s.text(ch.X(13), ch.Y(7.103) - 1.2, "proved: at most 7.103 (2020)", size=5, anchor="end", weight=750, fill=ACCENT_DEEP, family="tight")
    s.text(ch.X(13), ch.Y(2) - 2.6, "believed: exactly 2", size=5, anchor="end", weight=750, fill=NAVY, family="tight")
    for q, e in pts:
        if q > 1 and math.log10(q) <= 13:
            s.dot(ch.X(math.log10(q)), ch.Y(e), 0.9, fill=INK)
    s.text(ch.X(math.log10(113)) + 1.4, ch.Y([e for q, e in pts if q == 113][0]) - 1, "355/113", size=4.8, weight=700, family="tight")
    s.text(ch.X(math.log10(7)) + 1.4, ch.Y([e for q, e in pts if q == 7][0]) - 1, "22⁄7", size=4.8, weight=700, family="tight")
    ch.labels("denominator q", "exponent", size=5.2)
    return s


# ------------------------------------------------------------------ 7.10 the square wave's recipe: amounts of each sine wave
def spectrum() -> SVG:
    W, H = 86, 46
    s = SVG(W, H)
    ch = Chart(s, 10, 4, 72, 32, (0, 16), (0, 1.4))
    ch.grid(yticks=[0, 0.5, 1], xticks=[1, 3, 5, 7, 9, 11, 13, 15], yfmt=lambda v: f"{v:g}", xfmt=str, size=5.2)
    for n in range(1, 16, 2):
        b = 4 / (math.pi * n)
        s.rect(ch.X(n) - 1.6, ch.Y(b), 3.2, ch.Y(0) - ch.Y(b), fill=ACCENT if n == 1 else NAVY, opacity=0.9)
        s.text(ch.X(n), ch.Y(b) - 1.2, f"{b:.2f}", size=4.4, anchor="middle", fill=INK2, family="tight", weight=700)
    ch.labels("which sine wave: sin nx", "amount, 4 ⁄ (nπ)", size=5.2)
    return s


if __name__ == "__main__":
    euler_circle().save("p7-euler-circle.svg")
    spiral_minus1().save("p7-spiral.svg")
    heptagon_chords().save("p7-heptagon.svg")
    square_wave().save("p7-square-wave.svg")
    epicycles().save("p7-epicycles.svg")
    coprime_grid().save("p7-coprime.svg")
    lattice_sandwich().save("p7-lattice.svg")
    cf_zooms().save("p7-cf-zooms.svg")
    exponent_scatter().save("p7-exponents.svg")
    spectrum().save("p7-spectrum.svg")
