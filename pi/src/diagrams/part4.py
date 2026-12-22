"""Diagrams for Part 4 (The Infinite Revolution, 1650 - 1800)."""
import math

import mpmath

from lib import (ACCENT, ACCENT_DEEP, INK, INK2, INK3, NAVY, PAPER, PART_COLOURS, RULE, TINT, TINT2,
                 SVG, Chart, f)

mpmath.mp.dps = 40


# ------------------------------------------------------------------ Wallis's product creeping up to pi
def wallis_chart() -> SVG:
    W, H = 100, 64
    s = SVG(W, H)
    ks, vals = [], []
    p = 1.0
    for k in range(1, 501):
        p *= 4 * k * k / (4 * k * k - 1)
        ks.append(k); vals.append(2 * p)
    ch = Chart(s, 12, 5, 84, 48, (1, 500), (2.6, 3.2), xlog=True)
    ch.grid(yticks=[2.6, 2.8, 3.0, 3.2], xticks=[1, 2, 5, 10, 20, 50, 100, 200, 500], yfmt=lambda v: f"{v:.1f}", xfmt=str, size=5.6)
    ch.labels("pairs of fractions multiplied (log scale)", "2 × the product", size=6)
    ch.hline(math.pi, stroke=ACCENT, sw=0.45, dash="1.2 0.8")
    s.text(ch.x0 + 1, ch.Y(math.pi) - 1.4, "π", size=8, weight=800, family="serif", fill=ACCENT_DEEP)
    ch.line(ks, vals, stroke=NAVY, sw=0.7)
    for k in (1, 2, 5, 10, 100):
        s.dot(ch.X(k), ch.Y(vals[k - 1]), 0.9, fill=NAVY)
        s.text(ch.X(k) + 1.2, ch.Y(vals[k - 1]) + 3.2, f"{vals[k - 1]:.4f}", size=5.4, fill=INK2, family="mono")
    return s


# ------------------------------------------------------------------ Newton's slice of a circle
def newton_segment() -> SVG:
    W, H = 84, 50
    s = SVG(W, H)
    u = 76               # mm per unit
    ox, oy = 4, 44
    X = lambda x: ox + x * u
    Y = lambda y: oy - y * u
    # shaded area under y = sqrt(x - x^2) from 0 to 1/4
    pts = [(X(0), Y(0))] + [(X(x), Y(math.sqrt(max(x - x * x, 0)))) for x in [i / 400 for i in range(0, 101)]] + [(X(0.25), Y(0))]
    s.poly(pts, fill=ACCENT, stroke="none", opacity=0.55)
    # the semicircle
    arc = [(X(x), Y(math.sqrt(max(x - x * x, 0)))) for x in [i / 400 for i in range(0, 401)]]
    s.poly(arc, closed=False, stroke=INK, sw=0.5)
    s.line(X(0), Y(0), X(1), Y(0), stroke=INK, sw=0.4)
    # triangle centre - (1/4, 0) - (1/4, sqrt3/4)
    yq = math.sqrt(3) / 4
    s.poly([(X(0.5), Y(0)), (X(0.25), Y(0)), (X(0.25), Y(yq))], fill=TINT2, stroke=NAVY, sw=0.4)
    s.line(X(0.5), Y(0), X(0.25), Y(yq), stroke=NAVY, sw=0.4)
    s.dot(X(0.5), Y(0), 0.8, fill=INK)
    s.text(X(0.5), Y(0) + 3.6, "centre", size=5.8, anchor="middle", fill=INK2)
    s.text(X(0), Y(0) + 3.6, "0", size=6, anchor="middle", family="mono", fill=INK2)
    s.text(X(0.25), Y(0) + 3.6, "¼", size=6.4, anchor="middle", family="serif", fill=INK2)
    s.text(X(1), Y(0) + 3.6, "1", size=6, anchor="middle", family="mono", fill=INK2)
    s.text(X(0.12), Y(0.12), "A", size=8, anchor="middle", weight=800, family="serif", italic=True, fill=ACCENT_DEEP)
    s.text(X(0.36), Y(0.12), "triangle", size=5.8, anchor="middle", fill=NAVY, weight=650)
    s.path(f"M{f(X(0.5) - 6)} {f(Y(0))} A6 6 0 0 1 {f(X(0.5) - 6 * math.cos(math.pi / 3))} {f(Y(0) - 6 * math.sin(math.pi / 3))}", stroke=INK2, sw=0.3)
    s.text(X(0.5) - 8.4, Y(0) - 2.4, "60°", size=5.8, anchor="middle", fill=INK2, weight=650)
    return s


# ------------------------------------------------------------------ area under 1/(1+x^2) is pi/4
def arctan_area() -> SVG:
    W, H = 84, 46
    s = SVG(W, H)
    ch = Chart(s, 10, 4, 68, 34, (0, 3), (0, 1.05))
    ch.grid(yticks=[0, 0.5, 1], xticks=[0, 1, 2, 3], yfmt=str, xfmt=str, size=5.8)
    xs = [i / 100 for i in range(0, 301)]
    shade = [(ch.X(0), ch.Y(0))] + [(ch.X(x), ch.Y(1 / (1 + x * x))) for x in xs if x <= 1] + [(ch.X(1), ch.Y(0))]
    s.poly(shade, fill=ACCENT, stroke="none", opacity=0.45)
    ch.line(xs, [1 / (1 + x * x) for x in xs], stroke=INK, sw=0.6)
    s.text(ch.X(0.5), ch.Y(0.35), "area = π⁄4", size=7, anchor="middle", weight=800, fill=ACCENT_DEEP, family="tight")
    s.text(ch.X(1.6), ch.Y(0.62), "y = 1 ⁄ (1 + x²)", size=6.8, weight=650, family="serif", italic=True)
    return s


# ------------------------------------------------------------------ Machin's angles
def machin_angles() -> SVG:
    W, H = 84, 64
    s = SVG(W, H)
    ox, oy, R = 6, 58, 56
    a = math.atan(1 / 5)
    # 45-degree line
    s.line(ox, oy, ox + R * math.cos(math.pi / 4) * 1.04, oy - R * math.sin(math.pi / 4) * 1.04, stroke=INK, sw=0.4, stroke_dasharray="1.2 0.8")
    s.text(ox + R * 0.74 * math.cos(math.pi / 4) - 4, oy - R * 0.74 * math.sin(math.pi / 4) - 1, "45°", size=6.4, anchor="end", weight=700)
    s.line(ox, oy, ox + R, oy, stroke=INK, sw=0.4)
    for k in range(1, 5):
        ang = k * a
        col = PART_COLOURS[3] if k % 2 else NAVY
        s.path(f"M{ox} {oy} L{f(ox + R * math.cos(ang - a))} {f(oy - R * math.sin(ang - a))} A{R} {R} 0 0 0 {f(ox + R * math.cos(ang))} {f(oy - R * math.sin(ang))} Z",
               fill=col, stroke="none", opacity=0.16 + 0.06 * k)
        s.line(ox, oy, ox + R * math.cos(ang), oy - R * math.sin(ang), stroke=col, sw=0.4)
        mid = ang - a / 2
        s.text(ox + R * 0.82 * math.cos(mid), oy - R * 0.82 * math.sin(mid) + 1, "α", size=7, anchor="middle", weight=700, family="serif", italic=True)
    # the overshoot sliver, magnified in a callout
    end = 4 * a
    px, py = ox + R * math.cos(end), oy - R * math.sin(end)
    s.circle(px, py, 2.4, stroke=ACCENT, sw=0.5)
    s.line(px + 2, py - 1.4, 60, 10, stroke=ACCENT, sw=0.3)
    s.rect(60, 4, 23, 12.5, fill=PAPER, stroke=ACCENT, sw=0.4)
    s.line(62, 14.8, 81, 6.9, stroke=INK, sw=0.4, stroke_dasharray="1 0.6")
    s.line(62, 14.8, 81, 5.4, stroke=NAVY, sw=0.5)
    s.text(71.5, 20.2, "β = arctan 1⁄239", size=4.8, anchor="middle", weight=700, fill=ACCENT_DEEP)
    s.text(71.5, 23.8, "(magnified)", size=4.4, anchor="middle", fill=INK2)
    return s


# ------------------------------------------------------------------ how many terms for 10 decimals?
def terms_needed() -> SVG:
    W, H = 84, 36
    s = SVG(W, H)
    rows = [("Mādhava–Leibniz series", 1e10, INK3), ("Newton's series (1666)", 13, NAVY), ("Machin's formula (1706)", 7, ACCENT)]
    x0, x1 = 36, 82
    lo, hi = 0.0, 10.0
    X = lambda v: x0 + (math.log10(v) - lo) / (hi - lo) * (x1 - x0)
    for i, (lab, v, col) in enumerate(rows):
        y = 5 + i * 9
        s.text(x0 - 1.5, y + 3, lab, size=6, anchor="end", weight=650)
        s.rect(x0, y, max(X(v) - x0, 0.8), 4.2, fill=col)
        txt = "about 10,000,000,000" if v > 1e5 else f"{int(v)}"
        s.text(min(X(v) + 1.2, x1 - 1), y + 3.2, txt, size=6, anchor="start" if v < 1e5 else "end",
               fill=INK if v < 1e5 else "#ffffff", weight=700, family="tight")
    s.text(x1, 33.5, "terms needed for 10 correct decimals (log scale)", size=5.6, anchor="end", fill=INK2)
    return s


# ------------------------------------------------------------------ Basel: all the squares fit in a 2 x 1 box
def basel_squares() -> SVG:
    W, H = 100, 56
    s = SVG(W, H)
    u = 46     # mm per unit
    ox, oy = 2, 4
    s.rect(ox, oy, 2 * u, u, fill="none", stroke=INK3, sw=0.4, stroke_dasharray="1 0.8")
    x = ox
    n = 1
    for k in range(0, 7):
        width = 1 / 2 ** k
        y = oy
        for m in range(2 ** k):
            side = 1 / n
            col = PART_COLOURS[(n - 1) % 10]
            s.rect(x, y, side * u, side * u, fill=col, stroke=PAPER, sw=0.15, opacity=0.9)
            if n <= 7:
                s.text(x + side * u / 2, y + side * u / 2 + 2.2 * (side ** 0.5), f"1⁄{n * n}" if n > 1 else "1",
                       size=max(4.2, 11 * side ** 0.6), anchor="middle", fill="#ffffff", weight=700, family="tight")
            y += side * u
            n += 1
        x += width * u
    s.text(ox + 2 * u, oy + u + 4.6, "2 × 1 box", size=6, anchor="end", fill=INK2)
    return s


def basel_chart() -> SVG:
    W, H = 84, 46
    s = SVG(W, H)
    N = 60
    sums, t = [], 0.0
    for n in range(1, N + 1):
        t += 1 / n ** 2
        sums.append(t)
    ch = Chart(s, 12, 4, 66, 32, (0, N), (1.0, 1.7))
    ch.grid(yticks=[1.0, 1.2, 1.4, 1.6], xticks=[1, 10, 20, 30, 40, 50, 60], yfmt=lambda v: f"{v:.1f}", xfmt=str, size=5.6)
    ch.labels("terms added", "1 + ¼ + ⅑ + …", size=6)
    ch.hline(math.pi ** 2 / 6, stroke=ACCENT, sw=0.45, dash="1.2 0.8")
    s.text(ch.x0 + ch.w, ch.Y(math.pi ** 2 / 6) - 1.4, "π²⁄6 = 1.6449…", size=6.2, anchor="end", weight=700, fill=ACCENT_DEEP)
    ch.line(list(range(1, N + 1)), sums, stroke=NAVY, sw=0.6)
    ch.dots(list(range(1, 11)), sums[:10], r=0.7, fill=NAVY)
    return s


# ------------------------------------------------------------------ Wallis's curves: the quarter circle sits between whole powers
def wallis_curves() -> SVG:
    W, H = 100, 62
    s = SVG(W, H)
    ch = Chart(s, 9, 7, 56, 46, (0, 1), (0, 1.0))
    ch.grid(yticks=[0, 0.5, 1], xticks=[0, 0.5, 1], yfmt=lambda v: f"{v:g}", xfmt=lambda v: f"{v:g}", size=5.8)
    xs = [i / 200 for i in range(0, 201)]
    shade = [(ch.X(0), ch.Y(0))] + [(ch.X(x), ch.Y(math.sqrt(1 - x * x))) for x in xs] + [(ch.X(1), ch.Y(0))]
    s.poly(shade, fill=ACCENT, stroke="none", opacity=0.16)
    curves = [(0, "n = 0", "1", INK3), (1, "n = 1", "⅔", INK2), (2, "n = 2", "8/15", NAVY), (3, "n = 3", "16/35", PART_COLOURS[1])]
    for n, lab, area, col in curves:
        ch.line(xs, [(1 - x * x) ** n for x in xs], stroke=col, sw=0.55)
    ch.line(xs, [math.sqrt(1 - x * x) for x in xs], stroke=ACCENT, sw=1.1)
    # legend at the right
    lx, ly = 71, 12
    s.text(lx, ly - 4.6, "power n", size=5.4, weight=700, fill=INK2, family="tight")
    s.text(W - 1, ly - 4.6, "area", size=5.4, weight=700, fill=INK2, family="tight", anchor="end")
    rows = [(0, "1", INK3, 0.55), (1, "2/3", INK2, 0.55), ("½", "π/4", ACCENT, 1.1), (2, "8/15", NAVY, 0.55), (3, "16/35", PART_COLOURS[1], 0.55)]
    for i, (n, area, col, sw) in enumerate(rows):
        y = ly + i * 8.4
        s.line(lx, y, lx + 6, y, stroke=col, sw=sw + 0.2)
        hot = col == ACCENT
        s.text(lx + 7.6, y + 2, f"{n}", size=6.6 if hot else 6, weight=800 if hot else 650, fill=ACCENT_DEEP if hot else INK, family="tight")
        s.text(W - 1, y + 2, area if not hot else "π/4 = ?", size=6.6 if hot else 6, weight=800 if hot else 600,
               fill=ACCENT_DEEP if hot else INK, family="tight", anchor="end")
    s.text(ch.x0 + ch.w, ch.y0 + ch.h + 8, "x", size=6.4, anchor="end", italic=True, family="serif", fill=INK2)
    s.text(ch.x0, ch.y0 - 2.2, 'y = (1 − x²)<tspan dy="-0.9" style="font-size:1.6px">n</tspan>', size=6.4, weight=650, family="serif", italic=True, fill=INK, raw=True)
    return s


# ------------------------------------------------------------------ fractions closing in on pi, alternately too big and too small
def pi_convergents() -> SVG:
    W, H = 100, 64
    s = SVG(W, H)
    fr = [(3, 1), (22, 7), (333, 106), (355, 113), (103993, 33102)]
    cy = 32
    x0, x1 = 12, 99
    s.line(x0 - 2, cy, x1, cy, stroke=ACCENT, sw=0.7)
    s.text(x0 - 4, cy + 2.6, "π", size=10, anchor="end", weight=800, family="serif", fill=ACCENT_DEEP)
    for i, (p, q) in enumerate(fr):
        err = mpmath.mpf(p) / q - mpmath.pi
        d = float(mpmath.log10(abs(err)))       # -0.85 ... -9.24
        L = (d + 11.8) * 2.4                    # distance from the pi line in mm
        x = x0 + 3 + i * 16.5
        y = cy - L if err > 0 else cy + L
        s.line(x, cy, x, y, stroke=NAVY, sw=0.5)
        s.dot(x, y, 1.2, fill=NAVY)
        s.dot(x, cy, 0.6, fill=ACCENT)
        lab = f"{p}" if q == 1 else f"{p}/{q}"
        val = f"{float(mpmath.mpf(p) / q):.10f}"
        if err > 0:
            s.text(x + 2, y + 1.4, lab, size=6.6, weight=800, family="tight")
            s.text(x + 2, y + 5.0, val, size=4.6, family="mono", fill=INK2)
        else:
            s.text(x + 2, y - 2.2, lab, size=6.6, weight=800, family="tight")
            s.text(x + 2, y + 1.4, val, size=4.6, family="mono", fill=INK2)
    s.text(W - 1, 5, "above π: too big", size=5.6, weight=700, fill=INK2, anchor="end")
    s.text(W - 1, H - 2, "below π: too small", size=5.6, weight=700, fill=INK2, anchor="end")
    return s


# ------------------------------------------------------------------ sin x / x and its zeros at multiples of pi
def sinc_zeros() -> SVG:
    W, H = 174, 52
    s = SVG(W, H)
    lim = 4.3 * math.pi
    ch = Chart(s, 6, 4, 164, 40, (-lim, lim), (-0.3, 1.06))
    # axis
    s.line(ch.X(-lim), ch.Y(0), ch.X(lim), ch.Y(0), stroke=INK3, sw=0.35)
    s.line(ch.X(0), ch.Y(-0.35), ch.X(0), ch.Y(1.08), stroke=INK3, sw=0.3)
    xs = [-lim + i * (2 * lim) / 800 for i in range(801)]
    ch.line(xs, [math.sin(x) / x if abs(x) > 1e-9 else 1.0 for x in xs], stroke=NAVY, sw=0.7)
    labels = {1: "π", 2: "2π", 3: "3π", 4: "4π"}
    for k in range(1, 5):
        for sgn in (1, -1):
            x = sgn * k * math.pi
            s.dot(ch.X(x), ch.Y(0), 1.0, fill=ACCENT)
            s.text(ch.X(x), ch.Y(0) + (5.2 if k % 2 else -2.6), ("−" if sgn < 0 else "") + labels[k], size=6.2, anchor="middle", weight=700,
                   family="serif", fill=ACCENT_DEEP)
    s.text(ch.X(0) + 1.6, ch.Y(1.0) + 1.2, "1", size=5.8, fill=INK2, family="mono")
    s.text(ch.X(1.25 * math.pi), ch.Y(0.62), "y = sin x ⁄ x", size=7, weight=650, family="serif", italic=True)
    return s


if __name__ == "__main__":
    wallis_chart().save("p4-wallis.svg")
    newton_segment().save("p4-newton-segment.svg")
    arctan_area().save("p4-arctan-area.svg")
    machin_angles().save("p4-machin.svg")
    terms_needed().save("p4-terms.svg")
    basel_squares().save("p4-basel-squares.svg")
    basel_chart().save("p4-basel-chart.svg")
    wallis_curves().save("p4-wallis-curves.svg")
    pi_convergents().save("p4-convergents.svg")
    sinc_zeros().save("p4-sinc.svg")
    print("Machin terms for 10 decimals:")
    mpmath.mp.dps = 30
    for n in range(1, 12):
        a = mpmath.fsum([(-1) ** k / ((2 * k + 1) * mpmath.mpf(5) ** (2 * k + 1)) for k in range(n)])
        b = mpmath.fsum([(-1) ** k / ((2 * k + 1) * mpmath.mpf(239) ** (2 * k + 1)) for k in range(n)])
        e = abs(4 * (4 * a - b) - mpmath.pi)
        if e < 5e-11:
            print("  Machin terms:", n, mpmath.nstr(e, 3)); break
    total = 0
    n = 1
    for k in range(0, 7):
        total += 2 ** k
    print("squares drawn:", total)
