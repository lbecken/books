"""Diagrams for the spread 'Is pi always 3.14159...?' (Part 7): pi in curved and strange geometries."""
import cmath
import math

import numpy as np

from lib import ACCENT, ACCENT_DEEP, INK, INK2, INK3, NAVY, PAPER, RULE, TINT, TINT2, SVG, f


# ---------------------------------------------------------------- hyperbolic tiling
def geodesic(u: complex, v: complex):
    """Return ('line', angle) or ('circle', centre, radius) for the hyperbolic line through u and v."""
    cross = (u.conjugate() * v).imag
    if abs(cross) < 1e-12:
        w = u if abs(u) > abs(v) else v
        return ("line", cmath.phase(w))
    us = u / abs(u) ** 2 if abs(u) > 1e-12 else None
    if us is None:
        return ("line", cmath.phase(v))
    # circumcentre of u, v, u*
    ax, ay, bx, by, cx, cy = u.real, u.imag, v.real, v.imag, us.real, us.imag
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / d
    uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / d
    c = complex(ux, uy)
    return ("circle", c, abs(u - c))


def reflect(z: complex, g) -> complex:
    if g[0] == "line":
        return cmath.exp(2j * g[1]) * z.conjugate()
    c, r = g[1], g[2]
    return c + r * r / (z - c).conjugate()


def segment_points(u: complex, v: complex, k: int):
    """k+1 points along the hyperbolic segment from u to v (Poincare disk)."""
    w = (v - u) / (1 - u.conjugate() * v)
    pts = []
    for i in range(k + 1):
        z = w * i / k
        pts.append((z + u) / (1 + u.conjugate() * z))
    return pts


def triangle_tiling(p=6, q=4, rmax=0.993, max_tiles=6000):
    """Tiles of the (2, p, q) triangle reflection group, with parity (for two-colouring)."""
    B = math.sqrt(math.cos(math.pi / p + math.pi / q) / math.cos(math.pi / p - math.pi / q))
    a = math.acosh(math.cos(math.pi / q) / math.sin(math.pi / p))
    C = math.tanh(a / 2)
    tri0 = (0j, complex(C, 0), cmath.rect(B, math.pi / p))
    seen = {}
    frontier = [(tri0, 0)]
    out = []
    key = lambda t: (round(sum(z.real for z in t) / 3, 7), round(sum(z.imag for z in t) / 3, 7))
    seen[key(tri0)] = True
    while frontier and len(out) < max_tiles:
        nxt = []
        for tri, par in frontier:
            out.append((tri, par))
            for i in range(3):
                u, v = tri[i], tri[(i + 1) % 3]
                g = geodesic(u, v)
                new = tuple(reflect(z, g) if j not in (i, (i + 1) % 3) else z for j, z in enumerate(tri))
                if max(abs(z) for z in new) > rmax:
                    continue
                k = key(new)
                if k in seen:
                    continue
                seen[k] = True
                nxt.append((new, 1 - par))
        frontier = nxt
    return out


def hyperbolic_disk() -> SVG:
    W = H = 96
    R = 46
    cx = cy = 48
    s = SVG(W, H)
    s.circle(cx, cy, R, fill=PAPER, stroke="none")
    tiles = triangle_tiling(6, 4)
    d_parts = []
    for tri, par in tiles:
        if par == 0:
            continue
        size = max(abs(tri[i] - tri[j]) for i in range(3) for j in range(3)) * R
        k = 1 if size < 0.8 else (3 if size < 3 else 8)
        pts = []
        for i in range(3):
            seg = segment_points(tri[i], tri[(i + 1) % 3], k)
            pts.extend(seg[:-1])
        d_parts.append("M" + " L".join(f"{f(cx + z.real * R)} {f(cy - z.imag * R)}" for z in pts) + "Z")
    s.path("".join(d_parts), fill=ACCENT, stroke="none", opacity=0.82)
    s.circle(cx, cy, R, fill="none", stroke=INK, sw=0.5)
    # three circles of the SAME hyperbolic radius, at different distances from the centre
    rho = 0.9
    for dist, lab in [(0.0, "A"), (1.9, "B"), (3.4, "C")]:
        ang = math.radians(-35)
        xp, xm = math.tanh((dist + rho) / 2), math.tanh((dist - rho) / 2)
        ec, er = (xp + xm) / 2, (xp - xm) / 2
        px, py = cx + ec * R * math.cos(ang), cy - ec * R * math.sin(ang)
        s.circle(px, py, er * R, fill="none", stroke=PAPER, sw=1.6)
        s.circle(px, py, er * R, fill="none", stroke=NAVY, sw=0.6)
        lr = er * R
        lx, ly = px - (lr + 1.2) * math.cos(math.radians(45)), py - (lr + 1.2) * math.sin(math.radians(45))
        s.circle(lx, ly, 2.3, fill=NAVY, stroke=PAPER, sw=0.4)
        s.text(lx, ly + 1.05, lab, size=7, anchor="middle", weight=800, fill="#ffffff", family="tight")
    return s, tiles


# ---------------------------------------------------------------- sphere
def sphere() -> SVG:
    W, H = 70, 66
    s = SVG(W, H)
    cx, cy, R = 35, 33, 26
    beta = math.radians(22)  # tilt: pole leans towards the viewer

    def proj(theta, phi):
        x = R * math.sin(theta) * math.cos(phi)
        y = R * math.cos(theta)
        z = R * math.sin(theta) * math.sin(phi)
        y2 = y * math.cos(beta) + z * math.sin(beta)
        z2 = -y * math.sin(beta) + z * math.cos(beta)
        return cx + x, cy - y2, z2

    s.circle(cx, cy, R, fill=TINT, stroke=INK, sw=0.45)

    def latitude(theta, stroke, sw, dash_back=True):
        front, back = [], []
        for i in range(181):
            phi = 2 * math.pi * i / 180
            x, y, z = proj(theta, phi)
            (front if z >= 0 else back).append((x, y, i))
        for pts, dash in [(back, "0.8 0.7"), (front, None)]:
            # split into contiguous runs
            run = []
            last = None
            for x, y, i in pts:
                if last is not None and i != last + 1:
                    if len(run) > 1:
                        s.poly([(a, b) for a, b in run], closed=False, stroke=stroke, sw=sw, stroke_dasharray=dash)
                    run = []
                run.append((x, y))
                last = i
            if len(run) > 1:
                s.poly(run, closed=False, stroke=stroke, sw=sw, stroke_dasharray=dash)

    latitude(math.pi / 2, INK3, 0.3)                    # equator
    th = math.radians(55)
    latitude(th, ACCENT, 0.7)                            # our circle
    # surface radius: the meridian arc from the pole down to the circle
    arc = [proj(t, math.radians(-70))[:2] for t in np.linspace(0, th, 40)]
    s.poly(arc, closed=False, stroke=NAVY, sw=0.7)
    px, py, _ = proj(0, 0)
    s.dot(px, py, 0.9, fill=NAVY)
    ex, ey, _ = proj(th, math.radians(-70))
    s.dot(ex, ey, 0.8, fill=NAVY)
    s.text(px + 1.6, py - 1.5, "centre (North Pole)", size=6.3, fill=INK2)
    mx, my = arc[20]
    s.text(mx - 2.0, my, "r", size=9, anchor="end", family="serif", italic=True, fill=NAVY, weight=600)
    s.text(cx + R + 1.5, cy - 10, "circle", size=6.3, anchor="start", fill=ACCENT_DEEP, weight=650)
    s.text(cx, cy + R + 4.2, "equator", size=6.3, anchor="middle", fill=INK3)
    return s


# ---------------------------------------------------------------- curvature chart
def ratio_chart() -> SVG:
    W, H = 84, 54
    s = SVG(W, H)
    x0, y0, x1, y1 = 9, 46, 80, 4   # plot box (y0 bottom)
    rmax, ymax = 3.2, 7.0
    X = lambda r: x0 + r / rmax * (x1 - x0)
    Y = lambda v: y0 - v / ymax * (y0 - y1)
    for v in range(0, 8):
        s.line(x0, Y(v), x1, Y(v), stroke=RULE, sw=0.18)
        s.text(x0 - 1.4, Y(v) + 0.9, str(v), size=6, anchor="end", fill=INK2, family="tight")
    s.line(x0, y0, x1, y0, stroke=INK, sw=0.3)
    s.line(x0, y0, x0, y1, stroke=INK, sw=0.3)
    for r in [1, 2, 3]:
        s.text(X(r), y0 + 3.4, str(r), size=6, anchor="middle", fill=INK2, family="tight")
    s.text((x0 + x1) / 2, y0 + 7.2, "radius of the circle (in units of the curvature radius)", size=6, anchor="middle", fill=INK2)
    s.text(x0 + 1, y1 - 0.6, "circumference ÷ diameter", size=6, fill=INK2, weight=600)
    rs = np.linspace(1e-4, rmax, 160)
    flat = [(X(r), Y(math.pi)) for r in rs]
    sph = [(X(r), Y(math.pi * math.sin(r) / r)) for r in rs if r <= math.pi]
    hyp = [(X(r), Y(math.pi * math.sinh(r) / r)) for r in rs if math.pi * math.sinh(r) / r <= ymax]
    s.poly(flat, closed=False, stroke=INK, sw=0.6)
    s.poly(sph, closed=False, stroke=NAVY, sw=0.7)
    s.poly(hyp, closed=False, stroke=ACCENT, sw=0.8)
    s.text(X(3.05), Y(math.pi) - 1.4, "flat: π", size=6.8, anchor="end", weight=700, fill=INK, family="tight")
    s.text(X(2.05), Y(2.2), "sphere", size=6.8, anchor="start", weight=700, fill=NAVY, family="tight")
    s.text(X(1.55), Y(6.1), "saddle (hyperbolic)", size=6.8, anchor="end", weight=700, fill=ACCENT_DEEP, family="tight")
    # equator marker
    s.dot(X(math.pi / 2), Y(2.0), 0.9, fill=NAVY)
    s.text(X(math.pi / 2) - 1.4, Y(2.0) + 4.0, "equator: exactly 2", size=5.8, anchor="end", fill=NAVY)
    return s


# ---------------------------------------------------------------- taxicab
def taxicab() -> SVG:
    W, H = 52, 52
    s = SVG(W, H)
    n, step = 8, 6.0
    ox, oy = 2, 2
    for i in range(n + 1):
        s.line(ox + i * step, oy, ox + i * step, oy + n * step, stroke=RULE, sw=0.35)
        s.line(ox, oy + i * step, ox + n * step, oy + i * step, stroke=RULE, sw=0.35)
    c = 4
    pts = [(c + 3 * math.cos(t) if False else None) for t in []]
    diamond = [(ox + (c + 3) * step, oy + c * step), (ox + c * step, oy + (c + 3) * step),
               (ox + (c - 3) * step, oy + c * step), (ox + c * step, oy + (c - 3) * step)]
    s.poly(diamond, fill=TINT2, stroke=ACCENT, sw=0.8)
    for i in range(n + 1):
        for j in range(n + 1):
            if abs(i - c) + abs(j - c) == 3:
                s.dot(ox + i * step, oy + j * step, 0.95, fill=ACCENT_DEEP)
    # one taxi route from the centre to a point on the 'circle'
    route = [(c, c), (c + 1, c), (c + 1, c - 1), (c + 2, c - 1)]
    s.poly([(ox + a * step, oy + b * step) for a, b in route], closed=False, stroke=NAVY, sw=0.8)
    s.dot(ox + c * step, oy + c * step, 1.1, fill=NAVY)
    s.text(ox + c * step - 1.5, oy + c * step + 3.8, "centre", size=6, anchor="middle", fill=NAVY, weight=600)
    return s


# ---------------------------------------------------------------- p-norm circles
def pi_p(p: float, m: int = 0) -> float:
    """Circumference / diameter of the unit circle |x|^p + |y|^p = 1, measured in its own p-distance.

    By symmetry it is 8 times the length of the arc from (1, 0) to the diagonal point (2^(-1/p), 2^(-1/p)),
    divided by the diameter 2. On that arc x = (1 - y^p)^(1/p) and |dx/dy| <= 1, so the integral is smooth.
    """
    import mpmath
    if math.isinf(p):
        return 4.0
    p = mpmath.mpf(p)

    def integrand(y):
        dxdy = y ** (p - 1) * (1 - y ** p) ** (1 / p - 1)
        return (1 + dxdy ** p) ** (1 / p)

    return float(4 * mpmath.quad(integrand, [0, 2 ** (-1 / p)]))


def pnorm_chart():
    W, H = 84, 46
    s = SVG(W, H)
    x0, y0, x1, y1 = 9, 38, 80, 4
    lp0, lp1 = 0.0, math.log10(20)
    X = lambda p: x0 + (math.log10(p) - lp0) / (lp1 - lp0) * (x1 - x0)
    vmin, vmax = 3.1, 4.05
    Y = lambda v: y0 - (v - vmin) / (vmax - vmin) * (y0 - y1)
    for v in [3.2, 3.4, 3.6, 3.8, 4.0]:
        s.line(x0, Y(v), x1, Y(v), stroke=RULE, sw=0.18)
        s.text(x0 - 1.4, Y(v) + 0.9, f"{v:.1f}", size=6, anchor="end", fill=INK2, family="tight")
    s.line(x0, y0, x1, y0, stroke=INK, sw=0.3)
    for p in [1, 2, 3, 5, 10, 20]:
        s.line(X(p), y0, X(p), y0 + 1, stroke=INK, sw=0.25)
        s.text(X(p), y0 + 3.6, str(p), size=6, anchor="middle", fill=INK2, family="tight")
    s.text((x0 + x1) / 2, y0 + 7.4, "the shape's power p (log scale)", size=6, anchor="middle", fill=INK2)
    ps = np.logspace(0, lp1, 120)
    vals = [pi_p(p) for p in ps]
    s.poly([(X(p), Y(v)) for p, v in zip(ps, vals)], closed=False, stroke=ACCENT, sw=0.8)
    s.dot(X(2), Y(math.pi), 1.1, fill=NAVY)
    s.line(X(2), Y(math.pi) - 1.2, X(2), Y(3.86), stroke=NAVY, sw=0.2)
    s.text(X(2) + 1.2, Y(3.95), "p = 2: the ordinary circle,", size=6, weight=650, fill=NAVY)
    s.text(X(2) + 1.2, Y(3.95) + 2.6, "π = 3.14159…, the smallest", size=6, weight=650, fill=NAVY)
    return s, {p: pi_p(p) for p in [1, 1.5, 2, 3, 4, 6, 10, 20, 100, 1000]}


def pnorm_shapes() -> SVG:
    W, H = 30, 30
    s = SVG(W, H)
    c, r = 15, 13
    for p, stroke, sw in [(1, ACCENT, 0.5), (2, NAVY, 0.7), (4, INK2, 0.4), (float("inf"), INK3, 0.4)]:
        pts = []
        for t in np.linspace(0, 2 * math.pi, 241):
            ct, st = math.cos(t), math.sin(t)
            if math.isinf(p):
                m = max(abs(ct), abs(st))
            else:
                m = (abs(ct) ** p + abs(st) ** p) ** (1 / p)
            pts.append((c + r * ct / m, c - r * st / m))
        s.poly(pts, stroke=stroke, sw=sw)
    return s


if __name__ == "__main__":
    disk, tiles = hyperbolic_disk()
    disk.save("otherworlds-hyperbolic.svg")
    sphere().save("otherworlds-sphere.svg")
    ratio_chart().save("otherworlds-ratio.svg")
    taxicab().save("otherworlds-taxicab.svg")
    chart, table = pnorm_chart()
    chart.save("otherworlds-pnorm.svg")
    pnorm_shapes().save("otherworlds-pshapes.svg")
    print("tiles:", len(tiles))
    for p, v in table.items():
        print(f"pi_p  p={p:<5} {v:.6f}")
    for r in [1.0, 1.5, 2.0]:
        print(f"hyperbolic r={r}: C/d = {math.pi * math.sinh(r) / r:.4f}   sphere: {math.pi * math.sin(r) / r:.4f}")
    # Earth: equator seen from the North Pole
    print("Earth equator: C = 40,075 km; 'diameter' over the surface = half a meridian x2 =", 2 * 10002, "km ->", 40075 / 20004)
