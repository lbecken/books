"""Diagrams for Part 7, spreads 7.5-7.8: calculus, the series race, the bell curve, Stirling."""
import math
import random
from pathlib import Path

import mpmath

from lib import (ACCENT, ACCENT_DEEP, INK, INK2, INK3, NAVY, PAPER, PART_COLOURS, RULE, TINT, TINT2,
                 SVG, Chart, f)

mpmath.mp.dps = 3200
DIGITS = (Path(__file__).resolve().parents[1] / "data" / "pi-digits.txt").read_text().strip()


def correct(v) -> int:
    s = mpmath.nstr(v, 3000, strip_zeros=False)
    if not s.startswith("3."):
        return 0
    n = 0
    for x, y in zip(s[2:], DIGITS):
        if x != y:
            break
        n += 1
    return n


# ------------------------------------------------------------------ 7.5 rectangles under a quarter circle
def riemann_panels() -> SVG:
    W, H = 174, 62
    s = SVG(W, H)
    for p, n in enumerate((4, 16, 64)):
        ox, oy, u = 6 + p * 58, 52, 46
        xs = [i / 200 for i in range(201)]
        for i in range(n):
            x0, x1 = i / n, (i + 1) / n
            hi = math.sqrt(1 - x0 * x0)
            lo = math.sqrt(1 - x1 * x1)
            s.rect(ox + x0 * u, oy - hi * u, (x1 - x0) * u, hi * u, fill=NAVY, stroke=PAPER if n < 64 else "none", sw=0.15, opacity=0.18)
            s.rect(ox + x0 * u, oy - lo * u, (x1 - x0) * u, lo * u, fill=ACCENT, stroke=PAPER if n < 64 else "none", sw=0.15, opacity=0.75)
        s.poly([(ox + x * u, oy - math.sqrt(max(1 - x * x, 0)) * u) for x in xs], closed=False, stroke=INK, sw=0.6)
        s.line(ox, oy, ox + u + 2, oy, stroke=INK, sw=0.35)
        s.line(ox, oy, ox, oy - u - 2, stroke=INK, sw=0.35)
        lo4 = 4 * sum(math.sqrt(1 - ((i + 1) / n) ** 2) for i in range(n)) / n
        hi4 = 4 * sum(math.sqrt(1 - (i / n) ** 2) for i in range(n)) / n
        s.text(ox + u / 2, oy + 4.6, f"{n} strips", size=6, anchor="middle", weight=800, family="tight")
        s.text(ox + u / 2, oy + 8.8, f"{lo4:.4f} < π < {hi4:.4f}", size=5.4, anchor="middle", weight=650, family="tight", fill=ACCENT_DEEP)
    return s


# ------------------------------------------------------------------ 7.5 arctan levels off at pi/2
def arctan_curve() -> SVG:
    W, H = 86, 46
    s = SVG(W, H)
    ch = Chart(s, 11, 5, 70, 32, (0, 20), (0, 1.75))
    ch.grid(yticks=[0, 0.5, 1, 1.5], xticks=[0, 5, 10, 15, 20], yfmt=lambda v: f"{v:g}", xfmt=str, size=5.4)
    ch.hline(math.pi / 2, stroke=ACCENT, sw=0.45, dash="1.2 0.8")
    s.text(ch.X(20), ch.Y(math.pi / 2) - 1.4, "π⁄2 = 1.5708…", size=5.8, anchor="end", weight=750, fill=ACCENT_DEEP, family="tight")
    xs = [i / 20 for i in range(401)]
    ch.line(xs, [math.atan(x) for x in xs], stroke=NAVY, sw=0.8)
    s.text(ch.X(6), ch.Y(1.2), "y = arctan x", size=6, italic=True, family="serif", weight=650)
    ch.labels("x", "", size=5.4)
    return s


# ------------------------------------------------------------------ 7.6 the great series race
def series_race() -> SVG:
    W, H = 174, 96
    s = SVG(W, H)

    def greg(x, n):
        return mpmath.fsum([(-1) ** k * x ** (2 * k + 1) / (2 * k + 1) for k in range(n)])
    N = 10
    series = {}
    series["Mādhava–Leibniz"] = [correct(4 * greg(mpmath.mpf(1), n)) for n in range(1, N + 1)]
    nil, t = [], mpmath.mpf(3)
    for k in range(1, N + 1):
        a = 2 * k
        t += (-1) ** (k + 1) * mpmath.mpf(4) / (a * (a + 1) * (a + 2))
        nil.append(correct(t))
    series["Nīlakaṇṭha"] = nil
    series["Machin"] = [correct(4 * (4 * greg(mpmath.mpf(1) / 5, n) - greg(mpmath.mpf(1) / 239, n))) for n in range(1, N + 1)]
    ram = []
    for n in range(1, N + 1):
        tt = mpmath.fsum([mpmath.factorial(4 * k) * (1103 + 26390 * k) / (mpmath.factorial(k) ** 4 * mpmath.mpf(396) ** (4 * k)) for k in range(n)])
        ram.append(correct(9801 / (2 * mpmath.sqrt(2) * tt)))
    series["Ramanujan"] = ram
    ch_ = []
    for n in range(1, N + 1):
        tt = mpmath.fsum([(-1) ** k * mpmath.factorial(6 * k) * (13591409 + 545140134 * k)
                          / (mpmath.factorial(3 * k) * mpmath.factorial(k) ** 3 * mpmath.mpf(640320) ** (3 * k + mpmath.mpf(3) / 2)) for k in range(n)])
        ch_.append(correct(1 / (12 * tt)))
    series["Chudnovsky"] = ch_
    a, b, tq, p = mpmath.mpf(1), 1 / mpmath.sqrt(2), mpmath.mpf(1) / 4, mpmath.mpf(1)
    agm = []
    for i in range(1, 6):
        an = (a + b) / 2; b = mpmath.sqrt(a * b); tq = tq - p * (a - an) ** 2; a = an; p *= 2
        agm.append(correct((a + b) ** 2 / (4 * tq)))
    print("race:", series, "AGM", agm)
    ch = Chart(s, 14, 4, 128, 80, (0.6, 10.4), (0, 150))
    ch.grid(yticks=[0, 25, 50, 75, 100, 125, 150], xticks=list(range(1, 11)), yfmt=str, xfmt=str, size=5.6)
    ch.labels("terms (or steps)", "correct decimals", size=5.6)
    cols = {"Mādhava–Leibniz": INK3, "Nīlakaṇṭha": PART_COLOURS[1], "Machin": PART_COLOURS[3], "Ramanujan": PART_COLOURS[4],
            "Chudnovsky": NAVY}
    for name, vals in series.items():
        xs = list(range(1, N + 1))
        ch.line(xs, vals, stroke=cols[name], sw=0.8)
        for x, v in zip(xs, vals):
            s.dot(ch.X(x), ch.Y(v), 0.7, fill=cols[name])
    xs = [i for i, v in enumerate(agm, start=1) if v <= 150]
    ch.line(xs, [agm[i - 1] for i in xs], stroke=ACCENT, sw=1.0)
    for x in xs:
        s.dot(ch.X(x), ch.Y(agm[x - 1]), 0.9, fill=ACCENT)
    s.arrow(ch.X(5), ch.Y(agm[4]), ch.X(5.3), ch.Y(150) + 1, stroke=ACCENT, sw=0.6)
    s.text(ch.X(5.35), ch.Y(146), "step 6: 170", size=5.2, weight=750, fill=ACCENT_DEEP, family="tight")
    # legend
    lx, ly = 146, 10
    items = [("AGM (steps)", ACCENT, f"{agm[4]:,} after 5"), ("Chudnovsky", NAVY, f"{ch_[-1]} after 10"), ("Ramanujan", PART_COLOURS[4], f"{ram[-1]} after 10"),
             ("Machin", PART_COLOURS[3], f"{series['Machin'][-1]} after 10"), ("Nīlakaṇṭha", PART_COLOURS[1], f"{nil[-1]} after 10"),
             ("Mādhava–Leibniz", INK3, f"{series['Mādhava–Leibniz'][-1]} after 10")]
    for i, (name, col, note) in enumerate(items):
        y = ly + i * 11
        s.rect(lx, y - 2.6, 3, 3, fill=col)
        s.text(lx + 4.4, y, name, size=5.8, weight=750, family="tight")
        s.text(lx + 4.4, y + 3.2, note, size=4.8, fill=INK2, family="tight")
    return s


# ------------------------------------------------------------------ 7.7 a Galton board with 1,000 balls (simulated)
def galton() -> SVG:
    W, H = 86, 84
    s = SVG(W, H)
    rows = 12
    cx, top, dx, dy = 43, 6, 5.4, 3.1
    for r in range(rows):
        for k in range(r + 1):
            x = cx + (k - r / 2) * dx
            s.circle(x, top + r * dy, 0.55, fill=INK2, stroke="none")
    rng = random.Random(314159)
    counts = [0] * (rows + 1)
    for _ in range(1000):
        counts[sum(rng.random() < 0.5 for _ in range(rows))] += 1
    base = 80
    maxc = max(counts)
    hmax = 34
    for k, c in enumerate(counts):
        x = cx + (k - rows / 2) * dx
        h = c / maxc * hmax
        s.rect(x - dx / 2 + 0.4, base - h, dx - 0.8, h, fill=ACCENT, opacity=0.85)
        if c:
            s.text(x, base - h - 1, str(c), size=4, anchor="middle", fill=INK2, family="tight")
    # the matching bell curve
    mu, sd = rows / 2, math.sqrt(rows) / 2
    xs = [i / 20 for i in range(0, rows * 20 + 1)]
    s.poly([(cx + (x - rows / 2) * dx, base - 1000 / (sd * math.sqrt(2 * math.pi)) * math.exp(-((x - mu) ** 2) / (2 * sd * sd)) / maxc * hmax) for x in xs],
           closed=False, stroke=NAVY, sw=0.6)
    s.line(cx - (rows / 2 + 0.6) * dx, base, cx + (rows / 2 + 0.6) * dx, base, stroke=INK, sw=0.4)
    print("galton counts", counts)
    return s


# ------------------------------------------------------------------ 7.7 the standard bell curve
def bell() -> SVG:
    W, H = 86, 52
    s = SVG(W, H)
    ch = Chart(s, 6, 6, 76, 36, (-3.6, 3.6), (0, 0.45))
    phi = lambda x: math.exp(-x * x / 2) / math.sqrt(2 * math.pi)
    for k, op in ((2, 0.18), (1, 0.38)):
        xs = [-k + i * 2 * k / 100 for i in range(101)]
        s.poly([(ch.X(-k), ch.Y(0))] + [(ch.X(x), ch.Y(phi(x))) for x in xs] + [(ch.X(k), ch.Y(0))], fill=ACCENT, stroke="none", opacity=op)
    xs = [-3.6 + i * 7.2 / 300 for i in range(301)]
    ch.line(xs, [phi(x) for x in xs], stroke=INK, sw=0.7)
    s.line(ch.X(-3.6), ch.Y(0), ch.X(3.6), ch.Y(0), stroke=INK, sw=0.35)
    for k in (-3, -2, -1, 0, 1, 2, 3):
        s.line(ch.X(k), ch.Y(0), ch.X(k), ch.Y(0) + 1, stroke=INK, sw=0.3)
        s.text(ch.X(k), ch.Y(0) + 4.4, (f"{k:+d}σ" if k else "μ").replace("+", "+"), size=5.4, anchor="middle", family="tight", weight=650)
    s.text(ch.X(0), ch.Y(0.2), "68%", size=6.4, anchor="middle", weight=800, fill="#ffffff", family="tight")
    s.text(ch.X(1.55), ch.Y(0.045), "95%", size=5.4, anchor="middle", weight=800, fill=ACCENT_DEEP, family="tight")
    s.line(ch.X(0), ch.Y(phi(0)), ch.X(1.2), ch.Y(phi(0)) - 1.6, stroke=INK2, sw=0.3)
    s.text(ch.X(1.25), ch.Y(phi(0)) - 1.2, "peak height 1⁄√(2π) = 0.3989", size=5.4, weight=750, fill=ACCENT_DEEP, family="tight")
    return s


# ------------------------------------------------------------------ 7.7 the round 2-D bell cut into rings
def bell_rings() -> SVG:
    W, H = 86, 52
    s = SVG(W, H)
    cx, cy = 28, 26
    for k in range(12, 0, -1):
        r = k * 1.9
        g = math.exp(-((k / 5) ** 2))
        s.circle(cx, cy, r, fill=ACCENT, stroke=PAPER, sw=0.2, opacity=0.08 + 0.6 * g)
    r0 = 6 * 1.9
    s.circle(cx, cy, r0, stroke=NAVY, sw=0.9)
    s.dot(cx, cy, 0.7, fill=INK)
    s.line(cx, cy, cx + r0, cy, stroke=NAVY, sw=0.4)
    s.text(cx + r0 / 2, cy - 1.2, "r", size=6.2, anchor="middle", italic=True, family="serif", weight=700, fill=NAVY)
    s.text(56, 16, "seen from above,", size=5.6, weight=700, family="tight")
    s.text(56, 20.6, "the 2-D bell is round:", size=5.6, weight=700, family="tight")
    s.text(56, 27, "each ring of radius r", size=5.4, fill=INK2, family="tight")
    s.text(56, 31.4, "has length 2πr", size=5.6, weight=800, fill=NAVY, family="tight")
    s.text(56, 37.6, "and that is where", size=5.4, fill=INK2, family="tight")
    s.text(56, 42, "the π comes from", size=5.4, fill=INK2, family="tight")
    return s


# ------------------------------------------------------------------ 7.8 ln n! as a staircase under ln x
def stirling_stairs() -> SVG:
    W, H = 86, 50
    s = SVG(W, H)
    ch = Chart(s, 10, 4, 72, 36, (0, 11), (0, 2.5))
    ch.grid(yticks=[0, 1, 2], xticks=list(range(1, 11)), yfmt=str, xfmt=str, size=5.2)
    for k in range(2, 11):
        y = math.log(k)
        s.rect(ch.X(k - 1), ch.Y(y), ch.X(k) - ch.X(k - 1), ch.Y(0) - ch.Y(y), fill=ACCENT, stroke=PAPER, sw=0.2, opacity=0.65)
    xs = [1 + i / 40 for i in range(0, 401)]
    ch.line(xs, [math.log(x) for x in xs], stroke=NAVY, sw=0.8)
    s.text(ch.X(3.2), ch.Y(1.55), "y = ln x", size=6, italic=True, family="serif", weight=700, fill=NAVY)
    s.text(ch.X(7.6), ch.Y(0.6), "area = ln 10!", size=5.6, anchor="middle", weight=800, fill="#ffffff", family="tight")
    ch.labels("k", "", size=5.2)
    return s


# ------------------------------------------------------------------ 7.7 bell curves of different widths
def bell_sigmas() -> SVG:
    W, H = 86, 50
    s = SVG(W, H)
    ch = Chart(s, 10, 6, 72, 34, (-5, 5), (0, 0.85))
    ch.grid(yticks=[0, 0.2, 0.4, 0.6, 0.8], xticks=[-4, -2, 0, 2, 4], yfmt=lambda v: f"{v:g}", xfmt=str, size=5.2)
    for sd, col in ((0.5, ACCENT), (1, NAVY), (2, INK3)):
        xs = [-5 + i / 30 for i in range(301)]
        ch.line(xs, [math.exp(-x * x / (2 * sd * sd)) / (sd * math.sqrt(2 * math.pi)) for x in xs], stroke=col, sw=0.8)
        pk = 1 / (sd * math.sqrt(2 * math.pi))
        s.text(ch.X({0.5: 0.35, 1: 1.0, 2: 1.9}[sd]), ch.Y(pk) - 0.8, f"σ = {sd:g}: peak {pk:.3f}", size=5, weight=750, fill=col, family="tight")
    return s


# ------------------------------------------------------------------ 7.8 factorials of fractions: Euler's gamma function
def gamma_curve() -> SVG:
    W, H = 86, 52
    s = SVG(W, H)
    ch = Chart(s, 11, 4, 70, 38, (0, 4.2), (0, 25))
    ch.grid(yticks=[0, 5, 10, 15, 20, 25], xticks=[0, 1, 2, 3, 4], yfmt=str, xfmt=str, size=5.2)
    xs = [i / 100 for i in range(0, 421) if math.gamma(i / 100 + 1) <= 25.5]
    ch.line(xs, [math.gamma(x + 1) for x in xs], stroke=NAVY, sw=0.8)
    for n in range(0, 5):
        s.dot(ch.X(n), ch.Y(math.factorial(n)), 1.0, fill=INK)
        s.text(ch.X(n) - 1.2, ch.Y(math.factorial(n)) - 1.6, f"{n}! = {math.factorial(n)}", size=4.8, anchor="end" if n == 4 else "middle",
               weight=700, family="tight", fill=INK2)
    s.dot(ch.X(0.5), ch.Y(math.gamma(1.5)), 1.2, fill=ACCENT)
    s.line(ch.X(0.5), ch.Y(math.gamma(1.5)), ch.X(1.3), ch.Y(6), stroke=ACCENT, sw=0.3)
    s.text(ch.X(1.32), ch.Y(6.4), "(½)! = √π⁄2 = 0.886", size=5.6, weight=800, fill=ACCENT_DEEP, family="tight")
    ch.labels("x", "x!", size=5.2)
    return s


if __name__ == "__main__":
    riemann_panels().save("p7-riemann.svg")
    arctan_curve().save("p7-arctan.svg")
    series_race().save("p7-race.svg")
    galton().save("p7-galton.svg")
    bell().save("p7-bell.svg")
    bell_rings().save("p7-bell-rings.svg")
    stirling_stairs().save("p7-stirling.svg")
    bell_sigmas().save("p7-bell-sigmas.svg")
    gamma_curve().save("p7-gamma.svg")
