"""Cover art: the first decimals of pi as a chord diagram.

The circle is split into ten arcs, one per digit 0-9, coloured with the ten part colours.
Each decimal is joined to the next one by a curve through the middle of the circle, so the
picture is literally drawn by pi. Every line can be traced back to a pair of consecutive decimals.
"""
import math
from pathlib import Path

from lib import PART_COLOURS, SVG, f

DIGITS = (Path(__file__).resolve().parents[1] / "data" / "pi-digits.txt").read_text().strip()


def chord_art(n: int = 2000, size: float = 180.0, label_colour: str = "#ffffff") -> SVG:
    s = SVG(size, size)
    c = size / 2
    R = size * 0.43
    gap = math.radians(2.2)
    span = (2 * math.pi - 10 * gap) / 10
    start = [-math.pi / 2 + gap / 2 + k * (span + gap) for k in range(10)]
    # how many times each digit occurs, to spread its line ends along its arc
    used = [0] * 10
    count = [DIGITS[:n + 1].count(str(d)) for d in range(10)]

    def end(d):
        frac = (used[d] + 0.5) / (count[d] + 1)
        used[d] += 1
        a = start[d] + span * frac
        return c + R * math.cos(a), c + R * math.sin(a)

    seq = [int(ch) for ch in DIGITS[: n + 1]]
    paths = {d: [] for d in range(10)}
    prev = end(seq[0])
    for i in range(1, len(seq)):
        a, b = seq[i - 1], seq[i]
        cur = end(b)
        # control point pulled towards the centre: the closer the digits, the shallower the curve
        mx, my = (prev[0] + cur[0]) / 2, (prev[1] + cur[1]) / 2
        k = 0.18
        qx, qy = c + (mx - c) * k, c + (my - c) * k
        paths[a].append(f"M{f(prev[0])} {f(prev[1])}Q{f(qx)} {f(qy)} {f(cur[0])} {f(cur[1])}")
        prev = cur
    for d in range(10):
        s.path("".join(paths[d]), stroke=PART_COLOURS[d], sw=0.16, opacity=0.55, fill="none")
    # the ten coloured arcs and their digits
    for d in range(10):
        a0, a1 = start[d], start[d] + span
        r2 = R + 2.2
        s.path(f"M{f(c + r2 * math.cos(a0))} {f(c + r2 * math.sin(a0))} A{f(r2)} {f(r2)} 0 0 1 {f(c + r2 * math.cos(a1))} {f(c + r2 * math.sin(a1))}",
               stroke=PART_COLOURS[d], sw=2.2, fill="none", stroke_linecap="butt")
        am = (a0 + a1) / 2
        r3 = R + 8.6
        s.text(c + r3 * math.cos(am), c + r3 * math.sin(am) + 2.2, str(d), size=17, anchor="middle",
               weight=700, family="serif", fill=label_colour)
    return s


if __name__ == "__main__":
    chord_art().save("cover-chords.svg")
    chord_art(n=600, size=120, label_colour="var(--ink)").save("chords-600.svg")
    print("cover art written")
