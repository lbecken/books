"""Diagrams for Part 7, spreads 7.13-7.18: normality, Niven, Buffon, surprises, fake proofs and tau."""
import math
import random
from collections import Counter
from pathlib import Path

import mpmath
import numpy as np
from PIL import Image

from lib import (ACCENT, ACCENT_DEEP, INK, INK2, INK3, NAVY, PAPER, PART_COLOURS, RULE, TINT, TINT2,
                 SVG, Chart, f)

ROOT = Path(__file__).resolve().parents[2]
DIGITS = (ROOT / "src" / "data" / "pi-digits.txt").read_text().strip()


def million_decimals() -> str:
    mpmath.mp.dps = 1_000_020
    s = mpmath.nstr(mpmath.pi, 1_000_010, strip_zeros=False)[2:1_000_002]
    assert s[:len(DIGITS)] == DIGITS[:len(s)], "million decimals disagree with the verified file"
    mpmath.mp.dps = 30
    return s


# ------------------------------------------------------------------ 7.13 digit counts in the first million decimals
def digit_million(dec: str) -> SVG:
    W, H = 86, 56
    s = SVG(W, H)
    c = Counter(dec)
    ch = Chart(s, 15, 6, 67, 38, (-0.6, 9.6), (99000, 101000))
    ch.grid(yticks=[99000, 99500, 100000, 100500, 101000], xticks=[], yfmt=lambda v: f"{v:,.0f}", size=5)
    for d in range(10):
        v = c[str(d)]
        y0, y1 = ch.Y(min(v, 100000)), ch.Y(max(v, 100000))
        s.rect(ch.X(d) - 2.4, ch.Y(v), 4.8, ch.Y(99000) - ch.Y(v), fill=NAVY, opacity=0.8)
        s.text(ch.X(d), ch.Y(99000) + 4.4, str(d), size=6.2, anchor="middle", weight=800, family="tight")
        s.text(ch.X(d), ch.Y(v) - 1.2, f"{v - 100000:+,}".replace("-", "−"), size=5, anchor="middle", fill=INK2, family="tight")
    ch.hline(100000, stroke=ACCENT, sw=0.5, dash="1.2 0.8")
    s.text(15, H - 0.6, "Note: the scale starts at 99,000, not 0", size=4.8, fill=ACCENT_DEEP, weight=750, family="tight")
    return s


# ------------------------------------------------------------------ 7.13 the six nines at decimal 762
def feynman_strip() -> SVG:
    W, H = 174, 24
    s = SVG(W, H)
    start = 745
    seg = DIGITS[start - 1:start - 1 + 36]
    cw = 4.6
    x0 = 4
    for i, ch in enumerate(seg):
        pos = start + i
        hot = 762 <= pos <= 767
        x = x0 + i * cw
        if hot:
            s.rect(x - 0.3, 3, cw - 0.4, 12, fill=ACCENT, rx=0.8)
        s.text(x + cw / 2 - 0.5, 12.4, ch, size=11, anchor="middle", family="mono", weight=800 if hot else 500,
               fill="#ffffff" if hot else INK)
        if pos in (750, 762, 767, 775):
            s.text(x + cw / 2 - 0.5, 20.6, f"{pos}", size=4.8, anchor="middle", fill=INK2, family="tight")
    return s


# ------------------------------------------------------------------ 7.13 is your birthday in pi?
def birthday_curve() -> SVG:
    W, H = 86, 50
    s = SVG(W, H)
    ch = Chart(s, 11, 4, 70, 36, (0, 3_000_000), (0, 100))
    ch.grid(yticks=[0, 25, 50, 75, 100], xticks=[0, 1_000_000, 2_000_000, 3_000_000], yfmt=lambda v: f"{v:g}%",
            xfmt=lambda v: f"{v / 1e6:g} million", size=5)
    xs = [i * 30000 for i in range(101)]
    ch.line(xs, [100 * (1 - math.exp(-x / 1e6)) for x in xs], stroke=NAVY, sw=0.8)
    for n, v in ((100_000, 9.64), (500_000, 39.3), (1_000_000, 62.9)):          # counted (research 03 §N5)
        s.dot(ch.X(n), ch.Y(v), 1.1, fill=ACCENT)
    s.text(ch.X(1_050_000), ch.Y(62.9) + 4.6, "63% of birthdays (DDMMYY)", size=5.2, weight=750, fill=ACCENT_DEEP, family="tight")
    s.text(ch.X(1_050_000), ch.Y(62.9) + 8.4, "in the first million", size=5.2, weight=750, fill=ACCENT_DEEP, family="tight")
    ch.labels("decimals searched", "chance a 6-digit string appears", size=5)
    return s


# ------------------------------------------------------------------ 7.14 Niven's function shrinks as n grows
def niven_curves() -> SVG:
    W, H = 86, 50
    s = SVG(W, H)
    ch = Chart(s, 11, 4, 70, 36, (0, math.pi), (0, 2.8))
    ch.grid(yticks=[0, 1, 2], xticks=[0, math.pi / 2, math.pi], yfmt=lambda v: f"{v:g}",
            xfmt=lambda v: {0: "0", 2: "π⁄2", 3: "π"}[int(round(v))], size=5.2)
    xs = [math.pi * i / 300 for i in range(301)]
    for n, col in ((1, INK3), (3, NAVY), (5, PART_COLOURS[3]), (10, ACCENT)):
        ys = [x ** n * (math.pi - x) ** n / math.factorial(n) * math.sin(x) for x in xs]
        ch.line(xs, ys, stroke=col, sw=0.8)
        k = max(range(len(ys)), key=lambda i: ys[i])
        if n == 1:                                              # beside the curve: its peak is under the n = 3 label
            s.text(ch.X(0.72), ch.Y(1.3), "n = 1", size=5.2, anchor="end", weight=750, fill=INK2, family="tight")
            continue
        s.text(ch.X(xs[k]) + 1, ch.Y(ys[k]) - 1.4, f"n = {n}", size=5.2, weight=750, fill=col, family="tight")
    ch.labels("x", "f(x) sin x", size=5.2)
    return s


# ------------------------------------------------------------------ 7.15 Buffon's needles on floorboards (simulated)
def buffon_floor() -> SVG:
    W, H = 86, 66
    s = SVG(W, H)
    d = 10.0           # line spacing (mm); needle length = d
    l = d
    top, bottom = 4, 62
    ys = [top + k * d for k in range(int((bottom - top) / d) + 1)]
    for y in ys:
        s.line(2, y, 84, y, stroke=INK2, sw=0.4)
    rng = random.Random(1)
    n, hits = 100, 0
    for _ in range(n):
        cx = rng.uniform(8, 78)
        cy = rng.uniform(ys[0], ys[-1])
        th = rng.uniform(0, math.pi)
        dx, dy = l / 2 * math.cos(th), l / 2 * math.sin(th)
        y1, y2 = cy - dy, cy + dy
        cross = any(min(y1, y2) <= y <= max(y1, y2) for y in ys)
        hits += cross
        s.line(cx - dx, y1, cx + dx, y2, stroke=ACCENT if cross else INK3, sw=0.45 if cross else 0.35)
    print("buffon:", hits, "of", n, "estimate", 2 * n / hits if hits else None)
    s.text(2, H - 0.6, f"{hits} of {n} needles cross a line: π ≈ 2 × {n} ÷ {hits} = {2 * n / hits:.2f}", size=5.2, weight=750,
           fill=ACCENT_DEEP, family="tight")
    return s


# ------------------------------------------------------------------ 7.15 darts in a quarter circle (simulated)
def darts() -> SVG:
    W, H = 86, 66
    s = SVG(W, H)
    u = 56
    ox, oy = 4, 60
    s.rect(ox, oy - u, u, u, stroke=INK, sw=0.4)
    s.path(f"M{ox} {oy - u} A{u} {u} 0 0 1 {ox + u} {oy}", stroke=NAVY, sw=0.6)
    rng = random.Random(314159)
    n, inside = 1000, 0
    for _ in range(n):
        x, y = rng.random(), rng.random()
        ins = x * x + y * y <= 1
        inside += ins
        s.circle(ox + x * u, oy - y * u, 0.42, fill=ACCENT if ins else INK3, stroke="none")
    est = 4 * inside / n
    s.text(ox + u + 2.4, 16, f"{inside}", size=9, weight=800, fill=ACCENT_DEEP, family="tight")
    s.text(ox + u + 2.4, 21, "of 1,000", size=5.2, fill=INK2, family="tight")
    s.text(ox + u + 2.4, 25, "inside", size=5.2, fill=INK2, family="tight")
    s.text(ox + u + 2.4, 36, f"π ≈ 4 × {inside}", size=5.2, weight=700, family="tight")
    s.text(ox + u + 2.4, 40.5, f"÷ 1,000", size=5.2, weight=700, family="tight")
    s.text(ox + u + 2.4, 46, f"= {est:.3f}", size=7, weight=800, fill=ACCENT_DEEP, family="tight")
    print("darts", inside, est)
    return s


# ------------------------------------------------------------------ 7.15 error against number of throws
def mc_error() -> SVG:
    W, H = 86, 50
    s = SVG(W, H)
    ch = Chart(s, 13, 4, 68, 36, (2, 6), (-3.5, 0))
    ch.grid(yticks=[-3, -2, -1, 0], xticks=[2, 3, 4, 5, 6], yfmt=lambda v: {0: "1", -1: "0.1", -2: "0.01", -3: "0.001"}[int(v)],
            xfmt=lambda v: f"10{'⁰¹²³⁴⁵⁶⁷⁸⁹'[int(v)]}", size=5.2)
    xs = [2 + i * 0.05 for i in range(81)]
    ch.line(xs, [math.log10(1.6422) - 0.5 * x for x in xs], stroke=ACCENT, sw=0.7)
    pts = [(2, 0.176), (3, 0.0496), (4, 0.0167), (5, 0.00544), (6, 0.00170)]          # 200 runs each (research 03 §N8)
    for x, e in pts:
        s.dot(ch.X(x), ch.Y(math.log10(e)), 1.1, fill=NAVY)
    s.text(ch.X(4.2), ch.Y(-1.4), "100× the throws,", size=5.2, weight=750, fill=ACCENT_DEEP, family="tight")
    s.text(ch.X(4.2), ch.Y(-1.4) + 3.6, "10× smaller error", size=5.2, weight=750, fill=ACCENT_DEEP, family="tight")
    ch.labels("darts thrown", "typical error", size=5.2)
    return s


# ------------------------------------------------------------------ 7.16 the Mandelbrot set (rendered for the book)
def mandelbrot_png():
    out = ROOT / "assets" / "images" / "mandelbrot-render.png"
    W, H = 2400, 1600
    xs = np.linspace(-2.25, 0.75, W)
    ys = np.linspace(-1.0, 1.0, H)
    c = xs[None, :] + 1j * ys[:, None]
    z = np.zeros_like(c)
    n = np.zeros(c.shape, dtype=np.int32)
    alive = np.ones(c.shape, dtype=bool)
    for k in range(400):
        z[alive] = z[alive] ** 2 + c[alive]
        esc = alive & (np.abs(z) > 2)
        n[esc] = k
        alive &= ~esc
    img = np.full((H, W, 3), 251, dtype=np.uint8)
    t = np.clip(np.log1p(n) / np.log(400), 0, 1)
    # paper to vermilion to deep ink, inside black
    cols = np.array([[251, 248, 242], [240, 170, 120], [196, 80, 26], [40, 30, 40]], dtype=float)
    seg = np.clip((t * 3), 0, 2.999)
    i0 = seg.astype(int)
    fr = (seg - i0)[..., None]
    rgb = cols[i0] * (1 - fr) + cols[i0 + 1] * fr
    img[:] = rgb.astype(np.uint8)
    img[alive] = [24, 35, 61]
    Image.fromarray(img).save(out, optimize=True)
    print("mandelbrot written", out)


def mandelbrot_counts():
    mpmath.mp.dps = 40
    rows = []
    for k in range(1, 6):
        eps = mpmath.mpf(10) ** (-k)
        c = mpmath.mpc(-0.75, eps)
        z = mpmath.mpc(0)
        n = 0
        while abs(z) <= 2:
            z = z * z + c
            n += 1
        rows.append((k, n))
    print("mandelbrot neck counts:", rows)
    return rows


# ------------------------------------------------------------------ 7.16 colliding blocks and their circle
def blocks() -> SVG:
    W, H = 174, 64
    s = SVG(W, H)
    # left: the set-up
    s.rect(4, 8, 2, 44, fill=INK)
    s.line(4, 52, 80, 52, stroke=INK, sw=0.5)
    s.rect(22, 44, 8, 8, fill=NAVY)
    s.text(26, 41.6, "1 kg", size=5.6, anchor="middle", weight=750, family="tight")
    s.rect(46, 30, 22, 22, fill=ACCENT)
    s.text(57, 43, "100 kg", size=6, anchor="middle", weight=800, fill="#ffffff", family="tight")
    s.arrow(66, 26, 52, 26, stroke=INK, sw=0.5)
    s.text(4, 60, "count the clacks: 31", size=6.2, weight=800, fill=ACCENT_DEEP, family="tight")
    # right: phase-space circle with the zig-zag for M/m = 100
    cx, cy, R = 130, 31, 27
    s.circle(cx, cy, R, stroke=INK3, sw=0.4)
    s.line(cx - R - 3, cy, cx + R + 3, cy, stroke=INK3, sw=0.3)
    s.line(cx, cy - R - 3, cx, cy + R + 3, stroke=INK3, sw=0.3)
    m, M = 1.0, 100.0
    v1, v2 = 0.0, -1.0
    E = 0.5 * M * v2 * v2
    scale = R / math.sqrt(2 * E)
    P = lambda a, b: (cx + math.sqrt(m) * a * scale, cy - math.sqrt(M) * b * scale)
    pts = [P(v1, v2)]
    count = 0
    while True:
        if v2 < v1:                      # big block catches small one: block-block collision
            n1 = ((m - M) * v1 + 2 * M * v2) / (m + M)
            n2 = ((M - m) * v2 + 2 * m * v1) / (m + M)
            v1, v2 = n1, n2
        elif v1 < 0:                     # small block hits the wall
            v1 = -v1
        else:
            break
        count += 1
        pts.append(P(v1, v2))
    s.poly(pts, closed=False, stroke=ACCENT, sw=0.35)
    s.text(cx + R + 2, cy - R + 2, f"{count} collisions", size=5.8, weight=800, fill=ACCENT_DEEP, family="tight")
    s.text(cx, H - 0.6, "speeds, rescaled: energy keeps the point on a circle", size=5, anchor="middle", fill=INK2, family="tight")
    print("blocks M/m=100:", count)
    return s


def block_counts():
    out = []
    from fractions import Fraction as Fr
    for k in range(0, 4):
        m, M = Fr(1), Fr(100) ** k
        v1, v2 = Fr(0), Fr(-1)
        c = 0
        while True:
            if v2 < v1:
                v1, v2 = ((m - M) * v1 + 2 * M * v2) / (m + M), ((M - m) * v2 + 2 * m * v1) / (m + M)
            elif v1 < 0:
                v1 = -v1
            else:
                break
            c += 1
        out.append((k, c))
    print("block counts (exact):", out)
    return out


# ------------------------------------------------------------------ 7.16 Wallis inside the hydrogen atom
def hydrogen_ratio() -> SVG:
    W, H = 86, 46
    s = SVG(W, H)
    ch = Chart(s, 11, 4, 70, 32, (-0.5, 10.5), (0.8, 1.0))
    ch.grid(yticks=[0.8, 0.85, 0.9, 0.95, 1.0], xticks=list(range(0, 11)), yfmt=lambda v: f"{v:.2f}", xfmt=str, size=5)
    vals = []
    for l in range(0, 11):
        r = math.gamma(l + 2) ** 2 / ((l + 1.5) * math.gamma(l + 1.5) ** 2)
        vals.append(r)
        s.dot(ch.X(l), ch.Y(r), 1.0, fill=ACCENT)
    ch.line(list(range(0, 11)), vals, stroke=ACCENT, sw=0.5)
    ch.labels("angular momentum l", "estimate ÷ exact", size=5)
    print("hydrogen ratios", [round(v, 4) for v in vals[:6]])
    return s


# ------------------------------------------------------------------ 7.18 the "pi = 4" staircase
def staircase() -> SVG:
    W, H = 174, 52
    s = SVG(W, H)
    for p, N in enumerate((0, 2, 4, 16)):
        size = 36
        ox, oy = 6 + p * 42, 6
        cx, cy, r = ox + size / 2, oy + size / 2, size / 2
        s.circle(cx, cy, r, stroke=NAVY, sw=0.5)
        if N == 0:
            s.rect(ox, oy, size, size, stroke=ACCENT, sw=0.7)
        else:
            path = []
            for q in range(4):
                for k in range(N + 1):
                    a = q * math.pi / 2 + k * (math.pi / 2) / N
                    path.append((math.cos(a), math.sin(a)))
            pts = []
            for i in range(len(path)):
                x1, y1 = path[i]
                x2, y2 = path[(i + 1) % len(path)]
                q = int(i // (N + 1))
                corner = (x1, y2) if (x1 * y1 > 0) == (q % 2 == 0) else (x2, y1)
                corner = (x2, y1) if abs(x2) > abs(x1) else (x1, y2)
                pts += [(cx + x1 * r, cy - y1 * r), (cx + corner[0] * r, cy - corner[1] * r)]
            s.poly(pts, stroke=ACCENT, sw=0.6)
        s.text(cx, oy + size + 6, "perimeter 4" if N == 0 else f"{N} steps a quarter: still 4", size=5.4, anchor="middle", weight=750,
               fill=ACCENT_DEEP, family="tight")
    s.text(174, 4, "circle: π = 3.14…", size=5.6, anchor="end", weight=800, fill=NAVY, family="tight")
    return s


# ------------------------------------------------------------------ 7.18 the "pi = 2" semicircles
def semicircles() -> SVG:
    W, H = 86, 77
    s = SVG(W, H)
    L = 56
    x0 = 16
    y = 4
    for n in (1, 2, 4, 8):
        r = L / (2 * n)
        y += r + 1
        s.line(x0, y, x0 + L, y, stroke=INK3, sw=0.3)
        d = ""
        for k in range(n):
            a_ = x0 + 2 * r * k
            d += f"M{f(a_)} {f(y)} A{f(r)} {f(r)} 0 0 1 {f(a_ + 2 * r)} {f(y)} "
        s.path(d, stroke=ACCENT, sw=0.6)
        s.text(x0 - 1.4, y + 0.4, f"{n}", size=5.4, anchor="end", weight=750, family="tight", fill=INK2)
        y += 3
    s.text(x0 + L / 2, H - 1, "the bumps always add up to π⁄2 × the line", size=5, anchor="middle", fill=INK2, family="tight")
    return s


# ------------------------------------------------------------------ 7.18 one step of the staircase, magnified
def one_step() -> SVG:
    W, H = 86, 44
    s = SVG(W, H)
    ax, ay, bx, by = 14, 38, 50, 6
    s.line(ax, ay, bx, by, stroke=NAVY, sw=0.9)
    s.path(f"M{ax} {ay} L{bx} {ay} L{bx} {by}", stroke=ACCENT, sw=0.9)
    s.text((ax + bx) / 2, ay + 4.6, "1", size=6.4, anchor="middle", weight=750, family="serif", fill=ACCENT_DEEP)
    s.text(bx + 2.4, (ay + by) / 2, "1", size=6.4, weight=750, family="serif", fill=ACCENT_DEEP)
    s.text((ax + bx) / 2 - 4, (ay + by) / 2 - 2, "√2", size=6.8, anchor="end", weight=800, family="serif", fill=NAVY)
    s.text(58, 14, "where the circle runs at 45°:", size=5.2, weight=700, family="tight")
    s.text(58, 20, "staircase 2", size=5.6, weight=800, fill=ACCENT_DEEP, family="tight")
    s.text(58, 25.4, "straight path √2 = 1.414", size=5.6, weight=800, fill=NAVY, family="tight")
    s.text(58, 31, "however small the step", size=5.2, fill=INK2, family="tight")
    return s


if __name__ == "__main__":
    dec = million_decimals()
    digit_million(dec).save("p7-digits-million.svg")
    feynman_strip().save("p7-feynman.svg")
    birthday_curve().save("p7-birthday.svg")
    niven_curves().save("p7-niven.svg")
    buffon_floor().save("p7-buffon.svg")
    darts().save("p7-darts.svg")
    mc_error().save("p7-mc-error.svg")
    mandelbrot_png()
    mandelbrot_counts()
    blocks().save("p7-blocks.svg")
    block_counts()
    hydrogen_ratio().save("p7-hydrogen.svg")
    staircase().save("p7-staircase.svg")
    semicircles().save("p7-semicircles.svg")
    one_step().save("p7-one-step.svg")
