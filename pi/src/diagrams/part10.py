"""Diagrams for Part 10 (the Pi Day toolkit). Every random figure uses a fixed seed and reports its own result."""
import math
import random
from pathlib import Path

from lib import (ACCENT, ACCENT_DEEP, INK, INK2, INK3, NAVY, PAPER, PART_COLOURS, RULE, TINT, TINT2,
                 SVG, Chart, f)

DIGITS = (Path(__file__).resolve().parents[1] / "data" / "pi-digits.txt").read_text().strip()
RESULTS = {}


# ------------------------------------------------------------------ opener: Buffon's needles on floorboards
def needles(n=1000, seed=3) -> SVG:
    W, H = 190, 226
    s = SVG(W, H)
    boards = 9
    d = H / boards                      # board width = needle length (l = d)
    tones = ["#E9DFC9", "#E3D7BE", "#EDE4D0"]
    for k in range(boards):
        s.rect(0, k * d, W, d, fill=tones[k % 3])
        s.line(0, k * d, W, k * d, stroke="#B9A57E", sw=0.35)
    s.line(0, H, W, H, stroke="#B9A57E", sw=0.35)
    rnd = random.Random(seed)
    cross = 0
    segs = []
    for _ in range(n):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        a = rnd.uniform(0, math.pi)
        dx, dy = d / 2 * math.cos(a), d / 2 * math.sin(a)
        y1, y2 = y - dy, y + dy
        hit = math.floor(y1 / d) != math.floor(y2 / d)
        cross += hit
        segs.append((x - dx, y1, x + dx, y2, hit))
    s.defs.append(f'<clipPath id="nclip"><rect x="0" y="0" width="{f(W)}" height="{f(H)}"/></clipPath>')
    s.add('<g clip-path="url(#nclip)">')
    for x1, y1, x2, y2, hit in segs:
        if not hit:
            s.line(x1, y1, x2, y2, stroke="#8C8577", sw=0.32, stroke_linecap="round")
    for x1, y1, x2, y2, hit in segs:
        if hit:
            s.line(x1, y1, x2, y2, stroke=ACCENT_DEEP, sw=0.42, stroke_linecap="round")
    s.add('</g>')
    RESULTS["needles"] = (n, cross, 2 * n / cross)
    return s


# ------------------------------------------------------------------ 10.1 a class's C-against-d graph (simulated data)
def c_vs_d(seed=7) -> SVG:
    W, H = 84, 64
    s = SVG(W, H)
    objs = [("2p", 2.59), ("bottle top", 3.0), ("tape", 4.8), ("tin", 7.4), ("mug", 8.4), ("roll", 11.0),
            ("plate", 26.0), ("bin", 30.0), ("cake tin", 20.0), ("bowl", 15.5)]
    rnd = random.Random(seed)
    pts = []
    for name, dtrue in objs:
        dm = dtrue + rnd.gauss(-0.05, 0.12)                 # diameters tend to be measured a little short
        cm = math.pi * dtrue * (1 + abs(rnd.gauss(0, 0.012))) + rnd.gauss(0.15, 0.2)   # string overlaps and stretches
        pts.append((round(dm, 1), round(cm, 1)))
    k = sum(x * y for x, y in pts) / sum(x * x for x, y in pts)
    RESULTS["c_vs_d"] = (pts, k)
    c = Chart(s, 10, 5, 70, 48, (0, 32), (0, 100))
    c.grid(yticks=(0, 25, 50, 75, 100), xticks=(0, 10, 20, 30), size=6)
    c.labels("diameter d (cm)", "circumference C (cm)", size=6)
    c.line([0, 32], [0, 32 * k], stroke=ACCENT, sw=0.5)
    c.dots([p[0] for p in pts], [p[1] for p in pts], r=0.9, fill=NAVY)
    s.text(c.X(17), c.Y(32 * k) + 3, f"gradient {k:.3f}", size=6.4, weight=750, fill=ACCENT_DEEP, family="tight")
    return s


# ------------------------------------------------------------------ 10.3 Monte Carlo: 1,000 random points
def mc_dots(n=1000, seed=2027) -> SVG:
    W = H = 62
    s = SVG(W, H)
    S = 56
    x0, y0 = 3, 3
    s.rect(x0, y0, S, S, fill=PAPER, stroke=INK, sw=0.3)
    s.path(f"M{f(x0)} {f(y0)} A{f(S)} {f(S)} 0 0 1 {f(x0 + S)} {f(y0 + S)}", stroke=INK, sw=0.35)
    rnd = random.Random(seed)
    inside = 0
    for _ in range(n):
        x, y = rnd.random(), rnd.random()
        ins = x * x + y * y < 1
        inside += ins
        s.circle(x0 + x * S, y0 + S - y * S, 0.42, fill=ACCENT if ins else INK3, stroke="none")
    RESULTS["mc"] = (n, inside, 4 * inside / n)
    return s


# ------------------------------------------------------------------ 10.5 the pi skyline: first 40 digits
def skyline(n=40) -> SVG:
    W, H = 174, 52
    s = SVG(W, H)
    digs = "3" + DIGITS[:n - 1]
    bw = W / n
    base = H - 6
    unit = 4.4
    s.rect(0, 0, W, base, fill="#1E2A44")
    rnd = random.Random(1)
    for k in range(60):
        s.circle(rnd.uniform(0, W), rnd.uniform(1, 12), rnd.uniform(0.15, 0.35), fill="#ffffff", stroke="none", opacity=0.8)
    for i, ch in enumerate(digs):
        d = int(ch)
        h = max(d, 0.35) * unit
        x = i * bw + 0.35
        s.rect(x, base - h, bw - 0.7, h, fill=PART_COLOURS[d])
        for r in range(int(h // 3.2)):
            for q in range(2):
                if (i + r + q) % 3:
                    s.rect(x + 0.9 + q * 1.8, base - h + 1.2 + r * 3.2, 0.9, 1.3, fill="#FFE9A8", opacity=0.85)
        s.text(x + (bw - 0.7) / 2, H - 1.6, ch, size=6, anchor="middle", family="mono", weight=700, fill=INK)
    return s


# ------------------------------------------------------------------ 10.4 the coin-rolling paradox
def coin_roll() -> SVG:
    W, H = 84, 74
    s = SVG(W, H)
    r = 9
    cx, cy = W / 2, H / 2 + 0.5
    s.circle(cx, cy, r, fill=TINT2, stroke=INK, sw=0.35)
    s.text(cx, cy + 1.6, "fixed", size=6, anchor="middle", fill=INK2, family="tight")
    for k, th in enumerate([0, 90, 180, 270]):
        a = math.radians(-90 + th)              # start on top, go clockwise
        px, py = cx + 2 * r * math.cos(a), cy + 2 * r * math.sin(a)
        s.circle(px, py, r, fill=PAPER if k else "#FFF7E0", stroke=INK, sw=0.35)
        # the mark: starts pointing up; after travelling th degrees round, the coin has turned 2*th
        m = math.radians(-90 + 2 * th)
        s.arrow(px, py, px + (r - 1.6) * math.cos(m), py + (r - 1.6) * math.sin(m), stroke=ACCENT_DEEP, sw=0.6, head=2)
        s.dot(px, py, 0.6, fill=INK)
        lab = ["start", "¼ of the way", "halfway", "¾ of the way"][k]
        ty = py - (r + 1.8) if k == 0 else py + r + 4.2
        s.text(px, ty, lab, size=5.8, anchor="middle", fill=INK2, family="tight", weight=650)
    s.path(f"M{f(cx + 2.95 * r * math.cos(math.radians(-70)))} {f(cy + 2.95 * r * math.sin(math.radians(-70)))} "
           f"A{f(2.95 * r)} {f(2.95 * r)} 0 0 1 {f(cx + 2.95 * r * math.cos(math.radians(-20)))} {f(cy + 2.95 * r * math.sin(math.radians(-20)))}",
           stroke=INK3, sw=0.4, stroke_dasharray="1 0.8")
    return s


# ------------------------------------------------------------------ 10.9 small puzzle figures
def pz_arbelos() -> SVG:
    W, H = 54, 30
    s = SVG(W, H)
    x0, y = 2, 27
    u = 5
    A, C, B = x0, x0 + 6 * u, x0 + 10 * u
    s.path(f"M{f(A)} {f(y)} A{f(5*u)} {f(5*u)} 0 0 1 {f(B)} {f(y)} A{f(2*u)} {f(2*u)} 0 0 0 {f(C)} {f(y)} A{f(3*u)} {f(3*u)} 0 0 0 {f(A)} {f(y)} Z",
           fill=TINT2, stroke=INK, sw=0.35)
    hcd = math.sqrt(24) * u
    s.line(C, y, C, y - hcd, stroke=ACCENT_DEEP, sw=0.45)
    for x, l in ((A, "A"), (C, "C"), (B, "B")):
        s.text(x, y + 2.8, l, size=6, anchor="middle", family="tight", weight=700)
    s.text(C + 1, y - hcd + 2.6, "D", size=6, family="tight", weight=700, fill=ACCENT_DEEP)
    return s


def pz_ring() -> SVG:
    W, H = 40, 32
    s = SVG(W, H)
    cx, cy, R, r = 20, 16, 14, 8.6
    s.circle(cx, cy, R, fill=TINT2, stroke=INK, sw=0.35)
    s.circle(cx, cy, r, fill=PAPER, stroke=INK, sw=0.35)
    hw = math.sqrt(R * R - r * r)
    s.line(cx - hw, cy - r, cx + hw, cy - r, stroke=ACCENT_DEEP, sw=0.55)
    s.text(cx, cy - r - 1.2, "10 cm", size=6, anchor="middle", family="tight", weight=700, fill=ACCENT_DEEP)
    return s


def pz_quarters() -> SVG:
    W = H = 34
    s = SVG(W, H)
    S = 30
    x0, y0 = 2, 2
    s.rect(x0, y0, S, S, fill=PAPER, stroke=INK, sw=0.35)
    # the middle region where all four quarter discs overlap
    import itertools
    pts = []
    corners = [(x0, y0), (x0 + S, y0), (x0 + S, y0 + S), (x0, y0 + S)]
    N = 180
    for i in range(N):
        t = 2 * math.pi * i / N
        # walk the boundary by ray casting from the centre
        cx, cy = x0 + S / 2, y0 + S / 2
        lo, hi = 0.0, S
        for _ in range(40):
            mid = (lo + hi) / 2
            px, py = cx + mid * math.cos(t), cy + mid * math.sin(t)
            if all(math.hypot(px - a, py - b) <= S for a, b in corners):
                lo = mid
            else:
                hi = mid
        pts.append((cx + lo * math.cos(t), cy + lo * math.sin(t)))
    s.poly(pts, fill=TINT2, stroke="none")
    for (a, b), st in zip(corners, [0, 90, 180, 270]):
        a0, a1 = math.radians(st), math.radians(st + 90)
        s.path(f"M{f(a + S * math.cos(a0))} {f(b + S * math.sin(a0))} A{f(S)} {f(S)} 0 0 1 {f(a + S * math.cos(a1))} {f(b + S * math.sin(a1))}",
               stroke=INK2, sw=0.3)
    s.poly(pts, fill="none", stroke=ACCENT_DEEP, sw=0.45)
    return s


def pz_goat() -> SVG:
    W, H = 44, 36
    s = SVG(W, H)
    cx, cy, R = 22, 23.5, 10
    r = 1.1587 * R
    px, py = cx, cy - R
    s.circle(cx, cy, R, fill="#E4EEDB", stroke=INK, sw=0.35)
    s.circle(px, py, r, fill="none", stroke=ACCENT_DEEP, sw=0.4, stroke_dasharray="1.2 0.8")
    s.line(px, py, px + r * math.cos(math.radians(60)), py + r * math.sin(math.radians(60)), stroke=ACCENT_DEEP, sw=0.4)
    s.dot(px, py, 0.9, fill=INK)
    s.text(px - 2, py - 1.4, "post", size=5.6, anchor="end", family="tight", fill=INK2, weight=650)
    return s


def pz_tube() -> SVG:
    W, H = 22, 40
    s = SVG(W, H)
    r = 5.6
    x0 = 11
    s.rect(x0 - r - 0.6, 2, 2 * r + 1.2, 6 * r + 1.2, fill="none", stroke=INK, sw=0.35, rx=1.2)
    for k in range(3):
        s.circle(x0, 2.6 + r + k * 2 * r, r, fill="#D9E36A", stroke=INK2, sw=0.3)
    return s


def pz_rope() -> SVG:
    W, H = 64, 30
    s = SVG(W, H)
    R, h = 40, 8
    cx, cy = W / 2, 21 + R
    a = math.radians(35)
    s.path(f"M{f(cx - R * math.sin(a))} {f(cy - R * math.cos(a))} A{f(R)} {f(R)} 0 0 1 {f(cx + R * math.sin(a))} {f(cy - R * math.cos(a))}",
           stroke=INK, sw=0.5)
    tp = (cx, cy - R - h)
    b = math.acos(R / (R + h))
    l = (cx - R * math.sin(b), cy - R * math.cos(b))
    r_ = (cx + R * math.sin(b), cy - R * math.cos(b))
    s.poly([l, tp, r_], closed=False, stroke=ACCENT_DEEP, sw=0.5)
    s.line(cx, cy - R, cx, tp[1], stroke=INK3, sw=0.3, stroke_dasharray="0.8 0.6")
    s.text(cx + 1.4, cy - R - h / 2 + 1, "h?", size=6.4, family="tight", weight=750, fill=ACCENT_DEEP)
    s.text(cx, H - 0.8, "the Earth (not to scale)", size=5.4, anchor="middle", family="tight", fill=INK2)
    return s


# ------------------------------------------------------------------ 10.2 the gap between Archimedes' perimeters
def arch_gap() -> SVG:
    W, H = 84, 56
    s = SVG(W, H)
    outer, inner, n = 2 * math.sqrt(3), 3.0, 6
    xs, ys = [], []
    for k in range(11):
        xs.append(k); ys.append(outer - inner)
        outer = 2 * outer * inner / (outer + inner); inner = math.sqrt(outer * inner); n *= 2
    c = Chart(s, 12, 5, 68, 38, (0, 10), (1e-7, 1), ylog=True)
    c.grid(yticks=(1, 1e-2, 1e-4, 1e-6), xticks=range(0, 11, 2),
           yfmt=lambda v: {1: "1", 1e-2: "0.01", 1e-4: "0.0001", 1e-6: "0.000001"}[v], size=5.8)
    c.labels("number of doublings from the hexagon", "outside minus inside perimeter", size=5.8)
    c.line(xs, ys, stroke=ACCENT, sw=0.6)
    c.dots(xs, ys, r=0.8, fill=NAVY)
    s.text(c.X(4.4), c.Y(ys[4]) - 2.2, "96 sides", size=5.8, weight=700, fill=ACCENT_DEEP, family="tight")
    s.text(c.X(10), c.Y(ys[10]) - 2.4, "6,144", size=5.8, weight=700, fill=ACCENT_DEEP, family="tight", anchor="end")
    return s


# ------------------------------------------------------------------ 10.4 T squared against L
def pendulum_graph() -> SVG:
    W, H = 84, 58
    s = SVG(W, H)
    g = 9.81
    Ls = [0.25, 0.5, 0.75, 1.0, 1.25, 1.5]
    T2 = [4 * math.pi ** 2 * L / g for L in Ls]
    c = Chart(s, 11, 6, 68, 40, (0, 1.6), (0, 7))
    c.grid(yticks=(0, 2, 4, 6), xticks=(0, 0.5, 1.0, 1.5), xfmt=lambda v: f"{v:.1f}", size=6)
    c.labels("length L (m)", "T² (s²)", size=6)
    c.line([0, 1.6], [0, 4 * math.pi ** 2 * 1.6 / g], stroke=ACCENT, sw=0.5)
    c.dots(Ls, T2, r=0.9, fill=NAVY)
    s.text(c.X(0.38), c.Y(4.9), "gradient 4π² ÷ g = 4.02", size=6.2, weight=750, fill=ACCENT_DEEP, family="tight")
    return s


# ------------------------------------------------------------------ 10.5 a pi walk and a 1/7 walk
def mix(c1, c2, t):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(a, b))


def two_walks() -> SVG:
    W, H = 104, 50
    s = SVG(W, H)

    def path(digs):
        x = y = 0.0
        pts = [(0.0, 0.0)]
        for ch in digs:
            a = math.radians(36 * int(ch))
            x += math.cos(a); y -= math.sin(a)
            pts.append((x, y))
        return pts

    def draw(pts, X0, Y0, w, h, chunk, label, end_label):
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        sc = min((w - 4) / (max(xs) - min(xs)), (h - 4) / (max(ys) - min(ys)))
        ox = X0 + (w - (max(xs) - min(xs)) * sc) / 2 - min(xs) * sc
        oy = Y0 + (h - (max(ys) - min(ys)) * sc) / 2 - min(ys) * sc
        n = len(pts) - 1
        for k in range(0, n, chunk):
            seg = pts[k:k + chunk + 1]
            col = mix("#C9A227", "#18233D", k / max(1, n - chunk))
            s.path("M" + " L".join(f"{f(ox + px * sc)} {f(oy + py * sc)}" for px, py in seg), stroke=col, sw=0.35)
        s.circle(ox, oy, 1.1, fill="#FFFDF9", stroke="#C9A227", sw=0.5)
        ex, ey = ox + pts[-1][0] * sc, oy + pts[-1][1] * sc
        s.circle(ex, ey, 1.1, fill="#18233D", stroke="#FFFDF9", sw=0.4)
        s.text(X0, Y0 + h + 4.4, label, size=6, weight=750, family="tight", fill=INK)
        s.text(X0, Y0 + h + 8, end_label, size=5.4, family="tight", fill=INK2)

    draw(path(DIGITS[:1000]), 0, 0, 56, 38, 100, "π: 1,000 steps", "wanders and never repeats")
    draw(path("142857" * 10), 64, 0, 40, 38, 6, "1⁄7: 60 steps", "repeats, and marches off in a line")
    return s


# ------------------------------------------------------------------ 10.8 correct decimals against work
def speed_chart() -> SVG:
    import mpmath as mp
    mp.mp.dps = 60
    PI = mp.pi

    def correct(x):
        d = abs(x - PI)
        return 0 if d == 0 else max(0, min(40, int(-mp.log10(d * 2))))

    W, H = 84, 60
    s = SVG(W, H)
    c = Chart(s, 10, 6, 70, 42, (1, 1e6), (0, 30), xlog=True)
    c.grid(yticks=(0, 10, 20, 30), xticks=(1, 10, 100, 1e3, 1e4, 1e5, 1e6),
           xfmt=lambda v: {1: "1", 10: "10", 100: "100", 1e3: "1,000", 1e4: "10⁴", 1e5: "10⁵", 1e6: "10⁶"}[v], size=5.8)
    c.labels("terms, points or doublings", "correct decimals", size=5.8)
    # Leibniz
    xs, ys, S, k = [], [], mp.mpf(0), 0
    for n in [1, 3, 10, 30, 100, 300, 1000, 3000, 10000, 30000, 100000, 300000, 1000000]:
        while k < n:
            S += mp.mpf((-1) ** k) / (2 * k + 1); k += 1
        xs.append(n); ys.append(correct(4 * S))
    c.line(xs, ys, stroke=PART_COLOURS[0], sw=0.6)
    # Monte Carlo: typical error 1.64 / sqrt(N)
    xs2 = [10 ** (i / 4) for i in range(0, 25)]
    ys2 = [max(0, float(-mp.log10(1.64 / mp.sqrt(x) * 2))) for x in xs2]
    c.line(xs2, ys2, stroke=PART_COLOURS[3], sw=0.6, stroke_dasharray="1.2 0.8")
    # Archimedes doublings
    o, i_, xs3, ys3 = 2 * mp.sqrt(3), mp.mpf(3), [], []
    for d in range(1, 31):
        o = 2 * o * i_ / (o + i_); i_ = mp.sqrt(o * i_)
        xs3.append(d); ys3.append(correct((o + 2 * i_) / 3 if False else i_))
    c.line(xs3, ys3, stroke=PART_COLOURS[2], sw=0.6)
    # Machin terms
    xs4, ys4 = [], []
    for n in range(1, 22):
        a5 = sum(mp.mpf((-1) ** k) / ((2 * k + 1) * mp.mpf(5) ** (2 * k + 1)) for k in range(n))
        a239 = sum(mp.mpf((-1) ** k) / ((2 * k + 1) * mp.mpf(239) ** (2 * k + 1)) for k in range(n))
        xs4.append(n); ys4.append(correct(16 * a5 - 4 * a239))
    c.line(xs4, ys4, stroke=ACCENT_DEEP, sw=0.7)
    for txt, x, y, col in (("Machin", 62, 27.5, ACCENT_DEEP), ("Archimedes", 170, 17.5, PART_COLOURS[2]),
                          ("Leibniz", 2e5, 6.4, PART_COLOURS[0]), ("random points", 6e2, 3.4, PART_COLOURS[3])):
        s.text(c.X(x), c.Y(y), txt, size=5.8, weight=750, fill=col, family="tight", anchor="middle")
    RESULTS["speed"] = (ys[-1], ys3[-1], ys4[-1])
    return s


# ------------------------------------------------------------------ 10.9 a certificate with a border of digits
def certificate(title, lines) -> SVG:
    W, H = 174, 112
    s = SVG(W, H)
    m = 4
    s.rect(0.5, 0.5, W - 1, H - 1, fill="#FFFDF7", stroke=ACCENT, sw=0.8)
    s.rect(m + 3.6, m + 3.6, W - 2 * m - 7.2, H - 2 * m - 7.2, fill="none", stroke=ACCENT, sw=0.3)
    pid = "cb" + str(abs(hash(title)) % 10000)
    x0, y0, x1, y1 = m + 1.6, m + 1.6, W - m - 1.6, H - m - 1.6
    s.defs.append(f'<path id="{pid}" d="M{f(x0)} {f(y0)} H{f(x1)} V{f(y1)} H{f(x0)} Z"/>')
    per = 2 * ((x1 - x0) + (y1 - y0))
    n = int(per / 1.205)
    digs = "3." + DIGITS[:n]
    s.add(f'<text style="font-size:{f(5.6 * 0.352778)}px;font-family:var(--mono);font-weight:600" fill="{ACCENT_DEEP}">'
          f'<textPath href="#{pid}">{digs}</textPath></text>')
    s.text(W / 2, 30, title, size=26, anchor="middle", family="serif", weight=800, fill=INK)
    y = 46
    for kind, txt in lines:
        if kind == "t":
            s.text(W / 2, y, txt, size=10.5, anchor="middle", family="serif", fill=INK2, italic=True)
            y += 9
        else:
            s.line(W / 2 - 55, y + 1, W / 2 + 55, y + 1, stroke=INK3, sw=0.3)
            y += 11
    s.text(36, H - 14, "Signed", size=8, family="tight", fill=INK2)
    s.line(48, H - 13.6, 92, H - 13.6, stroke=INK3, sw=0.3)
    s.text(102, H - 14, "Date", size=8, family="tight", fill=INK2)
    s.line(112, H - 13.6, 140, H - 13.6, stroke=INK3, sw=0.3)
    s.text(W - 14, H - 12, "π", size=26, anchor="end", family="serif", weight=800, fill=ACCENT)
    return s


if __name__ == "__main__":
    needles().save("p10-needles.svg")
    c_vs_d().save("p10-c-vs-d.svg")
    mc_dots().save("p10-mc.svg")
    skyline().save("p10-skyline.svg")
    coin_roll().save("p10-coin-roll.svg")
    pz_arbelos().save("p10-pz-arbelos.svg")
    pz_ring().save("p10-pz-ring.svg")
    pz_quarters().save("p10-pz-quarters.svg")
    pz_goat().save("p10-pz-goat.svg")
    pz_tube().save("p10-pz-tube.svg")
    pz_rope().save("p10-pz-rope.svg")
    arch_gap().save("p10-arch-gap.svg")
    pendulum_graph().save("p10-pendulum.svg")
    two_walks().save("p10-walks.svg")
    speed_chart().save("p10-speed.svg")
    certificate("π Memory Champion", [("t", "This is to certify that"), ("l", ""), ("t", "recited π from memory, without a mistake, to"), ("l", ""), ("t", "decimal places on Pi Day.")]).save("p10-cert-memory.svg")
    certificate("Pi Day Award", [("t", "This is to certify that"), ("l", ""), ("t", "won the Pi Day prize for"), ("l", ""), ("t", "with skill worthy of Archimedes.")]).save("p10-cert-award.svg")
    for k, v in RESULTS.items():
        print(k, v)
