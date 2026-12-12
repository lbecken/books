"""Diagrams for Part 5 (Circle-Squarers and Human Computers, 1800 - 1920)."""
import math
from collections import Counter
from pathlib import Path

import mpmath

from lib import (ACCENT, ACCENT_DEEP, INK, INK2, INK3, NAVY, PAPER, PART_COLOURS, RULE, TINT, TINT2,
                 SVG, Chart, f)

mpmath.mp.dps = 80
DIGITS = (Path(__file__).resolve().parents[1] / "data" / "pi-digits.txt").read_text().strip()   # decimals only


def correct_decimals(v) -> int:
    """How many decimals of v agree with pi (digit by digit, no rounding)."""
    a = mpmath.nstr(v, 75, strip_zeros=False)[2:]
    n = 0
    for x, y in zip(a, DIGITS):
        if x != y:
            break
        n += 1
    return n


# ------------------------------------------------------------------ the problem: a square equal to a circle
def square_problem() -> SVG:
    W, H = 86, 50
    s = SVG(W, H)
    u = 20                     # mm per unit
    cx, cy = 22, 25
    s.circle(cx, cy, u, fill=ACCENT, stroke="none", opacity=0.2)
    s.circle(cx, cy, u, stroke=ACCENT_DEEP, sw=0.6)
    s.line(cx, cy, cx + u, cy, stroke=INK, sw=0.35)
    s.dot(cx, cy, 0.7, fill=INK)
    s.text(cx + u / 2, cy - 1.4, "1", size=7, anchor="middle", family="serif", italic=True)
    s.text(cx, cy + u + 4.4, "area π", size=6.4, anchor="middle", weight=700, fill=ACCENT_DEEP)
    side = math.sqrt(math.pi) * u
    x0, y0 = 55, cy - side / 2
    s.rect(x0, y0, side, side, fill=NAVY, stroke="none", opacity=0.12)
    s.rect(x0, y0, side, side, stroke=NAVY, sw=0.6, stroke_dasharray="1.6 1")
    s.text(x0 + side / 2, y0 + side / 2 + 4, "?", size=22, anchor="middle", weight=800, family="serif", fill=NAVY)
    s.text(x0 + side / 2, y0 + side + 4.4, "side √π = 1.7725…", size=6.4, anchor="middle", weight=700, fill=NAVY)
    s.text(46.6, cy + 2.4, "=", size=12, anchor="middle", weight=700, fill=INK2)
    return s


# ------------------------------------------------------------------ the rules of the game
def rc_rules() -> SVG:
    W, H = 174, 50
    s = SVG(W, H)
    pw = 42
    titles = ["1. A line through two points", "2. A circle with a centre and a point on it",
              "3. New points where lines and circles cross", "Squaring a rectangle"]
    for i, t in enumerate(titles):
        x = i * (pw + 2.8)
        s.rect(x, 0, pw, H, fill=TINT, stroke="none", rx=1.2)
        s.text(x + 2, 5, t, size=5.6, weight=750, family="tight", fill=ACCENT_DEEP if i == 3 else INK)
    # panel 1
    ax, ay, bx, by = 8, 38, 34, 16
    dx, dy = bx - ax, by - ay
    s.line(ax - dx * 0.2, ay - dy * 0.2, bx + dx * 0.2, by + dy * 0.2, stroke=INK, sw=0.45)
    s.dot(ax, ay, 0.9, fill=ACCENT); s.dot(bx, by, 0.9, fill=ACCENT)
    s.text(ax + 1.6, ay + 3.6, "A", size=6, weight=700, family="serif", italic=True)
    s.text(bx + 1.6, by + 3.6, "B", size=6, weight=700, family="serif", italic=True)
    s.text(4, 46.6, "no measuring marks on the ruler", size=5, fill=INK2)
    # panel 2
    ox = pw + 2.8
    c, p = (ox + 20, 28), (ox + 31, 21)
    r = math.dist(c, p)
    s.circle(c[0], c[1], r, stroke=INK, sw=0.45)
    s.line(c[0], c[1], p[0], p[1], stroke=INK3, sw=0.3, stroke_dasharray="1 0.6")
    s.dot(c[0], c[1], 0.9, fill=ACCENT); s.dot(p[0], p[1], 0.9, fill=ACCENT)
    s.text(c[0] - 1.6, c[1] + 4, "O", size=6, weight=700, family="serif", italic=True, anchor="end")
    s.text(ox + 4, 46.6, "compasses: any centre, any point", size=5, fill=INK2)
    # panel 3: two circles and a line, intersections marked
    ox = 2 * (pw + 2.8)
    c1, c2, rr = (ox + 16, 27), (ox + 27, 27), 10
    s.circle(c1[0], c1[1], rr, stroke=INK, sw=0.4)
    s.circle(c2[0], c2[1], rr, stroke=INK, sw=0.4)
    s.line(ox + 3, 38, ox + 39, 16, stroke=INK, sw=0.4)
    d = c2[0] - c1[0]
    hh = math.sqrt(rr * rr - (d / 2) ** 2)
    for yy in (c1[1] - hh, c1[1] + hh):
        s.dot(c1[0] + d / 2, yy, 1.1, fill=ACCENT_DEEP)
    # line y = 38 - (x - ox - 3) * 22/36 crosses each circle
    m = -22 / 36
    for (cx0, cy0) in (c1, c2):
        # solve (x-cx0)^2 + (y-cy0)^2 = rr^2 with y = 38 + m (x - ox - 3)
        A = 1 + m * m
        k = 38 - m * (ox + 3) - cy0
        B = -2 * cx0 + 2 * m * k
        C = cx0 * cx0 + k * k - rr * rr
        disc = B * B - 4 * A * C
        for sg in (-1, 1):
            xx = (-B + sg * math.sqrt(disc)) / (2 * A)
            s.dot(xx, 38 + m * (xx - ox - 3), 1.1, fill=ACCENT_DEEP)
    s.text(ox + 4, 46.6, "that is all: no other tools allowed", size=5, fill=INK2)
    # panel 4: square a rectangle a x b with the semicircle on a + b
    ox = 3 * (pw + 2.8)
    a, b = 22, 9          # mm
    base = 40
    x0 = ox + 4
    s.rect(x0, base - b, a, b, fill=NAVY, stroke="none", opacity=0.14)
    s.rect(x0, base - b, a, b, stroke=NAVY, sw=0.4)
    s.text(x0 + a / 2, base - 2.4, "a × b", size=5.6, anchor="middle", weight=700, fill=NAVY)
    # semicircle on diameter a + b, from x0 to x0 + a + b, centre:
    R = (a + b) / 2
    cxx = x0 + R
    s.path(f"M{f(x0)} {f(base)} A{f(R)} {f(R)} 0 0 1 {f(x0 + a + b)} {f(base)}", stroke=INK, sw=0.4)
    s.line(x0, base, x0 + a + b, base, stroke=INK, sw=0.4)
    h = math.sqrt(a * b)
    s.line(x0 + a, base, x0 + a, base - h, stroke=ACCENT_DEEP, sw=0.7)
    s.text(x0 + a + 1.2, base - h / 2, "√(ab)", size=5.6, weight=700, fill=ACCENT_DEEP)
    s.text(x0 + a / 2, base + 3.8, "a", size=5.6, anchor="middle", family="serif", italic=True)
    s.text(x0 + a + b / 2, base + 3.8, "b", size=5.6, anchor="middle", family="serif", italic=True)
    s.text(ox + 4, 46.6, "a square of side √(ab) has the same area", size=5, fill=INK2)
    return s


# ------------------------------------------------------------------ Kochanski's near-miss (1685)
def kochanski() -> SVG:
    W, H = 86, 54
    s = SVG(W, H)
    u = 17                      # mm per unit (radius 1)
    ox, oy = 21, 30
    X = lambda x: ox + x * u
    Y = lambda y: oy - y * u
    s.circle(X(0), Y(0), u, fill=TINT, stroke=NAVY, sw=0.5)
    s.line(X(-1.3), Y(1), X(3.3), Y(1), stroke=INK3, sw=0.4)                 # tangent at A
    s.line(X(0), Y(1), X(0), Y(-1), stroke=INK3, sw=0.3, stroke_dasharray="1 0.6")
    cxv = -1 / math.sqrt(3)
    s.line(X(0), Y(0), X(cxv), Y(1), stroke=INK2, sw=0.35)
    s.path(f"M{f(X(0))} {f(Y(0) - 5)} A5 5 0 0 0 {f(X(0) - 5 * math.sin(math.pi / 6))} {f(Y(0) - 5 * math.cos(math.pi / 6))}", stroke=INK2, sw=0.3)
    s.text(X(0) - 2.6, Y(0) - 7.6, "30°", size=5.6, anchor="end", weight=700, fill=INK2)
    # three radii along the tangent from C
    for k in range(3):
        xa, xb = cxv + k, cxv + k + 1
        s.line(X(xa), Y(1) - 1.2, X(xb), Y(1) - 1.2, stroke=ACCENT, sw=1.0)
        s.line(X(xb), Y(1) - 2.2, X(xb), Y(1) - 0.2, stroke=ACCENT, sw=0.4)
        s.text(X((xa + xb) / 2), Y(1) - 2.6, "1", size=5.4, anchor="middle", weight=700, fill=ACCENT_DEEP)
    dxv = 3 + cxv
    s.line(X(0), Y(-1), X(dxv), Y(1), stroke=ACCENT_DEEP, sw=0.9)
    for name, (x, y), dx, dy in [("O", (0, 0), -2.6, 1.4), ("A", (0, 1), 1.2, 3.8), ("B", (0, -1), -1.2, 4.2),
                                 ("C", (cxv, 1), -1.4, -2.6), ("D", (dxv, 1), 1.0, -2.6)]:
        s.dot(X(x), Y(y), 0.8, fill=INK)
        s.text(X(x) + dx, Y(y) + dy, name, size=7, anchor="middle", weight=700, family="serif", italic=True)
    mx, my = X(dxv / 2) + 3.4, Y(0) + 3
    s.text(mx, my, "BD = 3.14153…", size=6.6, weight=800, fill=ACCENT_DEEP, family="tight")
    s.text(mx, my + 4, "π = 3.14159…", size=6.2, weight=600, fill=INK2, family="tight")
    return s


# ------------------------------------------------------------------ the world of numbers: where pi lives
def number_world() -> SVG:
    W, H = 96, 70
    s = SVG(W, H)
    s.rect(0.5, 0.5, 95, 69, fill=ACCENT, stroke="none", rx=3, opacity=0.12)
    s.rect(0.5, 0.5, 95, 69, stroke=ACCENT_DEEP, sw=0.4, rx=3)
    s.rect(3.5, 11, 69, 55.5, fill=PAPER, stroke=INK, sw=0.35, rx=2.6)              # algebraic
    s.rect(6.5, 23, 48, 40.5, fill=TINT, stroke=INK, sw=0.35, rx=2.2)               # constructible
    s.rect(9.5, 35, 28, 25.5, fill=PAPER, stroke=INK, sw=0.35, rx=1.8)              # rational
    s.text(3.5, 7.4, "ALL NUMBERS", size=6.4, weight=800, family="tight", fill=INK)
    s.text(92.5, 7.4, "TRANSCENDENTAL", size=6.4, anchor="end", weight=800, family="tight", fill=ACCENT_DEEP)
    s.text(6.5, 17.6, "ALGEBRAIC", size=6.2, weight=800, family="tight")
    s.text(6.5, 21, "roots of whole-number equations", size=4.8, fill=INK2, family="tight")
    s.text(9.5, 29.4, "CONSTRUCTIBLE", size=6.2, weight=800, family="tight")
    s.text(9.5, 32.8, "ruler and compasses", size=4.8, fill=INK2, family="tight")
    s.text(12.5, 41.2, "RATIONAL", size=6.2, weight=800, family="tight")
    s.text(16, 50.4, "3", size=9.6, anchor="middle", family="serif")
    s.text(28, 50.4, "22⁄7", size=9, anchor="middle", family="serif")
    s.text(23.5, 57.6, "0.333…", size=7.4, anchor="middle", family="serif")
    s.text(46, 45, "√2", size=10, anchor="middle", family="serif")
    s.text(46, 56, "√(1+√2)", size=7.4, anchor="middle", family="serif")
    s.text(63.5, 38, "∛2", size=10, anchor="middle", family="serif")
    s.text(63.5, 43.6, "doubles", size=5, anchor="middle", fill=INK2)
    s.text(63.5, 47.4, "the cube", size=5, anchor="middle", fill=INK2)
    s.text(84, 36, "π", size=20, anchor="middle", weight=800, family="serif", fill=ACCENT_DEEP)
    s.text(84, 52, "e", size=13, anchor="middle", italic=True, family="serif", fill=ACCENT_DEEP)
    return s


# ------------------------------------------------------------------ the spiral of Theodorus: square roots are constructible
def theodorus() -> SVG:
    W, H = 84, 76
    s = SVG(W, H)
    u = 8.2
    cx, cy = 43, 38
    ang = 0.0
    pts = [(cx + u, cy)]
    for n in range(1, 17):
        r = math.sqrt(n)
        a0 = ang
        ang += math.atan(1 / r)
        r1 = math.sqrt(n + 1)
        p0 = (cx + r * u * math.cos(a0), cy - r * u * math.sin(a0))
        p1 = (cx + r1 * u * math.cos(ang), cy - r1 * u * math.sin(ang))
        col = ACCENT if n % 2 else NAVY
        s.poly([(cx, cy), p0, p1], fill=col, stroke=PAPER, sw=0.25, opacity=0.22 + 0.025 * n)
        s.line(p0[0], p0[1], p1[0], p1[1], stroke=INK, sw=0.35)
        if n <= 15:
            lab = {3: "2", 8: "3", 15: "4"}.get(n, f"√{n + 1}")
            lx = cx + (r1 * u + 3.6) * math.cos(ang)
            ly = cy - (r1 * u + 3.6) * math.sin(ang) + 1.6
            sq = n + 1 in (4, 9, 16)
            s.text(lx, ly, lab, size=6.2 if sq else 5.4, anchor="middle", weight=800 if sq else 600,
                   family="serif", fill=ACCENT_DEEP if sq else INK)
    s.line(cx, cy, cx + u, cy, stroke=INK, sw=0.5)
    s.text(cx + u / 2, cy + 3.6, "1", size=5.6, anchor="middle", family="serif", fill=INK2)
    return s


# ------------------------------------------------------------------ the journey of House Bill 246
def bill_journey() -> SVG:
    W, H = 174, 40
    s = SVG(W, H)
    steps = [("18 Jan", ["Introduced by", "Taylor Record"], ["to the Committee", "on Canals"]),
             ("19 Jan", ["Canals", "committee"], ["passes it on", "to Education"]),
             ("2 Feb", ["Education", "committee"], ["recommends", "\"do pass\""]),
             ("5 Feb", ["House of", "Representatives"], ["passes it", "67 votes to 0"]),
             ("11 Feb", ["Senate"], ["sends it to the", "Temperance committee"]),
             ("12 Feb", ["Senate", "debate"], ["postponed", "indefinitely"])]
    n = len(steps)
    w = (W - (n - 1) * 2.4) / n
    for i, (d, a, b) in enumerate(steps):
        x = i * (w + 2.4)
        last, house = i == n - 1, i == 3
        fill = ACCENT if last else (NAVY if house else TINT)
        ink = "#ffffff" if (last or house) else INK
        sub = "rgba(255,255,255,.85)" if (last or house) else INK2
        s.path(f"M{f(x)} 9 L{f(x + w - 2.6)} 9 L{f(x + w + 0.6)} 22 L{f(x + w - 2.6)} 35 L{f(x)} 35 "
               + ("Z" if i == 0 else f"L{f(x + 3.2)} 22 Z"), fill=fill, stroke="none")
        tx = x + (5 if i else 2.4)
        y = 15.4
        for line in a:
            s.text(tx, y, line, size=6.2, weight=800, family="tight", fill=ink); y += 2.9
        y += 1.6
        for line in b:
            s.text(tx, y, line, size=5.4, family="tight", fill=sub); y += 2.6
        s.text(x + (2.4 if i == 0 else 3.4), 5.6, d + " 1897", size=6.2, weight=800, family="tight", fill=ACCENT_DEEP)
    s.text(0, 39.4, "Source: Indiana House and Senate Journals, 1897, as transcribed by W. E. Edington (1935).", size=4.8, fill=INK2)
    return s


# ------------------------------------------------------------------ the first 707 decimals, with Shanks's wrong stretch shaded
def shanks_digits() -> SVG:
    per_row, group = 80, 10
    cw, gap, rh = 2.02, 1.6, 4.9
    rows = math.ceil(707 / per_row)
    W = per_row * cw + (per_row // group - 1) * gap + 1
    H = rows * rh + 3
    s = SVG(W, H)
    for i, ch in enumerate(DIGITS[:707]):
        r, c = divmod(i, per_row)
        x = 0.5 + c * cw + (c // group) * gap
        y = 4 + r * rh
        bad = i >= 527
        if bad:
            s.rect(x - 0.15, y - 3.3, cw + (gap if (c % group == group - 1 and c != per_row - 1 and i != 706) else 0) + 0.3, 4.5,
                   fill=ACCENT, stroke="none", opacity=0.16)
        s.text(x + cw / 2, y, ch, size=6.4, anchor="middle", family="mono",
               fill=ACCENT_DEEP if bad else INK, weight=700 if bad else 400)
    return s


# ------------------------------------------------------------------ digit counts in the first 707 decimals
def digit_counts() -> SVG:
    W, H = 86, 48
    s = SVG(W, H)
    cnt = Counter(DIGITS[:707])
    ch = Chart(s, 10, 4, 72, 34, (-0.6, 9.6), (0, 90))
    ch.grid(yticks=[0, 30, 60, 90], xticks=[], yfmt=str, size=5.6)
    for d in range(10):
        v = cnt[str(d)]
        col = ACCENT if d == 7 else NAVY
        x = ch.X(d)
        s.rect(x - 2.6, ch.Y(v), 5.2, ch.Y(0) - ch.Y(v), fill=col, opacity=0.9 if d == 7 else 0.75)
        s.text(x, ch.Y(v) - 1.2, str(v), size=5.2, anchor="middle", weight=700, family="tight", fill=INK2)
        s.text(x, ch.Y(0) + 4.2, str(d), size=6.4, anchor="middle", weight=800, family="tight", fill=ACCENT_DEEP if d == 7 else INK)
    ch.hline(70.7, stroke=INK2, sw=0.35, dash="1 0.7")
    s.text(ch.X(9.6), ch.Y(70.7) - 6.6, "expected 70.7", size=5, anchor="end", fill=INK2, weight=650)
    s.text(ch.x0, H - 1, "digit", size=5.4, fill=INK2)
    return s


# ------------------------------------------------------------------ Ramanujan's 1913 construction (355/113)
def ramanujan_1913() -> SVG:
    W, H = 86, 74
    s = SVG(W, H)
    u = 24
    ox, oy = 50, 34
    X = lambda x: ox + x * u
    Y = lambda y: oy - y * u
    P, R, O, Hh, T = (-1, 0), (1, 0), (0, 0), (-0.5, 0), (2 / 3, 0)
    Q = (2 / 3, math.sqrt(1 - 4 / 9))
    tq = Q[1]
    sx = 1 - tq * tq / 2
    S = (sx, -math.sqrt(1 - sx * sx))

    def inter(p, d, q, e):
        det = d[0] * (-e[1]) - d[1] * (-e[0])
        t = ((q[0] - p[0]) * (-e[1]) - (q[1] - p[1]) * (-e[0])) / det
        return (p[0] + t * d[0], p[1] + t * d[1])
    RS = (S[0] - R[0], S[1] - R[1]); PS = (S[0] - P[0], S[1] - P[1])
    M = inter(P, PS, O, RS); N = inter(P, PS, T, RS)
    PM, MN = math.dist(P, M), math.dist(M, N)
    kx = -1 + PM * PM / 2
    K = (kx, math.sqrt(1 - kx * kx))
    L = (-1, -MN)
    RK = math.dist(R, K)
    C = (R[0] + (K[0] - R[0]) * 1.5 / RK, R[1] + (K[1] - R[1]) * 1.5 / RK)
    D = inter(C, (L[0] - K[0], L[1] - K[1]), R, (L[0] - R[0], L[1] - R[1]))
    assert abs(math.dist(R, D) ** 2 - 355 / 113) < 1e-9
    s.circle(X(0), Y(0), u, fill=TINT, stroke=NAVY, sw=0.45)
    ln = lambda a, b, **kw: s.line(X(a[0]), Y(a[1]), X(b[0]), Y(b[1]), **kw)
    thin = dict(stroke=INK3, sw=0.3)
    ln(P, R, stroke=INK2, sw=0.35)
    ln(T, Q, **thin); ln(R, S, **thin); ln(P, S, **thin); ln(O, M, **thin); ln(T, N, **thin)
    ln(P, K, **thin); ln((-1, 0.3), (-1, -0.75), stroke=INK3, sw=0.3)
    ln(R, K, stroke=INK2, sw=0.4); ln(K, L, stroke=INK2, sw=0.35); ln(R, L, stroke=INK2, sw=0.4)
    ln(C, D, stroke=INK2, sw=0.35, stroke_dasharray="1 0.6")
    ln(R, D, stroke=ACCENT_DEEP, sw=1.0)
    pts = dict(P=P, R=R, O=O, H=Hh, T=T, Q=Q, S=S, M=M, N=N, K=K, L=L, C=C, D=D)
    off = dict(P=(-2.2, 1.0), R=(2.2, 1.0), O=(0, 3.6), H=(0, 3.6), T=(0.4, 3.6), Q=(1.6, -1.2), S=(1.8, 2.6), M=(-0.6, 3.8),
               N=(1.6, 3.2), K=(-1.6, -1.4), L=(-2.4, 2), C=(1.6, -1.2), D=(-2.4, 2.2))
    for k, v in pts.items():
        s.dot(X(v[0]), Y(v[1]), 0.65, fill=ACCENT_DEEP if k in "RD" else INK)
        dx, dy = off[k]
        s.text(X(v[0]) + dx, Y(v[1]) + dy, k, size=6.6, anchor="middle", weight=700, family="serif", italic=True)
    s.text(1, H - 8, "RD² = 355/113 = 3.14159292…", size=7.4, weight=800, fill=ACCENT_DEEP, family="tight")
    s.text(1, H - 2.6, "so a square on RD has almost exactly the circle's area", size=6, fill=INK2)
    return s


# ------------------------------------------------------------------ decimals per term: Machin, Ramanujan, Chudnovsky
def digits_race() -> SVG:
    W, H = 86, 52
    s = SVG(W, H)

    def machin(n):
        a = mpmath.fsum([(-1) ** k / ((2 * k + 1) * mpmath.mpf(5) ** (2 * k + 1)) for k in range(n)])
        b = mpmath.fsum([(-1) ** k / ((2 * k + 1) * mpmath.mpf(239) ** (2 * k + 1)) for k in range(n)])
        return 4 * (4 * a - b)

    def ramanujan(n):
        t = mpmath.fsum([mpmath.factorial(4 * k) * (1103 + 26390 * k) / (mpmath.factorial(k) ** 4 * mpmath.mpf(396) ** (4 * k)) for k in range(n)])
        return 9801 / (2 * mpmath.sqrt(2) * t)

    def chud(n):
        t = mpmath.fsum([(-1) ** k * mpmath.factorial(6 * k) * (13591409 + 545140134 * k)
                         / (mpmath.factorial(3 * k) * mpmath.factorial(k) ** 3 * mpmath.mpf(640320) ** (3 * k + mpmath.mpf(3) / 2)) for k in range(n)])
        return 1 / (12 * t)
    series = [("Machin (1706)", machin, INK3), ("Ramanujan (1914)", ramanujan, ACCENT), ("Chudnovsky (1988)", chud, NAVY)]
    vals = {name: [correct_decimals(fn(n)) for n in range(1, 5)] for name, fn, _ in series}
    ch = Chart(s, 10, 8, 72, 34, (0.4, 4.6), (0, 60))
    ch.grid(yticks=[0, 20, 40, 60], xticks=[1, 2, 3, 4], yfmt=str, xfmt=str, size=5.6)
    ch.labels("terms added", "correct decimals", size=5.6)
    bw = 4.2
    for j, (name, _, col) in enumerate(series):
        for n in range(1, 5):
            v = vals[name][n - 1]
            x = ch.X(n) + (j - 1) * (bw + 0.6)
            s.rect(x - bw / 2, ch.Y(v), bw, max(ch.Y(0) - ch.Y(v), 0.3), fill=col)
            s.text(x, ch.Y(v) - 1, str(v), size=4.6, anchor="middle", weight=700, family="tight", fill=INK2)
    lx = 12
    for j, (name, _, col) in enumerate(series):
        s.rect(lx, 1.4, 2.6, 2.6, fill=col)
        s.text(lx + 3.6, 3.9, name, size=5.2, weight=700, family="tight")
        lx += 25
    print("decimals per term:", vals)
    return s


if __name__ == "__main__":
    square_problem().save("p5-square-problem.svg")
    rc_rules().save("p5-rules.svg")
    kochanski().save("p5-kochanski.svg")
    number_world().save("p5-number-world.svg")
    theodorus().save("p5-theodorus.svg")
    bill_journey().save("p5-bill-journey.svg")
    shanks_digits().save("p5-shanks-digits.svg")
    digit_counts().save("p5-digit-counts.svg")
    ramanujan_1913().save("p5-ramanujan-1913.svg")
    digits_race().save("p5-digits-race.svg")
    print("1729 =", 1 ** 3 + 12 ** 3, "=", 9 ** 3 + 10 ** 3)
