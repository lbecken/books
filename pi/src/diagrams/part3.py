"""Diagrams for Part 3 (East and West, 200 - 1630)."""
import math

import mpmath

from lib import (ACCENT, ACCENT_DEEP, INK, INK2, INK3, NAVY, PAPER, PART_COLOURS, RULE, TINT, TINT2,
                 SVG, Chart, f)

mpmath.mp.dps = 50


# ------------------------------------------------------------------ Liu Hui: doubling the sides with Pythagoras
def liu_doubling() -> SVG:
    W, H = 84, 62
    s = SVG(W, H)
    O = (30, 56)
    R = 50
    a1, a2 = math.radians(-90 - 30), math.radians(-90 + 30)
    A = (O[0] + R * math.cos(a1), O[1] + R * math.sin(a1))
    B = (O[0] + R * math.cos(a2), O[1] + R * math.sin(a2))
    M = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
    C = (O[0], O[1] - R)
    s.path(f"M{f(O[0] + R * math.cos(a1 - 0.2))} {f(O[1] + R * math.sin(a1 - 0.2))} A{R} {R} 0 0 1 {f(O[0] + R * math.cos(a2 + 0.2))} {f(O[1] + R * math.sin(a2 + 0.2))}",
           stroke=INK, sw=0.5)
    s.poly([O, A, B], fill=TINT, stroke=NAVY, sw=0.35)
    s.poly([A, C, B], fill=TINT2, stroke=ACCENT, sw=0.5, closed=False)
    s.line(*O, *C, stroke=INK, sw=0.3, stroke_dasharray="0.9 0.7")
    s.poly([(M[0], M[1] - 1.6), (M[0] + 1.6, M[1] - 1.6), (M[0] + 1.6, M[1])], closed=False, stroke=INK, sw=0.2)
    for P, lab, dx, dy in [(O, "O", -2.5, 1.5), (A, "A", -3, 1), (B, "B", 1.6, 1), (M, "M", 1.6, 3.2), (C, "C", -1, -1.8)]:
        s.dot(*P, 0.7, fill=INK)
        s.text(P[0] + dx, P[1] + dy, lab, size=7.5, weight=700, family="serif", italic=True)
    s.text((O[0] + A[0]) / 2 - 3.5, (O[1] + A[1]) / 2, "r", size=8, family="serif", italic=True, fill=NAVY, anchor="end")
    s.text(O[0] + 1.6, (M[1] + C[1]) / 2 + 1.2, "MC", size=6.4, anchor="start", fill=INK2, weight=650, family="tight")
    s.text((A[0] + C[0]) / 2 - 2.4, (A[1] + C[1]) / 2 - 1.4, "new side", size=6.2, anchor="end", fill=ACCENT_DEEP, weight=700, family="tight")
    s.text(64, 18, "AB: old side", size=6.2, fill=NAVY, weight=700, family="tight")
    s.text(64, 22.6, "AC: side with", size=6.2, fill=ACCENT_DEEP, weight=700, family="tight")
    s.text(64, 26.4, "twice as many", size=6.2, fill=ACCENT_DEEP, weight=700, family="tight")
    s.text(64, 30.2, "sides", size=6.2, fill=ACCENT_DEEP, weight=700, family="tight")
    return s


# ------------------------------------------------------------------ Liu Hui's inequality: the strips cover the gaps
def liu_inequality() -> SVG:
    W, H = 70, 70
    s = SVG(W, H)
    c, R = 35, 30
    n = 6
    s.circle(c, c, R, fill=TINT, stroke="none")
    pts12 = [(c + R * math.cos(-math.pi / 2 + 2 * math.pi * k / 12), c + R * math.sin(-math.pi / 2 + 2 * math.pi * k / 12)) for k in range(12)]
    # rectangles on each side of the hexagon, height MC
    for k in range(6):
        a = -math.pi / 2 + 2 * math.pi * k / 6
        b = a + 2 * math.pi / 6
        A = (c + R * math.cos(a), c + R * math.sin(a))
        B = (c + R * math.cos(b), c + R * math.sin(b))
        mid = (a + b) / 2
        h = R - R * math.cos(math.pi / 6)
        nx, ny = math.cos(mid), math.sin(mid)
        s.poly([A, B, (B[0] + nx * h, B[1] + ny * h), (A[0] + nx * h, A[1] + ny * h)], fill=ACCENT, stroke="none", opacity=0.35)
    s.poly(pts12, fill=TINT2, stroke=ACCENT, sw=0.5)
    s.regular_polygon(c, c, R, 6, rot=-math.pi / 2, fill="none", stroke=NAVY, sw=0.4)
    s.circle(c, c, R, fill="none", stroke=INK, sw=0.5)
    return s


# ------------------------------------------------------------------ Chinese values through the centuries
CHINA = [
    ("early value", 0, 3.0),
    ("Liu Xin", 9, 3.1547),
    ("Zhang Heng (√10)", 125, math.sqrt(10)),
    ("Wang Fan", 250, 142 / 45),
    ("Liu Hui", 263, 3.14),
    ("Zu Chongzhi", 480, 355 / 113),
]


def china_chart() -> SVG:
    W, H = 100, 66
    s = SVG(W, H)
    ch = Chart(s, 12, 5, 84, 50, (-20, 520), (2.98, 3.2))
    ch.grid(yticks=[3.0, 3.05, 3.1, 3.15, 3.2], xticks=[0, 100, 200, 300, 400, 500], yfmt=lambda v: f"{v:.2f}", xfmt=lambda v: f"{v} CE" if v else "0", size=5.8)
    ch.labels("year", "value used for π", size=6)
    ch.hline(math.pi, stroke=ACCENT, sw=0.45, dash="1.2 0.8")
    s.text(ch.x0 + ch.w, ch.Y(math.pi) + 3.6, "π", size=8, anchor="end", weight=800, family="serif", fill=ACCENT_DEEP)
    for name, yr, v in CHINA:
        x, y = ch.X(yr), ch.Y(v)
        s.dot(x, y, 1.2, fill=NAVY)
        dy = -2.2 if name not in ("Liu Hui", "Zu Chongzhi") else 4.2
        anchor = "start" if yr < 400 else "end"
        dx = 1.8 if anchor == "start" else -1.8
        if name.startswith("Zhang"):                          # centred over its dot, clear of Wang Fan
            anchor, dx, dy = "middle", 0, -4.4
        s.text(x + dx, y + dy, name, size=6.6, anchor=anchor, weight=650)
    return s


# ------------------------------------------------------------------ Zu Chongzhi: zoom at the 7th decimal
def zu_zoom() -> SVG:
    W, H = 84, 26
    s = SVG(W, H)
    v0, v1 = 3.14159255, 3.14159300
    X = lambda v: 4 + (v - v0) / (v1 - v0) * 76
    y = 14
    s.rect(X(3.1415926), y - 2.2, X(3.1415927) - X(3.1415926), 4.4, fill=TINT2)
    s.line(X(v0), y, X(v1), y, stroke=INK, sw=0.35)
    for k in range(0, 10):
        v = 3.1415926 + (k - 0) * 1e-8 * 5 - 5e-8
        if v0 <= v <= v1:
            s.line(X(v), y - 0.8, X(v), y + 0.8, stroke=INK, sw=0.2)
    for v, lab in [(3.1415926, "3.1415926"), (3.1415927, "3.1415927")]:
        s.line(X(v), y - 2.6, X(v), y + 2.6, stroke=NAVY, sw=0.4)
        s.text(X(v), y + 6.4, lab, size=5.8, anchor="middle", fill=NAVY, family="mono")
    s.line(X(math.pi), y - 5, X(math.pi), y, stroke=INK, sw=0.5)
    s.text(X(math.pi), y - 6.2, "π", size=8.5, anchor="middle", weight=800, family="serif")
    s.dot(X(355 / 113), y, 1.2, fill=ACCENT)
    s.text(X(355 / 113), y - 3.2, "355⁄113", size=6.6, anchor="middle", weight=750, fill=ACCENT_DEEP, family="serif")
    s.text(42, 24.8, "Zu's limits (shaded) are 0.0000001 apart", size=5.8, anchor="middle", fill=INK2)
    return s


# ------------------------------------------------------------------ Sulba Sutras: circle from a square
def sulba() -> SVG:
    W, H = 60, 60
    s = SVG(W, H)
    c = 30
    a = 17     # half-side of the square
    s.rect(c - a, c - a, 2 * a, 2 * a, fill=TINT, stroke=NAVY, sw=0.5)
    r = a * (2 + math.sqrt(2)) / 3
    s.circle(c, c, r, fill="none", stroke=ACCENT, sw=0.6)
    D = (c + a, c - a)
    s.line(c, c, *D, stroke=INK, sw=0.3)
    E = (c, c - a * math.sqrt(2))
    s.path(f"M{f(D[0])} {f(D[1])} A{f(a * math.sqrt(2))} {f(a * math.sqrt(2))} 0 0 0 {f(E[0])} {f(E[1])}", stroke=INK3, sw=0.3, stroke_dasharray="0.8 0.7")
    s.line(c, c, *E, stroke=INK, sw=0.3)
    P = (c, c - a)
    Q = (c, c - a - (a * math.sqrt(2) - a) / 3)
    s.dot(*P, 0.7, fill=INK); s.dot(*E, 0.7, fill=INK); s.dot(*Q, 0.9, fill=ACCENT)
    s.text(E[0] + 1.6, E[1] + 1, "E", size=6.5, family="serif", italic=True, weight=700)
    s.text(P[0] + 1.6, P[1] + 3, "P", size=6.5, family="serif", italic=True, weight=700)
    s.text(Q[0] - 1.6, Q[1] + 1.6, "Q", size=6.5, family="serif", italic=True, weight=700, anchor="end", fill=ACCENT_DEEP)
    s.text(D[0] + 1.2, D[1] - 0.6, "D", size=6.5, family="serif", italic=True, weight=700)
    s.text(c, c + 4, "O", size=6.5, family="serif", italic=True, weight=700, anchor="middle")
    return s


# ------------------------------------------------------------------ Madhava's end corrections
def madhava_chart() -> SVG:
    W, H = 100, 60
    s = SVG(W, H)
    ns = list(range(2, 61))
    pi = mpmath.pi

    def leib(n):
        return 4 * mpmath.fsum([(-1) ** k / mpmath.mpf(2 * k + 1) for k in range(n)])

    series = {"plain": [], "F1": [], "F2": [], "F3": []}
    for n in ns:
        base = leib(n)
        series["plain"].append(abs(base - pi))
        for key, F in [("F1", mpmath.mpf(1) / (4 * n)), ("F2", mpmath.mpf(n) / (4 * n * n + 1)),
                       ("F3", mpmath.mpf(n * n + 1) / (4 * n ** 3 + 5 * n))]:
            series[key].append(abs(base + 4 * (-1) ** n * F - pi))
    ch = Chart(s, 14, 5, 64, 42, (1, 61), (1e-13, 1), ylog=True)
    ticks = [1, 1e-3, 1e-6, 1e-9, 1e-12]
    ch.grid(yticks=ticks, xticks=[1, 10, 20, 30, 40, 50, 60],
            yfmt=lambda v: {1: "1", 1e-3: "0.001", 1e-6: "10⁻⁶", 1e-9: "10⁻⁹", 1e-12: "10⁻¹²"}[v], xfmt=str, size=5.8)
    ch.labels("number of terms of 1 − ⅓ + ⅕ − …", "error in π (log scale)", size=6)
    cols = {"plain": INK3, "F1": NAVY, "F2": PART_COLOURS[3], "F3": ACCENT}
    labels = {"plain": "series alone", "F1": "+ 1st correction", "F2": "+ 2nd correction", "F3": "+ 3rd correction"}
    for key in ["plain", "F1", "F2", "F3"]:
        ys = [float(v) for v in series[key]]
        ch.line(ns, ys, stroke=cols[key], sw=0.7)
        s.text(ch.X(61) + 0.6, ch.Y(ys[-1]) + 1, labels[key], size=5.6, fill=cols[key], weight=700)
    return s


# ------------------------------------------------------------------ al-Kashi's polygon on the Earth
def kashi_equator() -> SVG:
    W, H = 84, 52
    s = SVG(W, H)
    cx, cy, R = 24, 26, 20
    s.circle(cx, cy, R, fill="#CFE0EC", stroke=NAVY, sw=0.5)
    s.text(cx, cy + 1.6, "Earth", size=7, anchor="middle", weight=700, fill=NAVY)
    # zoom window on the top of the circle
    s.rect(cx - 2, cy - R - 2, 4, 4, fill="none", stroke=ACCENT, sw=0.4)
    s.line(cx + 2, cy - R - 2, 52, 6, stroke=ACCENT, sw=0.25)
    s.line(cx + 2, cy - R + 2, 52, 46, stroke=ACCENT, sw=0.25)
    s.rect(52, 6, 30, 40, fill=PAPER, stroke=ACCENT, sw=0.5)
    # inside the window: three polygon sides, each 5 cm, along a curve that looks straight
    for k in range(3):
        x0 = 55 + k * 8.5
        s.line(x0, 26, x0 + 8, 26, stroke=INK, sw=0.6)
        s.dot(x0, 26, 0.7, fill=INK)
    s.dot(55 + 3 * 8.5 - 0.5, 26, 0.7, fill=INK)
    s.text(67, 32, "each side ≈ 5 cm", size=6, anchor="middle", weight=700, fill=ACCENT_DEEP)
    s.text(67, 16, "805,306,368 sides", size=6, anchor="middle", weight=650, fill=INK)
    s.text(67, 20, "round the equator", size=6, anchor="middle", fill=INK2)
    return s


# ------------------------------------------------------------------ Viete: squares doubling
def viete_polys() -> SVG:
    W, H = 120, 40
    s = SVG(W, H)
    R = 13.4
    vals = [(4, 2.0), (8, 2.8284), (16, 3.0615), (32, 3.1214)]
    for i, (n, area) in enumerate(vals):
        cx = 17 + i * 29
        s.circle(cx, 17, R, fill=TINT, stroke=INK, sw=0.4)
        s.regular_polygon(cx, 17, R, n, rot=-math.pi / 2, fill=TINT2, stroke=ACCENT, sw=0.5)
        s.text(cx, 37.5, f"{n} sides: {area}", size=6, anchor="middle", weight=650, family="tight")
    return s


# ------------------------------------------------------------------ Snell and Huygens versus the classical method
def snell_chart() -> SVG:
    W, H = 100, 56
    s = SVG(W, H)
    ns = [6, 12, 24, 48, 96]

    def decimals(lo, hi):
        lo, hi = mpmath.mpf(lo), mpmath.mpf(hi)
        d = 0
        while True:
            scale = mpmath.mpf(10) ** (d + 1)
            if mpmath.floor(lo * scale) == mpmath.floor(hi * scale) == mpmath.floor(mpmath.pi * scale):
                d += 1
            else:
                return d

    classical, snell = [], []
    for n in ns:
        x = mpmath.pi / n
        classical.append(decimals(n * mpmath.sin(x), n * mpmath.tan(x)))
        snell.append(decimals(n * 3 * mpmath.sin(x) / (2 + mpmath.cos(x)), n * (2 * mpmath.sin(x) + mpmath.tan(x)) / 3))
    ch = Chart(s, 12, 5, 82, 38, (4.5, 130), (0, 8), xlog=True)
    ch.grid(yticks=[0, 2, 4, 6, 8], xticks=ns, yfmt=str, xfmt=str, size=5.8)
    ch.labels("number of sides of the polygon", "decimals of π guaranteed", size=6)
    bw = 3.2
    for i, n in enumerate(ns):
        x = ch.X(n)
        s.rect(x - bw - 0.3, ch.Y(classical[i]), bw, ch.Y(0) - ch.Y(classical[i]), fill=INK3)
        s.rect(x + 0.3, ch.Y(snell[i]), bw, ch.Y(0) - ch.Y(snell[i]), fill=ACCENT)
    s.rect(16, 6, 3, 3, fill=INK3); s.text(20.5, 8.6, "Archimedes' method", size=5.8, weight=650)
    s.rect(16, 11, 3, 3, fill=ACCENT); s.text(20.5, 13.6, "Snell and Huygens' improved bounds", size=5.8, weight=650)
    return s, classical, snell


def leibniz_zigzag() -> SVG:
    """Partial sums of 4(1 - 1/3 + 1/5 - ...) bouncing either side of pi."""
    W, H = 178, 46
    s = SVG(W, H)
    N = 24
    sums, t = [], 0.0
    for k in range(N):
        t += 4 * (-1) ** k / (2 * k + 1)
        sums.append(t)
    ch = Chart(s, 12, 3, 160, 34, (0.4, N + 0.6), (2.4, 4.1))
    ch.grid(yticks=[2.6, 2.8, 3.0, 3.2, 3.4, 3.6, 3.8, 4.0], xticks=[1, 4, 8, 12, 16, 20, 24], yfmt=lambda v: f"{v:.1f}", xfmt=str, size=5.6)
    ch.labels("terms added", "", size=6)
    ch.hline(math.pi, stroke=ACCENT, sw=0.45, dash="1.2 0.8")
    s.text(ch.x0 + ch.w, ch.Y(math.pi) - 1.4, "π", size=8, anchor="end", weight=800, family="serif", fill=ACCENT_DEEP)
    ch.line(list(range(1, N + 1)), sums, stroke=NAVY, sw=0.5)
    ch.dots(list(range(1, N + 1)), sums, r=0.9, fill=NAVY)
    for k in (1, 2, 3, 4):
        s.text(ch.X(k) + 1.6, ch.Y(sums[k - 1]) + (1.2 if k % 2 else 2.4), f"{sums[k - 1]:.3f}", size=5.6, fill=INK2, family="mono")
    s.text(ch.X(24) - 1, ch.Y(sums[23]) + 4, f"after 24 terms: {sums[23]:.4f}", size=5.8, anchor="end", fill=INK2, family="mono")
    return s


if __name__ == "__main__":
    leibniz_zigzag().save("p3-zigzag.svg")
    liu_doubling().save("p3-liu-doubling.svg")
    liu_inequality().save("p3-liu-inequality.svg")
    china_chart().save("p3-china-values.svg")
    zu_zoom().save("p3-zu-zoom.svg")
    sulba().save("p3-sulba.svg")
    madhava_chart().save("p3-madhava.svg")
    kashi_equator().save("p3-kashi-equator.svg")
    viete_polys().save("p3-viete.svg")
    sc, classical, snell = snell_chart()
    sc.save("p3-snell.svg")
    print("decimals classical:", classical, " snell/huygens:", snell)


# ------------------------------------------------------------------ counting rods
ROD = "#C9A15B"


def rod_digit(s: SVG, x: float, y: float, d: int, vertical: bool, L: float = 9.0, gap: float = 2.0, w: float = 1.1):
    """Draw digit d (1-9) in Chinese rod numerals at (x, y) = top-left of a cell L x L."""
    def vrod(cx, top, length):
        s.rect(cx - w / 2, top, w, length, fill=ROD, stroke="#8A6A2E", sw=0.15, rx=0.4)

    def hrod(left, cy, length):
        s.rect(left, cy - w / 2, length, w, fill=ROD, stroke="#8A6A2E", sw=0.15, rx=0.4)

    if d == 0:
        return
    n5, rest = (1, d - 5) if d > 5 else (0, d)
    if vertical:
        count = rest
        total = (count - 1) * gap
        x0 = x + L / 2 - total / 2
        top = y + (2.4 if n5 else 0)
        for i in range(count):
            vrod(x0 + i * gap, top, L - (2.4 if n5 else 0))
        if n5:
            bar = max(total + 2.4, 6.0)
            hrod(x + L / 2 - bar / 2, y + 0.6, bar)
    else:
        count = rest
        total = (count - 1) * gap
        y0 = y + L / 2 - total / 2
        left = x + (2.4 if n5 else 0)
        for i in range(count):
            hrod(left, y0 + i * gap, L - (2.4 if n5 else 0))
        if n5:
            bar = max(total + 2.4, 6.0)
            vrod(x + 0.6, y + L / 2 - bar / 2, bar)


def counting_rods() -> SVG:
    W, H = 84, 30
    s = SVG(W, H)
    digits = [3, 1, 4, 1, 6]
    s.rect(0, 0, W, 21, fill="#3B2A1E", rx=1.5)
    for i, d in enumerate(digits):
        x = 6 + i * 15.5
        rod_digit(s, x, 6, d, vertical=(i % 2 == 0))
        s.text(x + 4.5, 27.6, str(d), size=8, anchor="middle", weight=700, family="serif")
    s.text(6 + 15.5 - 3.4, 27.6, ".", size=10, anchor="middle", weight=800, family="serif")
    return s


# ------------------------------------------------------------------ how good is each denominator?
def denominator_chart() -> SVG:
    W, H = 100, 50
    s = SVG(W, H)
    qs = list(range(1, 201))
    errs = []
    for q in qs:
        p = round(q * math.pi)
        errs.append(abs(p / q - math.pi))
    ch = Chart(s, 14, 4, 82, 36, (0, 201), (1e-7, 1), ylog=True)
    ch.grid(yticks=[1, 1e-2, 1e-4, 1e-6], xticks=[1, 50, 100, 150, 200],
            yfmt=lambda v: {1: "1", 1e-2: "0.01", 1e-4: "0.0001", 1e-6: "10⁻⁶"}[v], xfmt=str, size=5.8)
    ch.labels("bottom number of the fraction", "smallest possible error (log scale)", size=6)
    for q, e in zip(qs, errs):
        x, y = ch.X(q), ch.Y(max(e, 1.1e-7))
        s.line(x, ch.Y(1), x, y, stroke=INK3 if q not in (7, 113) else ACCENT, sw=0.25 if q not in (7, 113) else 0.7)
    s.text(ch.X(7) + 1.4, ch.Y(errs[6]) + 1.4, "22⁄7", size=6.4, weight=750, fill=ACCENT_DEEP, family="serif")
    s.text(ch.X(113) + 1.4, ch.Y(errs[112]) + 2, "355⁄113", size=6.4, weight=750, fill=ACCENT_DEEP, family="serif")
    return s


# ------------------------------------------------------------------ the record ladder: decimals of pi known, by year
RECORDS = [
    (-250, 2, "Archimedes"), (150, 3, "Ptolemy"), (263, 3, "Liu Hui"), (480, 7, "Zu Chongzhi"), (499, 3, "Aryabhata"),
    (1400, 10, "Mādhava"), (1424, 16, "al-Kāshī"), (1593, 9, "Viète"), (1593, 15, "van Roomen"), (1596, 20, "van Ceulen"),
    (1621, 35, "van Ceulen / Snell"), (1630, 39, "Grienberger"),
]


def record_ladder() -> SVG:
    W, H = 178, 54
    s = SVG(W, H)
    ch = Chart(s, 12, 4, 150, 40, (-300, 1700), (0, 42))
    ch.grid(yticks=[0, 10, 20, 30, 40], xticks=[-250, 0, 250, 500, 750, 1000, 1250, 1500],
            yfmt=str, xfmt=lambda v: f"{-v} BCE" if v < 0 else (f"{v} CE" if v else "0"), size=5.8)
    ch.labels("year", "decimals of π known", size=6)
    best, pts = 0, []
    xs = sorted(RECORDS)
    for yr, d, name in xs:
        if d > best:
            pts.append((yr, best)); pts.append((yr, d)); best = d
    pts.append((1700, best))
    ch.line([p[0] for p in pts], [p[1] for p in pts], stroke=ACCENT, sw=0.6)
    for yr, d, name in RECORDS:
        s.dot(ch.X(yr), ch.Y(d), 1.0, fill=NAVY)
    labels = {"Archimedes": (2, -2.2), "Zu Chongzhi": (2, -2.2), "Mādhava": (-2, -2.2), "al-Kāshī": (-2, -2.2),
              "van Ceulen": (-2, -2.2), "van Ceulen / Snell": (-2, -2.2), "Grienberger": (-2, -2.2)}
    for yr, d, name in RECORDS:
        if name in labels:
            dx, dy = labels[name]
            s.text(ch.X(yr) + dx, ch.Y(d) + dy, name, size=5.8, anchor="start" if dx > 0 else "end", weight=650)
    return s


# ------------------------------------------------------------------ a sketch map: Leiden, Delft, The Hague
def dutch_map() -> SVG:
    W, H = 84, 70
    s = SVG(W, H)
    places = {"Leiden": (52.160, 4.493), "The Hague": (52.080, 4.313), "Delft": (52.012, 4.358)}
    lat0, lon0 = 52.08, 4.40
    kx = 111.32 * math.cos(math.radians(lat0))   # km per degree of longitude
    ky = 110.57
    scale = 2.05                                   # mm per km
    X = lambda lon: 42 + (lon - lon0) * kx * scale
    Y = lambda lat: 34 - (lat - lat0) * ky * scale
    # schematic coastline (approximate)
    coast = [(52.30, 4.47), (52.20, 4.39), (52.12, 4.27), (52.06, 4.20), (51.98, 4.10)]
    sea = [(X(lon), Y(lat)) for lat, lon in coast] + [(0, H), (0, 0)]
    clamp = lambda x, y: (min(max(x, 0), W), min(max(y, 0), H))
    edge = [clamp(X(lon), Y(lat)) for lat, lon in coast]
    s.poly([(edge[0][0], 0)] + edge + [(edge[-1][0], H), (0, H), (0, 0)], fill="#DCE8F0", stroke="none")
    s.text(6, 12, "North Sea", size=6.2, weight=650, fill="#5B7A90", italic=True)
    for name, (lat, lon) in places.items():
        s.dot(X(lon), Y(lat), 1.3, fill=ACCENT)
    def dist(a, b):
        (la1, lo1), (la2, lo2) = places[a], places[b]
        return math.hypot((lo1 - lo2) * kx, (la1 - la2) * ky)
    for a, b in [("Leiden", "The Hague"), ("The Hague", "Delft")]:
        (la1, lo1), (la2, lo2) = places[a], places[b]
        s.line(X(lo1), Y(la1), X(lo2), Y(la2), stroke=INK3, sw=0.3, stroke_dasharray="0.9 0.7")
        mx, my = (X(lo1) + X(lo2)) / 2, (Y(la1) + Y(la2)) / 2
        s.text(mx + 1.5, my, f"{dist(a, b):.0f} km", size=5.6, fill=INK2, family="tight")
    s.text(X(places["Leiden"][1]) + 2, Y(places["Leiden"][0]) - 1, "Leiden", size=7, weight=750, family="tight")
    s.text(X(places["The Hague"][1]) + 2.2, Y(places["The Hague"][0]) + 1, "The Hague", size=7, weight=750, family="tight")
    s.text(X(places["Delft"][1]) + 2, Y(places["Delft"][0]) + 2.4, "Delft", size=7, weight=750, family="tight")
    s.text(W - 1, H - 1.5, "sketch map, distances in a straight line", size=5, anchor="end", fill=INK3)
    return s, {k: round(dist(*k.split("|")), 1) for k in ["Leiden|The Hague", "The Hague|Delft", "Leiden|Delft"]}


if __name__ == "__main__":
    counting_rods().save("p3-rods.svg")
    denominator_chart().save("p3-denominators.svg")
    record_ladder().save("p3-record-ladder.svg")
    m, d = dutch_map()
    m.save("p3-dutch-map.svg")
    print("distances km:", d)


def sea_island() -> SVG:
    """Liu Hui's Sea Island problem: two poles of equal height, sight lines from the ground to the peak."""
    W, H = 84, 40
    s = SVG(W, H)
    ground = 34
    s.rect(0, ground, W, 6, fill="#DCE8F0")
    # island
    s.path(f"M2 {ground} Q12 8 22 {ground} Z", fill="#9DB88A", stroke=INK, sw=0.3)
    peak = (12, 21 - 0.3)
    peak = (12, 21)
    h = 4.5
    p1, p2 = 34, 52
    for px in (p1, p2):
        s.line(px, ground, px, ground - h, stroke=INK, sw=0.8)
    # sight points on the ground beyond each pole (eye at ground level, aligned with pole top and peak)
    def sight(px):
        # line through peak (12, 21) and pole top (px, ground-h) hits ground at x
        x0, y0 = peak; x1, y1 = px, ground - h
        t = (ground - y0) / (y1 - y0)
        return x0 + t * (x1 - x0)
    for px in (p1, p2):
        gx = sight(px)
        s.line(*peak, gx, ground, stroke=ACCENT, sw=0.35, stroke_dasharray="1 0.7")
        s.dot(gx, ground, 0.8, fill=ACCENT)
    s.dot(*peak, 0.9, fill=INK)
    s.text(12, 18, "peak?", size=6.2, anchor="middle", weight=700)
    s.text(p1, ground + 3.2, "pole", size=5.8, anchor="middle", fill=INK2)
    s.text(p2, ground + 3.2, "pole", size=5.8, anchor="middle", fill=INK2)
    s.text(W - 1, 6, "two sightings give the", size=5.8, anchor="end", fill=INK2)
    s.text(W - 1, 9.6, "island's height and distance", size=5.8, anchor="end", fill=INK2)
    return s


if __name__ == "__main__":
    sea_island().save("p3-sea-island.svg")
