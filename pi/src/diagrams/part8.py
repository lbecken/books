"""Diagrams for Part 8 (pi in the physical world)."""
import math
from pathlib import Path

import mpmath
import numpy as np
from PIL import Image

from lib import (ACCENT, ACCENT_DEEP, INK, INK2, INK3, NAVY, PAPER, PART_COLOURS, RULE, TINT, TINT2,
                 SVG, Chart, f)

ROOT = Path(__file__).resolve().parents[2]


# ------------------------------------------------------------------ 8.1 a pendulum is a circle seen edge-on
def pendulum_phase() -> SVG:
    W, H = 86, 60
    s = SVG(W, H)
    # pendulum
    px, py, L = 20, 6, 40
    th = math.radians(22)
    bx, by = px + L * math.sin(th), py + L * math.cos(th)
    s.line(px - 8, py, px + 8, py, stroke=INK, sw=0.6)
    s.path(f"M{f(px - L * math.sin(th))} {f(py + L * math.cos(th))} A{L} {L} 0 0 0 {f(bx)} {f(by)}", stroke=INK3, sw=0.4,
           stroke_dasharray="1 0.7")
    s.line(px, py, bx, by, stroke=INK, sw=0.5)
    s.circle(bx, by, 2.6, fill=NAVY, stroke="none")
    s.text(px - 2, py + L / 2, "L", size=7, anchor="end", italic=True, family="serif", weight=700)
    # phase circle
    cx, cy, r = 64, 30, 15
    s.circle(cx, cy, r, stroke=ACCENT, sw=0.6)
    a = math.radians(55)
    qx, qy = cx + r * math.cos(a), cy - r * math.sin(a)
    s.line(cx, cy, qx, qy, stroke=ACCENT, sw=0.5)
    s.dot(qx, qy, 1.1, fill=ACCENT)
    s.line(qx, qy, qx, cy + r + 6, stroke=ACCENT, sw=0.3, stroke_dasharray="1 0.7")
    s.line(cx - r, cy + r + 6, cx + r, cy + r + 6, stroke=INK2, sw=0.4)
    s.dot(qx, cy + r + 6, 1.4, fill=NAVY)
    s.text(cx, cy + r + 11.4, "the shadow swings like the bob", size=4.8, anchor="middle", fill=INK2, family="tight")
    s.text(cx, cy - r - 2.4, "one turn = one swing there and back", size=4.8, anchor="middle", weight=700, fill=ACCENT_DEEP, family="tight")
    return s


# ------------------------------------------------------------------ 8.1 period against length (small swings)
def period_length() -> SVG:
    W, H = 86, 50
    s = SVG(W, H)
    g = 9.80665
    ch = Chart(s, 11, 4, 70, 36, (0, 4), (0, 4.2))
    ch.grid(yticks=[0, 1, 2, 3, 4], xticks=[0, 1, 2, 3, 4], yfmt=str, xfmt=str, size=5.2)
    xs = [i / 100 for i in range(0, 401)]
    ch.line(xs, [2 * math.pi * math.sqrt(x / g) for x in xs], stroke=NAVY, sw=0.8)
    Ls = g / math.pi ** 2
    s.dot(ch.X(Ls), ch.Y(2), 1.2, fill=ACCENT)
    s.line(ch.X(Ls), ch.Y(2), ch.X(Ls), ch.Y(0), stroke=ACCENT, sw=0.3, stroke_dasharray="1 0.7")
    s.text(ch.X(Ls) + 1.6, ch.Y(2) + 4, "0.994 m: 2 s", size=5.2, weight=750, fill=ACCENT_DEEP, family="tight")
    ch.labels("length L (m)", "period T (s)", size=5.2)
    return s


# ------------------------------------------------------------------ 8.1 big swings run slow (exact period via the AGM)
def period_amplitude() -> SVG:
    W, H = 86, 50
    s = SVG(W, H)
    mpmath.mp.dps = 20
    ch = Chart(s, 11, 4, 70, 36, (0, 180), (1, 4))
    ch.grid(yticks=[1, 2, 3, 4], xticks=[0, 30, 60, 90, 120, 150, 180], yfmt=lambda v: f"×{v:g}", xfmt=lambda v: f"{v:g}°", size=5.2)
    xs = [i for i in range(0, 180)]
    ys = [float(1 / mpmath.agm(1, mpmath.cos(mpmath.radians(x) / 2))) for x in xs]
    ch.line(xs, ys, stroke=ACCENT, sw=0.8)
    ch.line(xs, [1 + math.radians(x) ** 2 / 16 for x in xs], stroke=INK3, sw=0.5, stroke_dasharray="1.2 0.8")
    s.dot(ch.X(90), ch.Y(float(1 / mpmath.agm(1, mpmath.cos(mpmath.pi / 4)))), 1.1, fill=ACCENT)
    s.text(ch.X(88), ch.Y(1.18) - 2.6, "90°: 18% slow", size=5.2, anchor="end", weight=750, fill=ACCENT_DEEP, family="tight")
    ch.labels("amplitude", "period ÷ small-swing period", size=5.2)
    return s


# ------------------------------------------------------------------ 8.2 Kepler's third law: the planets on a log-log plot
PLANETS = [("Mercury", 0.387, 0.241), ("Venus", 0.723, 0.615), ("Earth", 1.0, 1.0), ("Mars", 1.524, 1.881),
           ("Jupiter", 5.203, 11.86), ("Saturn", 9.537, 29.46), ("Uranus", 19.19, 84.01), ("Neptune", 30.07, 164.8)]


def kepler_plot() -> SVG:
    W, H = 86, 58
    s = SVG(W, H)
    ch = Chart(s, 12, 4, 70, 44, (-0.6, 1.7), (-0.8, 2.4))
    ch.grid(yticks=[-0.5, 0, 1, 2], xticks=[-0.5, 0, 1], yfmt=lambda v: {-0.5: "0.3", 0: "1", 1: "10", 2: "100"}[v],
            xfmt=lambda v: {-0.5: "0.3", 0: "1", 1: "10"}[v], size=5.2)
    xs = [-0.6 + i * 0.023 for i in range(101)]
    ch.line(xs, [1.5 * x for x in xs], stroke=ACCENT, sw=0.5, stroke_dasharray="1.2 0.8")
    for name, a, T in PLANETS:
        x, y = math.log10(a), math.log10(T)
        s.dot(ch.X(x), ch.Y(y), 1.1, fill=NAVY)
        s.text(ch.X(x) + 1.6, ch.Y(y) + 1.6, name, size=4.8, weight=700, family="tight")
    ch.labels("distance from the Sun (au)", "orbit time (years)", size=5.2)
    s.text(ch.X(0.5), ch.Y(0.2), "slope 3⁄2: T² ∝ a³", size=5.4, weight=750, fill=ACCENT_DEEP, family="tight")
    return s


# ------------------------------------------------------------------ 8.2 circular motion: velocity and acceleration
def circular_motion() -> SVG:
    W, H = 86, 56
    s = SVG(W, H)
    cx, cy, r = 32, 28, 20
    s.circle(cx, cy, r, stroke=INK3, sw=0.5, stroke_dasharray="1.2 0.8")
    s.circle(cx, cy, 6.5, fill="#9fc3d9", stroke=NAVY, sw=0.3)
    s.text(cx, cy + 1.4, "Earth", size=4.6, anchor="middle", weight=700, fill=NAVY, family="tight")
    a = math.radians(40)
    px, py = cx + r * math.cos(a), cy - r * math.sin(a)
    s.dot(px, py, 1.4, fill=ACCENT)
    tx, ty = -math.sin(a), -math.cos(a)
    s.arrow(px, py, px + 14 * tx, py + 14 * ty, stroke=NAVY, sw=0.6)
    s.arrow(px, py, px - 9 * math.cos(a), py + 9 * math.sin(a), stroke=ACCENT_DEEP, sw=0.6)
    s.text(px + 14 * tx - 1, py + 14 * ty - 1.6, "velocity v", size=5.2, weight=750, fill=NAVY, family="tight", anchor="middle")
    s.text(px - 9 * math.cos(a) - 1, py + 9 * math.sin(a) + 4.2, "pull to the centre", size=5, weight=750, fill=ACCENT_DEEP, family="tight")
    s.text(cx, cy + r + 6, "one lap: 2πr in time T", size=5.4, anchor="middle", weight=750, family="tight")
    s.text(60, 16, "v = 2πr ⁄ T", size=6, weight=800, family="serif")
    s.text(60, 24, "a = v² ⁄ r", size=6, weight=800, family="serif")
    return s


# ------------------------------------------------------------------ 8.3 an octave of the piano with frequencies
def piano() -> SVG:
    W, H = 174, 46
    s = SVG(W, H)
    whites = [("C", 40), ("D", 42), ("E", 44), ("F", 45), ("G", 47), ("A", 49), ("B", 51), ("C", 52)]
    kw = 20
    x0 = 7
    for i, (name, n) in enumerate(whites):
        x = x0 + i * kw
        hot = name == "A"
        s.rect(x, 4, kw - 0.8, 36, fill=TINT if hot else PAPER, stroke=INK, sw=0.4)
        fr = 440 * 2 ** ((n - 49) / 12)
        s.text(x + kw / 2, 33, name + ("4" if i < 7 else "5"), size=6.4, anchor="middle", weight=800, family="tight",
               fill=ACCENT_DEEP if hot else INK)
        s.text(x + kw / 2, 37.4, f"{fr:.2f} Hz", size=4.8, anchor="middle", family="tight", fill=INK2)
    for i in (0, 1, 3, 4, 5):
        x = x0 + (i + 1) * kw - 6
        s.rect(x, 4, 11, 20, fill=INK)
    s.text(W / 2, H - 0.6, "each semitone multiplies the frequency by the 12th root of 2; an octave doubles it", size=5, anchor="middle",
           fill=INK2, family="tight")
    return s


# ------------------------------------------------------------------ 8.3 the mains on an oscilloscope
def mains() -> SVG:
    W, H = 86, 46
    s = SVG(W, H)
    s.rect(0, 0, W, H, fill="#14212b", rx=2)
    for i in range(1, 8):
        s.line(4 + i * 10, 3, 4 + i * 10, H - 7, stroke="#2c4252", sw=0.25)
    for j in range(1, 4):
        s.line(4, 3 + j * 9, 84, 3 + j * 9, stroke="#2c4252", sw=0.25)
    ts = [i * 0.04 / 400 for i in range(401)]
    s.poly([(4 + t / 0.04 * 80, 21 - 15 * math.sin(2 * math.pi * 50 * t)) for t in ts], closed=False, stroke="#7CFC9A", sw=0.7)
    s.text(5, H - 2, "40 ms: two cycles of 50 Hz, peaks ±325 V", size=4.8, fill="#cfe", family="tight")
    return s


# ------------------------------------------------------------------ 8.4 light spreading through spheres
def spreading() -> SVG:
    W, H = 86, 56
    s = SVG(W, H)
    cx, cy = 10, 28
    for k, r in enumerate((10, 20, 30), start=1):
        s.path(f"M{f(cx + r * math.cos(math.radians(-38)))} {f(cy - r * math.sin(math.radians(-38)))} A{r} {r} 0 0 0 "
               f"{f(cx + r * math.cos(math.radians(38)))} {f(cy - r * math.sin(math.radians(38)))}", stroke=NAVY, sw=0.5)
        s.text(cx + r, cy + r * 0.78 + 4, f"{k} m", size=5, anchor="middle", fill=INK2, family="tight")
    for a in (-30, -15, 0, 15, 30):
        t = math.radians(a)
        s.line(cx, cy, cx + 36 * math.cos(t), cy - 36 * math.sin(t), stroke="#F2B705", sw=0.4)
    s.circle(cx, cy, 2.2, fill="#F2B705", stroke="none")
    # squares
    ox = 52
    for k, n in enumerate((1, 2, 3)):
        size = 4.6
        y0 = 6 + k * 16
        for i in range(n):
            for j in range(n):
                s.rect(ox + i * size, y0 + j * size * 3 / n, size - 0.4, size * 3 / n - 0.4, fill=ACCENT, opacity=0.9 / n)
        s.text(ox + 16, y0 + 5, f"{n} m: {n * n} square{'s' if n > 1 else ''},", size=5, weight=700, family="tight")
        s.text(ox + 16, y0 + 9.6, f"each 1⁄{n * n} as bright" if n > 1 else "full brightness", size=5, fill=INK2, family="tight")
    return s


# ------------------------------------------------------------------ 8.5 hydrogen orbitals rendered for the book
def hydrogen_png():
    out = ROOT / "assets" / "images" / "hydrogen-orbitals.png"
    N = 700
    panels = []
    for name in ("1s", "2p", "3d"):
        x = np.linspace(-1, 1, N)[None, :]
        z = np.linspace(1, -1, N)[:, None]
        if name == "1s":
            R = 5.0
            rr = np.sqrt(x * x + z * z) * R
            psi = np.exp(-rr)
        elif name == "2p":
            R = 12.0
            X, Z = x * R, z * R
            rr = np.sqrt(X * X + Z * Z)
            psi = Z * np.exp(-rr / 2)
        else:
            R = 26.0
            X, Z = x * R, z * R
            rr = np.sqrt(X * X + Z * Z) + 1e-12
            psi = (rr ** 2) * np.exp(-rr / 3) * (3 * (Z / rr) ** 2 - 1)
        dens = psi ** 2
        dens = dens / dens.max()
        v = np.clip(dens ** 0.5, 0, 1)
        img = np.zeros((N, N, 3))
        bg = np.array([11, 25, 40]) / 255
        hi = np.array([120, 220, 255]) / 255
        top = np.array([255, 255, 255]) / 255
        img = bg * (1 - v[..., None]) + hi * v[..., None]
        img = img * (1 - (v[..., None] ** 4)) + top * (v[..., None] ** 4)
        panels.append((img * 255).astype(np.uint8))
    gap = np.full((N, 20, 3), 251, dtype=np.uint8)
    full = np.concatenate([panels[0], gap, panels[1], gap, panels[2]], axis=1)
    Image.fromarray(full).save(out, optimize=True)
    print("hydrogen orbitals written", out)


# ------------------------------------------------------------------ 8.5 narrow and wide wave packets (uncertainty)
def packets() -> SVG:
    W, H = 86, 50
    s = SVG(W, H)
    xs = [-1 + i / 200 for i in range(401)]
    for row, (sig, k, lab) in enumerate(((0.12, 40, "pinned down in place: wavelength vague"), (0.5, 40, "spread out: wavelength sharp"))):
        y0 = 13 + row * 23
        s.line(3, y0, 83, y0, stroke=RULE, sw=0.25)
        pts = [(43 + 39 * x, y0 - 8 * math.exp(-x * x / (2 * sig * sig)) * math.cos(k * x)) for x in xs]
        s.poly(pts, closed=False, stroke=NAVY if row == 0 else ACCENT, sw=0.6)
        s.text(3, y0 + 9.6, lab, size=5, weight=700, fill=INK2, family="tight")
    return s


# ------------------------------------------------------------------ 8.6 a dent in space-time
def spacetime_grid() -> SVG:
    W, H = 86, 52
    s = SVG(W, H)
    cx, cy = 43, 22
    def depth(x, y):
        r = math.hypot(x, y)
        return 12 / (1 + (r / 7) ** 2)
    def proj(x, y):
        return cx + x + 0.35 * y, cy + 0.42 * y + depth(x, y) + 6
    for i in range(-30, 31, 5):
        s.poly([proj(i, j) for j in range(-30, 31)], closed=False, stroke=INK3, sw=0.3)
        s.poly([proj(j, i) for j in range(-30, 31)], closed=False, stroke=INK3, sw=0.3)
    bx, by = proj(0, 0)
    s.circle(bx, by - 3.4, 3.4, fill=ACCENT, stroke="none")
    s.text(bx, H - 1, "mass bends space-time; Einstein's equation says how much", size=4.8, anchor="middle", fill=INK2, family="tight")
    return s


# ------------------------------------------------------------------ 8.7 black-body curves
def blackbody() -> SVG:
    W, H = 86, 52
    s = SVG(W, H)
    h, c, k = 6.62607015e-34, 299792458, 1.380649e-23
    def B(lam, T):
        return 2 * h * c * c / lam ** 5 / (math.exp(h * c / (lam * k * T)) - 1)
    ch = Chart(s, 10, 4, 72, 38, (100, 2500), (0, 1.05))
    ch.grid(yticks=[0, 0.5, 1], xticks=[500, 1000, 1500, 2000, 2500], yfmt=lambda v: f"{v:g}", xfmt=str, size=5)
    # visible band
    s.rect(ch.X(380), ch.y0, ch.X(750) - ch.X(380), ch.h, fill="#F2B705", opacity=0.12, stroke="none")
    s.text(ch.X(565), ch.y0 + 3.4, "visible", size=4.6, anchor="middle", fill=INK2, family="tight")
    peak = B(2.897771955e-3 / 10000, 10000)
    for T, col in ((3000, PART_COLOURS[0]), (5772, ACCENT), (10000, NAVY)):
        xs = [100 + i * 6 for i in range(401)]
        ys = [B(x * 1e-9, T) / peak for x in xs]
        if T == 3000:
            ys = [y * 8 for y in ys]
        ch.line(xs, ys, stroke=col, sw=0.8)
        lam = 2.897771955e-3 / T * 1e9
        lab = f"{T:,} K" + (" (× 8)" if T == 3000 else "") + (": the Sun" if T == 5772 else "")
        ky = ch.y0 + {10000: 3, 5772: 7.6, 3000: 12.2}[T]          # a key in the empty top right corner
        s.line(ch.X(1150), ky - 0.9, ch.X(1150) + 4, ky - 0.9, stroke=col, sw=0.8)
        s.text(ch.X(1150) + 5.4, ky, lab, size=5, weight=750, fill=col, family="tight")
    ch.labels("wavelength (nm)", "brightness (relative)", size=5)
    return s


# ------------------------------------------------------------------ 8.8 a bicycle drivetrain
def bicycle() -> SVG:
    W, H = 86, 50
    s = SVG(W, H)
    wx, wy, wr = 62, 24, 20
    s.circle(wx, wy, wr, stroke=INK, sw=1.2)
    for a in range(0, 360, 30):
        t = math.radians(a)
        s.line(wx, wy, wx + wr * math.cos(t), wy + wr * math.sin(t), stroke=INK3, sw=0.2)
    cr, sr = 9, 3.2
    cxr, cyr = 24, 34
    s.circle(cxr, cyr, cr, stroke=ACCENT, sw=0.8)
    s.circle(wx, wy, sr, stroke=ACCENT, sw=0.8)
    s.line(cxr, cyr - cr, wx, wy - sr, stroke=INK2, sw=0.4)
    s.line(cxr, cyr + cr, wx, wy + sr, stroke=INK2, sw=0.4)
    s.line(cxr, cyr, cxr + 7, cyr + 8, stroke=INK, sw=0.9)
    s.text(cxr, cyr + cr + 5, "48 teeth", size=5, anchor="middle", weight=750, fill=ACCENT_DEEP, family="tight")
    s.text(wx, wy + 1.6, "16", size=4.6, anchor="middle", weight=800, fill=ACCENT_DEEP, family="tight")
    s.text(wx, wy + wr + 5, "wheel 0.67 m across", size=5, anchor="middle", fill=INK2, family="tight")
    return s


# ------------------------------------------------------------------ 8.8 the best can: surface area against radius for 330 ml
def can_curve() -> SVG:
    W, H = 86, 48
    s = SVG(W, H)
    V = 330.0
    ch = Chart(s, 11, 4, 70, 34, (2, 7), (240, 420))
    ch.grid(yticks=[250, 300, 350, 400], xticks=[2, 3, 4, 5, 6, 7], yfmt=str, xfmt=str, size=5)
    xs = [2 + i * 0.025 for i in range(201)]
    ch.line(xs, [2 * math.pi * r * r + 2 * V / r for r in xs], stroke=NAVY, sw=0.8)
    ro = (V / (2 * math.pi)) ** (1 / 3)
    ao = 2 * math.pi * ro * ro + 2 * V / ro
    s.dot(ch.X(ro), ch.Y(ao), 1.2, fill=ACCENT)
    s.line(ch.X(ro), ch.Y(ao) - 2, ch.X(ro), ch.Y(ao) - 7.6, stroke=ACCENT, sw=0.25)
    s.text(ch.X(ro), ch.Y(ao) - 8.8, f"r = {ro:.2f} cm: height = width", size=5, anchor="middle", weight=750, fill=ACCENT_DEEP, family="tight")
    ch.labels("radius (cm)", "metal needed (cm²)", size=5)
    return s


# ------------------------------------------------------------------ 8.9 Eratosthenes: shadows and the Earth's centre
def eratosthenes() -> SVG:
    W, H = 86, 65
    s = SVG(W, H)
    cx, cy, R = 36, 41.5, 19
    s.circle(cx, cy, R, fill="#cfe0ea", stroke=NAVY, sw=0.5)
    a1, a2 = math.radians(90), math.radians(90 + 18)        # angle exaggerated for clarity
    p1 = (cx + R * math.cos(a1), cy - R * math.sin(a1))
    p2 = (cx + R * math.cos(a2), cy - R * math.sin(a2))
    s.line(cx, cy, p1[0], p1[1] - 6, stroke=INK, sw=0.4)
    s.line(cx, cy, p2[0] + 6 * math.cos(a2), p2[1] - 6 * math.sin(a2), stroke=INK, sw=0.4)
    s.path(f"M{f(cx)} {f(cy - 8)} A8 8 0 0 0 {f(cx + 8 * math.cos(a2))} {f(cy - 8 * math.sin(a2))}", stroke=ACCENT, sw=0.6)
    s.text(cx + 1.6, cy - 8, "7.2°", size=5.4, weight=800, fill=ACCENT_DEEP, family="tight")
    for k in range(-2, 3):                                  # parallel rays, straight down on Syene
        s.arrow(cx + 8 * k, 2, cx + 8 * k, 11.5, stroke="#E0A800", sw=0.4)
    s.text(p1[0] + 2, p1[1] - 3, "Syene: no shadow", size=5, weight=750, family="tight")
    s.text(p2[0] - 3.4, p2[1] - 5, "Alexandria", size=5, anchor="end", weight=750, family="tight")
    s.text(p2[0] - 3.4, p2[1] - 1, "shadow 7.2°", size=5, anchor="end", fill=ACCENT_DEEP, weight=700, family="tight")
    s.text(56, 6, "sunlight:", size=5.2, weight=700, family="tight", fill="#A57900")
    s.text(56, 10, "parallel rays", size=5.2, family="tight", fill="#A57900")
    s.text(cx, H - 0.6, "angle drawn larger than life", size=4.6, anchor="middle", fill=INK3, family="tight")
    return s


# ------------------------------------------------------------------ 8.10 raindrop shapes by size (after USGS)
def raindrops() -> SVG:
    W, H = 86, 36
    s = SVG(W, H)
    shapes = [("under 1 mm", 0), ("about 2 mm", 0.25), ("about 3 mm", 0.45), ("over 4.5 mm", 1)]
    for i, (lab, flat) in enumerate(shapes):
        x = 10 + i * 21
        y = 16
        r = 4 + i * 1.6
        if flat < 1:
            s.path(f"M{f(x - r)} {f(y)} A{f(r)} {f(r * (1 - 0.3 * flat))} 0 0 1 {f(x + r)} {f(y)} "
                   f"Q{f(x)} {f(y + r * (1 - flat) * 0.95)} {f(x - r)} {f(y)} Z" if flat else f"M{f(x - r)} {f(y)} A{r} {r} 0 1 1 {f(x + r)} {f(y)} A{r} {r} 0 1 1 {f(x - r)} {f(y)} Z",
                   fill="#9fc3d9", stroke=NAVY, sw=0.4)
        else:
            s.path(f"M{f(x - r)} {f(y + 2)} Q{f(x)} {f(y - r * 1.4)} {f(x + r)} {f(y + 2)} Q{f(x)} {f(y - r * 0.3)} {f(x - r)} {f(y + 2)} Z",
                   fill="#9fc3d9", stroke=NAVY, sw=0.4)
        s.text(x, H - 6, lab, size=5, anchor="middle", weight=700, family="tight")
        s.text(x, H - 1.6, ["sphere", "bun", "flatter bun", "parachute: splits"][i], size=4.6, anchor="middle", fill=INK2, family="tight")
    return s


# ------------------------------------------------------------------ 8.11 sinuosity of a meandering river
def sinuosity() -> SVG:
    W, H = 86, 40
    s = SVG(W, H)
    pts = []
    for i in range(401):
        t = i / 400
        x = 6 + 74 * t + 3.6 * math.sin(4 * 2 * math.pi * t)
        y = 20 + 6.6 * math.sin(4 * 2 * math.pi * t + 1.2)
        pts.append((x, y))
    L = sum(math.dist(pts[i], pts[i + 1]) for i in range(400))
    D = math.dist(pts[0], pts[-1])
    s.poly(pts, closed=False, stroke="#3d7fb0", sw=1.1)
    s.line(pts[0][0], pts[0][1], pts[-1][0], pts[-1][1], stroke=ACCENT, sw=0.5, stroke_dasharray="1.2 0.8")
    s.text(W / 2, H - 1, f"along the river {L:.0f} mm, straight across {D:.0f} mm: sinuosity {L / D:.2f}", size=5, anchor="middle",
           weight=700, family="tight")
    print("drawn sinuosity", L / D)
    return s


# ------------------------------------------------------------------ 8.12 the Great Pyramid's seked triangle
def seked() -> SVG:
    W, H = 86, 46
    s = SVG(W, H)
    u = 5
    bx, by = 8, 40
    s.path(f"M{bx} {by} L{bx + 11 * u} {by} L{bx + 5.5 * u} {by - 7 * u} Z", fill="#e8d5a5", stroke=INK, sw=0.5)
    s.line(bx + 5.5 * u, by, bx + 5.5 * u, by - 7 * u, stroke=INK2, sw=0.35, stroke_dasharray="1 0.7")
    s.text(bx + 2.75 * u, by + 4.2, "5½ palms", size=5, anchor="middle", weight=700, family="tight")
    s.text(bx + 5.5 * u + 1.4, by - 3.5 * u, "7 palms", size=5, weight=700, family="tight")
    s.text(bx + 5.5 * u + 1.4, by - 3.5 * u + 4, "(1 cubit)", size=4.6, fill=INK2, family="tight")
    s.text(70, 10, "perimeter ÷ height", size=5, weight=700, family="tight", anchor="middle")
    s.text(70, 16, "= 4 × 11 ⁄ 7", size=5.6, weight=800, family="serif", anchor="middle")
    s.text(70, 22, "= 6.2857…", size=5.6, weight=800, family="serif", anchor="middle", fill=ACCENT_DEEP)
    s.text(70, 28, "2π = 6.2832…", size=5.2, family="serif", anchor="middle", fill=INK2)
    return s


# ------------------------------------------------------------------ 8.12 the sunflower model: seeds at the golden angle
def golden_spiral() -> SVG:
    W, H = 86, 68
    s = SVG(W, H)
    cx, cy = 43, 32
    ga = math.pi * (3 - math.sqrt(5))
    for n in range(1, 500):
        r = 1.35 * math.sqrt(n)
        a = n * ga
        s.circle(cx + r * math.cos(a), cy + r * math.sin(a), 0.75 + 0.012 * math.sqrt(n) * 10 / 10, fill=PART_COLOURS[1] if n % 21 == 0 else "#7a5a1e",
                 stroke="none")
    s.text(cx, H - 0.6, "each new seed turns 137.5°, the golden angle", size=5, anchor="middle", fill=INK2, family="tight")
    return s


# ------------------------------------------------------------------ 8.3 harmonics of a vibrating string
def harmonics() -> SVG:
    W, H = 86, 60
    s = SVG(W, H)
    xs = [i / 200 for i in range(201)]
    for n in range(1, 5):
        y0 = 8 + (n - 1) * 13.5
        s.line(14, y0, 80, y0, stroke=RULE, sw=0.25)
        for sign, op in ((1, 1.0), (-1, 0.35)):
            s.poly([(14 + 66 * x, y0 - sign * 4.6 * math.sin(n * math.pi * x)) for x in xs], closed=False, stroke=ACCENT if n == 1 else NAVY,
                   sw=0.6, opacity=op)
        s.dot(14, y0, 0.8, fill=INK); s.dot(80, y0, 0.8, fill=INK)
        s.text(12, y0 + 1.6, f"{110 * n} Hz", size=5, anchor="end", weight=750, family="tight")
    s.text(47, H - 0.8, "a string fixed at both ends: whole numbers of half-waves", size=4.8, anchor="middle", fill=INK2, family="tight")
    return s


# ------------------------------------------------------------------ 8.9 the sieve of Eratosthenes, 1 to 100
def sieve() -> SVG:
    W, H = 86, 86
    s = SVG(W, H)
    c = 8.3
    ox, oy = 1.5, 1.5
    prime = [True] * 101
    prime[0] = prime[1] = False
    for p in range(2, 11):
        if prime[p]:
            for m in range(p * p, 101, p):
                prime[m] = False
    for n in range(1, 101):
        r, k = divmod(n - 1, 10)
        x, y = ox + k * c, oy + r * c
        s.rect(x, y, c - 0.5, c - 0.5, fill=ACCENT if prime[n] else TINT, stroke="none", rx=0.6)
        s.text(x + (c - 0.5) / 2, y + c / 2 + 1.2, str(n), size=5.4, anchor="middle", weight=750 if prime[n] else 500,
               fill="#ffffff" if prime[n] else INK2, family="tight")
    print("primes to 100:", sum(prime))
    return s


if __name__ == "__main__":
    pendulum_phase().save("p8-pendulum.svg")
    period_length().save("p8-period-length.svg")
    period_amplitude().save("p8-period-amplitude.svg")
    kepler_plot().save("p8-kepler.svg")
    circular_motion().save("p8-circular.svg")
    piano().save("p8-piano.svg")
    mains().save("p8-mains.svg")
    spreading().save("p8-spreading.svg")
    hydrogen_png()
    packets().save("p8-packets.svg")
    spacetime_grid().save("p8-spacetime.svg")
    blackbody().save("p8-blackbody.svg")
    bicycle().save("p8-bicycle.svg")
    can_curve().save("p8-can.svg")
    eratosthenes().save("p8-eratosthenes.svg")
    raindrops().save("p8-raindrops.svg")
    sinuosity().save("p8-sinuosity.svg")
    seked().save("p8-seked.svg")
    golden_spiral().save("p8-golden.svg")
    harmonics().save("p8-harmonics.svg")
    sieve().save("p8-sieve.svg")
