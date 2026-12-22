"""Diagrams for Part 1 (Meet pi)."""
import math
from pathlib import Path

from lib import (ACCENT, ACCENT_DEEP, INK, INK2, INK3, NAVY, PAPER, PART_COLOURS, RULE, TINT, TINT2,
                 SVG, Chart, f)

DIGITS = (Path(__file__).resolve().parents[1] / "data" / "pi-digits.txt").read_text().strip()


# ------------------------------------------------------------------ anatomy of a circle
def anatomy() -> SVG:
    W, H = 110, 84
    s = SVG(W, H)
    cx, cy, R = 50, 42, 32
    # sector (shaded) and segment (shaded)
    a1, a2 = math.radians(-20), math.radians(35)          # sector between these angles (maths convention)
    P = lambda a, r=R: (cx + r * math.cos(a), cy - r * math.sin(a))
    s.path(f"M{f(cx)} {f(cy)} L{f(P(a1)[0])} {f(P(a1)[1])} A{R} {R} 0 0 0 {f(P(a2)[0])} {f(P(a2)[1])} Z", fill=TINT2, stroke="none")
    b1, b2 = math.radians(200), math.radians(250)
    s.path(f"M{f(P(b1)[0])} {f(P(b1)[1])} A{R} {R} 0 0 0 {f(P(b2)[0])} {f(P(b2)[1])} Z", fill=TINT2, stroke="none")
    s.line(*P(b1), *P(b2), stroke=ACCENT, sw=0.5)
    s.circle(cx, cy, R, stroke=INK, sw=0.7)
    # diameter and radius
    s.line(*P(math.radians(150)), *P(math.radians(330)), stroke=NAVY, sw=0.55)
    s.line(cx, cy, *P(a1), stroke=INK, sw=0.4)
    s.line(cx, cy, *P(a2), stroke=INK, sw=0.4)
    # chord
    c1, c2 = math.radians(95), math.radians(125)
    # tangent at angle 60 degrees
    t = math.radians(62)
    tp = P(t)
    dx, dy = -math.sin(t), -math.cos(t)
    s.line(tp[0] - 16 * dx, tp[1] - 16 * dy, tp[0] + 16 * dx, tp[1] + 16 * dy, stroke=INK2, sw=0.4)
    s.dot(*tp, 0.8, fill=INK)
    s.dot(cx, cy, 0.9, fill=INK)
    # labels with leaders
    def lab(x, y, tx, ty, text, anchor="start", col=INK):
        s.line(x, y, tx, ty, stroke=INK3, sw=0.2)
        s.text(tx + (1 if anchor == "start" else -1), ty + 1, text, size=7, anchor=anchor, weight=650, fill=col, family="tight")
    lab(cx, cy, cx - 6, cy + 10, "centre", "end")
    m = P(math.radians(150), R * 0.55)
    lab(*m, 8, 16, "diameter", "end", NAVY)
    r = P(a1, R * 0.6)
    lab(*r, 100, 52, "radius")
    arcm = P(math.radians(8), R)
    lab(*arcm, 100, 40, "arc", col=ACCENT_DEEP)
    sec = P(math.radians(8), R * 0.75)
    lab(*sec, 100, 30, "sector", col=ACCENT_DEEP)
    segm = P(math.radians(225), R * 0.9)
    lab(*segm, 6, 74, "segment", "end", ACCENT_DEEP)
    chm = ((P(b1)[0] + P(b2)[0]) / 2, (P(b1)[1] + P(b2)[1]) / 2)
    lab(*chm, 22, 80, "chord", "end", ACCENT_DEEP)
    lab(tp[0] + 12 * dx, tp[1] + 12 * dy, 100, 6, "tangent")
    lab(*P(math.radians(110)), 30, 4, "circumference", "end")
    return s


# ------------------------------------------------------------------ circles from coins to the London Eye
REAL_CIRCLES = [
    # name, diameter in mm, source note
    ("5p coin", 18.0, "Royal Mint"),
    ("1p coin", 20.3, "Royal Mint"),
    ("2p coin", 25.9, "Royal Mint"),
    ("£2 coin", 28.4, "Royal Mint"),
    ("CD", 120.0, "IEC 60908"),
    ("Dartboard", 451.0, "regulation board"),
    ("Big Ben clock dial", 7000.0, "Parliament"),
    ("London Eye", 120000.0, "official figure"),
]


def every_circle() -> SVG:
    W, H = 100, 70
    s = SVG(W, H)
    ch = Chart(s, 12, 6, 82, 52, (10, 1e6), (10, 1e6), xlog=True, ylog=True)
    ticks = [10, 100, 1000, 1e4, 1e5, 1e6]
    fmt = lambda v: {10: "1 cm", 100: "10 cm", 1000: "1 m", 1e4: "10 m", 1e5: "100 m", 1e6: "1 km"}[v]
    ch.grid(yticks=ticks, xticks=ticks, yfmt=fmt, xfmt=fmt, size=5.6)
    ch.labels("diameter (log scale)", "circumference (log scale)", size=5.8)
    ch.line([10, 1e6 / math.pi * 0.999], [10 * math.pi, 1e6 * 0.999], stroke=INK3, sw=0.35, stroke_dasharray="1 0.8")
    for i, (name, d, _) in enumerate(REAL_CIRCLES):
        c = math.pi * d
        x, y = ch.X(d), ch.Y(c)
        s.dot(x, y, 1.0, fill=ACCENT)
        if "coin" in name:
            continue
        right = name in ("CD", "Big Ben clock dial")
        s.text(x + (2 if right else -2), y + (3.0 if right else -1.4), name, size=5.8, anchor="start" if right else "end",
               fill=INK, weight=600)
    cx, cy = ch.X(22), ch.Y(22 * math.pi)
    s.line(cx + 1.5, cy + 1.5, cx + 6, cy + 6, stroke=INK3, sw=0.2)
    s.text(cx + 6.6, cy + 7.6, "UK coins: 5p, 1p, 2p, £2", size=5.8, fill=INK, weight=600)
    s.text(ch.X(1.8e3) - 1, ch.Y(1.8e3 * math.pi) - 3, "C = π × d", size=7.5, anchor="end", weight=750, fill=INK2,
           family="serif", italic=True)
    return s


# ------------------------------------------------------------------ slices into a rectangle
def slices(n: int, r: float, colour_up=ACCENT, colour_down=TINT2) -> tuple[SVG, float]:
    a = 2 * math.pi / n
    half = a / 2
    w = 2 * r * math.sin(half)
    width = (n / 2) * w + r * math.sin(half)
    s = SVG(width + 2, r * math.cos(0) + 2)
    ox, oy = 1, 1
    rc = r * math.cos(half)
    for k in range(n // 2):
        X = ox + k * w
        # 'up' slice: point at the top, crust at the bottom
        L = (X - r * math.sin(half), oy + rc)
        Rr = (X + r * math.sin(half), oy + rc)
        s.path(f"M{f(X)} {f(oy)} L{f(L[0])} {f(L[1])} A{f(r)} {f(r)} 0 0 0 {f(Rr[0])} {f(Rr[1])} Z",
               fill=colour_up, stroke=PAPER, sw=0.25)
        # 'down' slice: point at the bottom, crust at the top
        B = (X + r * math.sin(half), oy + rc)
        TL = (X, oy)
        TR = (X + 2 * r * math.sin(half), oy)
        s.path(f"M{f(B[0])} {f(B[1])} L{f(TR[0])} {f(TR[1])} A{f(r)} {f(r)} 0 0 0 {f(TL[0])} {f(TL[1])} Z",
               fill=colour_down, stroke=PAPER, sw=0.25)
    return s, width


def pizza_row() -> SVG:
    """Three rows: a pizza cut into n slices, then the slices laid out head-to-tail."""
    r = 11.5
    W, H = 84, 3 * (2 * r + 8) + 4
    s = SVG(W, H)
    for i, n in enumerate([8, 16, 48]):
        y = 2 + i * (2 * r + 8)
        g = SVG(2 * r + 2, 2 * r + 2)
        for k in range(n):
            a0, a1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
            p0 = (r + 1 + r * math.cos(a0), r + 1 - r * math.sin(a0))
            p1 = (r + 1 + r * math.cos(a1), r + 1 - r * math.sin(a1))
            col = ACCENT if k < n // 2 else TINT2
            g.path(f"M{r + 1} {r + 1} L{f(p0[0])} {f(p0[1])} A{r} {r} 0 0 0 {f(p1[0])} {f(p1[1])} Z", fill=col, stroke=PAPER, sw=0.25)
        s.group(g, 0, y)
        s.text(r + 1, y + 2 * r + 5.4, f"{n} slices", size=7, anchor="middle", weight=750, family="tight")
        s.arrow(2 * r + 4, y + r + 1, 2 * r + 9, y + r + 1, stroke=INK3, sw=0.3, head=1.2)
        sl, wd = slices(n, r)
        top = y + (2 * r + 2 - r) / 2
        s.group(sl, 2 * r + 11, top)
        if n == 48:
            x0, x1 = 2 * r + 12, 2 * r + 12 + wd
            s.line(x0, top + r + 3.2, x1, top + r + 3.2, stroke=INK, sw=0.25)
            s.text((x0 + x1) / 2, top + r + 6.4, "about πr (half the circumference)", size=6, anchor="middle", fill=INK2)
            s.line(x1 + 2.4, top + 1, x1 + 2.4, top + r + 1, stroke=INK, sw=0.25)
            s.text(x1 + 3.6, top + r / 2 + 2, "r", size=8, family="serif", italic=True, weight=600)
    return s


# ------------------------------------------------------------------ zooming into pi on the number line
def zoom() -> SVG:
    W, H = 84, 86
    s = SVG(W, H)
    x0, x1 = 6, 78
    levels = 5
    lo = 3.0
    step = 1.0
    prev = None
    for k in range(levels):
        y = 8 + k * 17
        hi = lo + step
        s.line(x0, y, x1, y, stroke=INK, sw=0.35)
        for j in range(11):
            v = lo + step * j / 10
            xx = x0 + (x1 - x0) * j / 10
            big = j in (0, 10)
            s.line(xx, y - (1.4 if big else 0.8), xx, y + (1.4 if big else 0.8), stroke=INK, sw=0.25)
        dec = k
        s.text(x0, y + 4.2, f"{lo:.{dec}f}", size=5.8, anchor="middle", fill=INK2, family="mono")
        s.text(x1, y + 4.2, f"{hi:.{dec}f}", size=5.8, anchor="middle", fill=INK2, family="mono")
        px = x0 + (x1 - x0) * (math.pi - lo) / step
        s.dot(px, y, 1.0, fill=ACCENT)
        if k == 0:
            s.text(px, y - 2.4, "π", size=8, anchor="middle", weight=800, family="serif", fill=ACCENT_DEEP)
        # the next interval
        nlo = math.floor(math.pi / (step / 10)) * (step / 10)
        nlo = round(nlo, k + 1)
        if k < levels - 1:
            a = x0 + (x1 - x0) * (nlo - lo) / step
            b = x0 + (x1 - x0) * (nlo + step / 10 - lo) / step
            s.rect(a, y - 1.6, b - a, 3.2, fill=ACCENT, opacity=0.25)
            s.poly([(a, y + 1.6), (b, y + 1.6), (x1, y + 17 - 1.8), (x0, y + 17 - 1.8)], fill=TINT, stroke="none", opacity=0.9)
        lo, step = nlo, step / 10
    return s


# ------------------------------------------------------------------ the number family
def number_family() -> SVG:
    W, H = 96, 64
    s = SVG(W, H)
    s.rect(1, 1, 94, 62, fill=TINT, stroke=INK, sw=0.35, rx=3)            # real numbers
    s.rect(4, 10, 56, 50, fill=PAPER, stroke=INK, sw=0.3, rx=2.5)         # rationals
    s.rect(7, 22, 40, 35, fill=TINT2, stroke=INK, sw=0.3, rx=2)           # integers
    s.rect(10, 34, 26, 20, fill=PAPER, stroke=INK, sw=0.3, rx=1.6)        # naturals
    s.text(4, 6.4, "REAL NUMBERS: every point on the number line", size=5.8, weight=750, family="tight")
    s.text(7, 15.4, "RATIONAL: fractions", size=5.8, weight=750, family="tight")
    s.text(10, 27.4, "INTEGERS", size=5.8, weight=750, family="tight")
    s.text(13, 39.4, "WHOLE", size=5.8, weight=750, family="tight")
    s.text(23, 48, "1, 2, 3", size=7, anchor="middle", family="serif")
    s.text(41.5, 45, "−7", size=7, anchor="middle", family="serif")
    s.text(52, 30, "22⁄7", size=7, anchor="middle", family="serif")
    s.text(52, 42, "0.25", size=7, anchor="middle", family="serif")
    s.text(53.4, 52, "0.333…", size=6.4, anchor="middle", family="serif")
    s.text(78, 15.4, "IRRATIONAL", size=5.8, anchor="middle", weight=750, family="tight", fill=ACCENT_DEEP)
    s.text(70, 25, "√2", size=8, anchor="middle", family="serif")
    s.text(86, 26, "φ", size=8, anchor="middle", family="serif", italic=True)
    s.circle(77.5, 47, 11, fill=ACCENT, stroke="none", opacity=0.18)
    s.text(77.5, 34.8, "TRANSCENDENTAL", size=4.8, anchor="middle", weight=750, family="tight", fill=ACCENT_DEEP)
    s.text(73, 50, "π", size=12, anchor="middle", family="serif", weight=800, fill=ACCENT_DEEP)
    s.text(83, 50, "e", size=10, anchor="middle", family="serif", italic=True, fill=ACCENT_DEEP)
    return s


# ------------------------------------------------------------------ the first 100 decimals as coloured squares
def hundred_squares() -> SVG:
    W = H = 62
    s = SVG(W, H)
    size = 6
    for i, ch in enumerate(DIGITS[:100]):
        r, c = divmod(i, 10)
        d = int(ch)
        x, y = 1 + c * size, 1 + r * size
        s.rect(x, y, size - 0.5, size - 0.5, fill=PART_COLOURS[d])
        s.text(x + (size - 0.5) / 2, y + 3.9, ch, size=7.2, anchor="middle", weight=700, fill="#ffffff", family="tight")
    return s


if __name__ == "__main__":
    anatomy().save("p1-anatomy.svg")
    every_circle().save("p1-every-circle.svg")
    pizza_row().save("p1-pizza.svg")
    zoom().save("p1-zoom.svg")
    number_family().save("p1-number-family.svg")
    hundred_squares().save("p1-hundred.svg")
    for name, d, _ in REAL_CIRCLES:
        print(f"{name:<20} d = {d:>9} mm   C = {math.pi * d:>12.1f} mm")
    for n in [8, 16, 48]:
        _, wd = slices(n, 1.0)
        print(f"{n} slices: width {wd:.4f} r  (pi r = {math.pi:.4f} r)")


# ------------------------------------------------------------------ one turn of a wheel
def rolling_wheel() -> SVG:
    d = 22.0
    r = d / 2
    W, H = 4 * d + 18, 38
    s = SVG(W, H)
    x0, ground = 6, 30
    # wheel at start and after one turn
    for cx, alpha in [(x0 + r, 1.0), (x0 + r + math.pi * d, 0.55)]:
        s.circle(cx, ground - r, r, fill=TINT, stroke=INK, sw=0.5, opacity=alpha)
        s.dot(cx, ground, 1.0, fill=ACCENT)
    # path traced by the marked point (cycloid)
    pts = []
    for i in range(121):
        t = 2 * math.pi * i / 120
        pts.append((x0 + r + r * (t - math.sin(t)), ground - r * (1 - math.cos(t))))
    s.poly(pts, closed=False, stroke=ACCENT, sw=0.4, stroke_dasharray="1 0.8")
    s.line(0, ground, W, ground, stroke=INK, sw=0.4)
    # three diameters and a bit
    y = ground + 3.2
    for k in range(3):
        a, b = x0 + r + k * d, x0 + r + (k + 1) * d
        s.rect(a, y - 1.1, d, 2.2, fill=NAVY if k % 2 == 0 else "var(--navy-2)")
        s.text((a + b) / 2, y + 4.6, f"{k + 1}", size=6.5, anchor="middle", weight=700, family="tight")
    a = x0 + r + 3 * d
    s.rect(a, y - 1.1, (math.pi - 3) * d, 2.2, fill=ACCENT)
    s.text(a + (math.pi - 3) * d / 2 + 3.6, y + 4.6, "0.14159…", size=6.2, anchor="start", weight=700, fill=ACCENT_DEEP, family="tight")
    s.text(x0 + r, ground - d - 2.4, "start", size=6, anchor="middle", fill=INK2)
    s.text(x0 + r + math.pi * d, ground - d - 2.4, "after one turn", size=6, anchor="middle", fill=INK2)
    return s


# ------------------------------------------------------------------ similarity: every circle is an enlargement
def similar_circles() -> SVG:
    W, H = 84, 84
    s = SVG(W, H)
    c = 42
    for k, op in [(4, 0.25), (3, 0.45), (2, 0.7), (1, 1.0)]:
        R = 9.5 * k
        s.circle(c, c, R, fill="none", stroke=ACCENT if k == 1 else INK, sw=0.5 if k == 1 else 0.35, opacity=1)
        s.regular_polygon(c, c, R, 6, rot=-math.pi / 2, fill="none", stroke=NAVY, sw=0.25, opacity=0.6)
    for j in range(6):
        a = -math.pi / 2 + j * math.pi / 3
        s.line(c, c, c + 38 * math.cos(a), c + 38 * math.sin(a), stroke=INK3, sw=0.2, stroke_dasharray="0.8 0.8")
    s.dot(c, c, 0.9, fill=INK)
    for k in [1, 2, 3, 4]:
        s.text(c + 9.5 * k + 0.8, c - 1.2, f"×{k}", size=6.2, weight=700, family="tight", fill=INK2)
    return s


# ------------------------------------------------------------------ opener art: 1,000 decimals on a spiral
def digit_spiral(n: int = 1000, W: float = 182, H: float = 230) -> SVG:
    s = SVG(W, H)
    cx, cy = W / 2, H / 2 - 4
    golden = math.pi * (3 - math.sqrt(5))
    rmax = min(W, H) / 2 - 6
    for i, ch in enumerate(DIGITS[:n]):
        k = i + 1
        r = rmax * math.sqrt(k / n)
        a = k * golden
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        size = 0.9 + 1.65 * (k / n) ** 0.5
        s.circle(x, y, size, fill=PART_COLOURS[int(ch)], stroke="none")
        if size > 1.95:
            s.text(x, y + size * 0.42, ch, size=size * 3.0, anchor="middle", weight=700, fill="#ffffff", family="tight")
    s.circle(cx, cy, 6.5, fill=NAVY, stroke="none")
    s.text(cx, cy + 2.6, "3.", size=17, anchor="middle", weight=800, fill="#ffffff", family="serif")
    return s


if __name__ == "__main__":
    rolling_wheel().save("p1-wheel.svg")
    similar_circles().save("p1-similar.svg")
    digit_spiral().save("p1-spiral.svg")
    # measurements as a 1 mm tape would give them
    for name, d, _ in REAL_CIRCLES:
        C = round(math.pi * d)
        print(f"{name:<20} d={d:>9}  C(nearest mm)={C:>7}  C/d={C / d:.6f}")
    for n, name in [(3, "triangle"), (4, "square"), (6, "hexagon"), (8, "octagon"), (12, "12-gon"), (96, "96-gon")]:
        print(f"{name:<9} perimeter / across-corners = {n * math.sin(math.pi / n):.5f}")
    print("rope around the Earth +1 m: gap =", 100 / (2 * math.pi), "cm")


def lattice_circle(r: int = 10) -> SVG:
    """Squared paper: grid points inside a circle of radius r (counted by the build for the caption)."""
    step = 2.6
    W = H = (2 * r + 2) * step
    s = SVG(W, H)
    c = W / 2
    for i in range(-r - 1, r + 2):
        s.line(c + i * step, 0, c + i * step, H, stroke=RULE, sw=0.15)
        s.line(0, c + i * step, W, c + i * step, stroke=RULE, sw=0.15)
    s.circle(c, c, r * step, fill=TINT, stroke=ACCENT, sw=0.6, opacity=1)
    n = 0
    for x in range(-r, r + 1):
        for y in range(-r, r + 1):
            if x * x + y * y <= r * r:
                n += 1
                s.dot(c + x * step, c + y * step, 0.42, fill=NAVY, stroke="none")
    return s, n


if __name__ == "__main__":
    g, n = lattice_circle(10)
    g.save("p1-lattice.svg")
    print("lattice points inside radius 10:", n)


def same_perimeter() -> SVG:
    """Four shapes with the same perimeter (12 units): the circle encloses the most."""
    u = 3.2  # mm per unit
    W, H = 71, 40
    s = SVG(W, H)
    shapes = []
    # triangle side 4, square side 3, hexagon side 2, circle r = 12 / (2 pi)
    items = [("triangle", 3, 4.0), ("square", 4, 3.0), ("hexagon", 6, 2.0), ("circle", 0, 12 / (2 * math.pi))]
    x = 2
    base_y = 28
    for name, n, a in items:
        if n:
            R = a / (2 * math.sin(math.pi / n)) * u
            area = n * a * a / (4 * math.tan(math.pi / n))
        else:
            R = a * u
            area = math.pi * a * a
        cx = x + R
        cy = base_y - R if n != 3 else base_y - R * 1.0
        if n:
            rot = -math.pi / 2 if n % 2 else -math.pi / 2 + math.pi / n
            s.regular_polygon(cx, base_y - R * (1 if n != 3 else 0.5) - (0 if n != 3 else R * 0.5) , R, n, rot=rot,
                              fill=TINT2, stroke=INK, sw=0.35)
        else:
            s.circle(cx, base_y - R, R, fill=ACCENT, stroke=INK, sw=0.35, opacity=0.85)
        s.text(cx, base_y + 4.6, name, size=6.4, anchor="middle", weight=700, family="tight")
        s.text(cx, base_y + 8.6, f"area {area:.2f}", size=6, anchor="middle", fill=INK2, family="mono")
        x = cx + R + 4.5
    return s


if __name__ == "__main__":
    same_perimeter().save("p1-same-perimeter.svg")


# ------------------------------------------------------------------ curves of constant width
def reuleaux_points(n: int, w: float, cx: float, cy: float, rot: float = -math.pi / 2, steps: int = 24):
    """Reuleaux polygon with n (odd) vertices and width w: each side is an arc centred on the opposite vertex."""
    R = w / (2 * math.cos(math.pi / (2 * n)))          # circumradius of the underlying regular n-gon
    V = [(cx + R * math.cos(rot + 2 * math.pi * k / n), cy + R * math.sin(rot + 2 * math.pi * k / n)) for k in range(n)]
    pts = []
    for k in range(n):
        a, b = V[k], V[(k + 1) % n]
        o = V[(k + (n + 1) // 2) % n]                    # opposite vertex
        a0 = math.atan2(a[1] - o[1], a[0] - o[0])
        a1 = math.atan2(b[1] - o[1], b[0] - o[0])
        d = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        for i in range(steps):
            t = a0 + d * i / steps
            pts.append((o[0] + w * math.cos(t), o[1] + w * math.sin(t)))
    return pts, V


def reuleaux_triangle() -> SVG:
    W, H = 60, 56
    s = SVG(W, H)
    w = 40
    pts, V = reuleaux_points(3, w, 30, 30)
    s.poly(pts, fill=TINT2, stroke=ACCENT, sw=0.6)
    s.poly(V, fill="none", stroke=INK, sw=0.3, stroke_dasharray="0.9 0.7")
    for v in V:
        s.dot(*v, 0.8, fill=INK)
    # show one arc's centre and radius
    s.line(*V[0], *V[1], stroke=NAVY, sw=0.35)
    s.text((V[0][0] + V[1][0]) / 2 + 2.4, (V[0][1] + V[1][1]) / 2 - 1, "w", size=8, family="serif", italic=True, weight=600, fill=NAVY)
    return s


def constant_width() -> SVG:
    """A Reuleaux heptagon (the shape of a 50p) between two parallel lines, in three positions."""
    W, H = 120, 40
    s = SVG(W, H)
    w = 28
    top, bot = 5, 5 + w
    s.line(0, top, W, top, stroke=INK, sw=0.45)
    s.line(0, bot, W, bot, stroke=INK, sw=0.45)
    for i, rot in enumerate([-math.pi / 2, -math.pi / 2 + 0.18, -math.pi / 2 + 0.36]):
        cx = 20 + i * 40
        pts, _ = reuleaux_points(7, w, cx, (top + bot) / 2, rot)
        ys = [p[1] for p in pts]
        dy = top - min(ys)
        pts = [(x, y + dy) for x, y in pts]
        s.poly(pts, fill=TINT2, stroke=ACCENT, sw=0.55)
    s.text(W - 1, bot + 4.4, "the gap is always the same: 27.3 mm for a 50p", size=6, anchor="end", fill=INK2)
    return s


if __name__ == "__main__":
    reuleaux_triangle().save("p1-reuleaux.svg")
    constant_width().save("p1-constant-width.svg")
    for name, w in [("50p", 27.30), ("20p", 21.40)]:
        print(f"{name}: width {w} mm, edge = pi x width = {math.pi * w:.2f} mm")
    s3 = 1.0
    print("Reuleaux triangle area / circle area (same width):", ((math.pi - math.sqrt(3)) / 2) / (math.pi / 4))
    print("Reuleaux triangle area (w=1):", (math.pi - math.sqrt(3)) / 2, " circle:", math.pi / 4)


def polygon_ratio() -> SVG:
    """Perimeter / distance across the corners for regular polygons, creeping up to pi."""
    W, H = 178, 44
    s = SVG(W, H)
    ns = [3, 4, 5, 6, 8, 10, 12, 16, 24, 48, 96]
    ch = Chart(s, 14, 4, 158, 30, (2.6, 120), (2.5, 3.2), xlog=True)
    ch.grid(yticks=[2.6, 2.8, 3.0, 3.2], xticks=ns, yfmt=lambda v: f"{v:.1f}", xfmt=str, size=5.8)
    ch.labels("number of sides (log scale)", "", size=6)
    ch.hline(math.pi, stroke=ACCENT, sw=0.5, dash="1.2 0.8")
    s.text(ch.x0 + 1.5, ch.Y(math.pi) - 1.4, "π = 3.14159…", size=6.4, weight=700, fill=ACCENT_DEEP)
    vals = [n * math.sin(math.pi / n) for n in ns]
    ch.line(ns, vals, stroke=INK3, sw=0.3)
    ch.dots(ns, vals, r=1.0, fill=NAVY)
    for n, v in zip(ns, vals):
        if n in (3, 4, 6, 12, 96):
            s.text(ch.X(n), ch.Y(v) - 2.2, f"{v:.3f}", size=5.6, anchor="middle", fill=INK2, family="mono")
    return s


if __name__ == "__main__":
    polygon_ratio().save("p1-polygon-ratio.svg")
