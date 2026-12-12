"""The 'pi walk': one step per decimal of pi; digit d points in direction d x 36 degrees.

Colour changes every 1,000 steps (from the part accent to navy) so the reader can follow the path.
"""
import math
from pathlib import Path

from lib import SVG, f

DIGITS = (Path(__file__).resolve().parents[1] / "data" / "pi-digits.txt").read_text().strip()


def mix(c1, c2, t):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(a, b))


def walk(n=10000, W=182.0, H=230.0, start_col="#F08A4B", end_col="#18233D"):
    x = y = 0.0
    pts = [(0.0, 0.0)]
    for ch in DIGITS[:n]:
        a = math.radians(int(ch) * 36)
        x += math.cos(a)
        y -= math.sin(a)
        pts.append((x, y))
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    minx, maxx, miny, maxy = min(xs), max(xs), min(ys), max(ys)
    sc = min((W - 8) / (maxx - minx), (H - 8) / (maxy - miny))
    ox = (W - (maxx - minx) * sc) / 2 - minx * sc
    oy = (H - (maxy - miny) * sc) / 2 - miny * sc
    s = SVG(W, H)
    chunk = 1000
    for k in range(0, n, chunk):
        seg = pts[k:k + chunk + 1]
        col = mix(start_col, end_col, k / max(1, n - chunk))
        d = "M" + " L".join(f"{f(ox + px * sc)} {f(oy + py * sc)}" for px, py in seg)
        s.path(d, stroke=col, sw=0.32, opacity=0.9)
    sx, sy = ox, oy
    s.circle(sx, sy, 2.0, fill="#FFFDF9", stroke=start_col, sw=0.8)
    ex, ey = ox + pts[-1][0] * sc, oy + pts[-1][1] * sc
    s.circle(ex, ey, 2.0, fill=end_col, stroke="#FFFDF9", sw=0.6)
    s.text(sx + 3.4, sy - 2.6, "start", size=8, weight=700, fill=start_col, family="tight")
    s.text(ex + 3.4, ey + 3.6, "step 10,000", size=8, weight=700, fill=end_col, family="tight")
    return s, sc


def compass() -> SVG:
    """Key: the ten directions."""
    s = SVG(30, 30)
    c, r = 15, 9.5
    for d in range(10):
        a = math.radians(d * 36)
        s.arrow(c, c, c + r * math.cos(a), c - r * math.sin(a), stroke="var(--ink-2)", sw=0.3, head=1.2)
        s.text(c + (r + 3.2) * math.cos(a), c - (r + 3.2) * math.sin(a) + 1.1, str(d), size=7, anchor="middle",
               weight=700, family="serif")
    return s


if __name__ == "__main__":
    w, sc = walk()
    w.save("walk-10000.svg")
    compass().save("walk-compass.svg")
    print(f"pi walk written (scale {sc:.3f} mm per step)")
