"""Diagrams for Part 9 (pi and people)."""
import math
from pathlib import Path

from lib import (ACCENT, ACCENT_DEEP, INK, INK2, INK3, NAVY, PAPER, PART_COLOURS, RULE, TINT, TINT2,
                 SVG, Chart, f)

DIGITS = (Path(__file__).resolve().parents[1] / "data" / "pi-digits.txt").read_text().strip()


# ------------------------------------------------------------------ 9.2 memory records
def memory_records() -> SVG:
    W, H = 174, 58
    s = SVG(W, H)
    rows = [("Hiroyuki Goto, 1995", 42195, "Guinness record then", NAVY),
            ("Daniel Tammet, 2004", 22514, "European record, Oxford", NAVY),
            ("Lu Chao, 2005", 67890, "Guinness record then", NAVY),
            ("Rajveer Meena, 2015", 70000, "Guinness record today", ACCENT),
            ("Suresh Kumar Sharma, 2015", 70030, "Pi World Ranking List", PART_COLOURS[1]),
            ("Akira Haraguchi, 2006", 100000, "claimed, never ratified", INK3)]
    x0, x1 = 50, 160
    X = lambda v: x0 + v / 100000 * (x1 - x0)
    for i, (who, v, note, col) in enumerate(rows):
        y = 4 + i * 8.6
        s.text(x0 - 1.6, y + 3.4, who, size=5.6, anchor="end", weight=750, family="tight")
        s.rect(x0, y, X(v) - x0, 5, fill=col, opacity=0.9 if col != INK3 else 0.5,
               stroke_dasharray="1 0.6" if col == INK3 else None)
        s.text(X(v) + 1.4, y + 3.6, f"{v:,}", size=5.6, weight=800, family="tight", fill=INK)
        s.text(X(v) + 1.4 + 11, y + 3.6, note, size=4.8, fill=INK2, family="tight")
    s.text(x0, H - 0.6, "decimal places recited from memory", size=5, fill=INK2, family="tight")
    return s


# ------------------------------------------------------------------ 9.6 TeX's version numbers converge to pi
def tex_versions() -> SVG:
    W, H = 74, 72
    s = SVG(W, H)
    vers = ["3", "3.1", "3.14", "3.141", "3.1415", "3.14159", "3.141592", "3.1415926", "3.14159265", "3.141592653"]
    for i, v in enumerate(vers):
        y = 6.2 + i * 6.1
        last = i == len(vers) - 1
        w = 18 + len(v) * 3.3
        s.rect(2, y - 4.3, w, 5.4, fill=ACCENT if last else TINT, rx=0.8)
        s.text(4, y, "TeX " + v, size=7.4, family="mono", weight=800 if last else 600,
               fill="#ffffff" if last else INK)
    s.text(2, H - 1.2, "one more digit with each round of fixes", size=6.2, fill=INK2, family="tight")
    return s


# ------------------------------------------------------------------ 9.5 the first decimals as a melody
def pi_melody() -> SVG:
    W, H = 174, 36
    s = SVG(W, H)
    # stave
    top = 8
    gap = 2.2
    for k in range(5):
        s.line(10, top + k * gap, 172, top + k * gap, stroke=INK2, sw=0.25)
    s.text(4, top + 4 * gap + 1, "𝄞", size=24, fill=INK)
    # mapping: 1..9 -> C4 D E F G A B C5 D5 ; 0 -> rest
    # staff positions in half-gaps from the bottom line (E4 = 0)
    pos = {1: -2, 2: -1, 3: 0, 4: 1, 5: 2, 6: 3, 7: 4, 8: 5, 9: 6}
    digs = "3" + DIGITS[:39]
    x = 18
    for i, ch in enumerate(digs):
        d = int(ch)
        if d == 0:
            s.rect(x - 1, top + gap * 1.5, 2.2, 1.2, fill=INK)
        else:
            p = pos[d]
            y = top + 4 * gap - p * gap / 2
            if p <= -2:
                s.line(x - 2.2, top + 5 * gap, x + 2.2, top + 5 * gap, stroke=INK2, sw=0.25)
            s.path(f"M{f(x - 1.3)} {f(y)} a1.3 0.95 -20 1 0 2.6 0 a1.3 0.95 -20 1 0 -2.6 0 Z", fill=ACCENT if i == 0 else INK)
            s.line(x + 1.2, y, x + 1.2, y - 6.5, stroke=INK, sw=0.3)
        s.text(x, top + 5 * gap + 6.4, ch, size=4.8, anchor="middle", family="mono", fill=ACCENT_DEEP if i == 0 else INK2)
        x += 3.9
    s.text(10, H - 0.6, "1 = C, 2 = D, 3 = E, … 8 = C an octave up, 9 = D; 0 = a rest", size=4.8, fill=INK2, family="tight")
    return s


# ------------------------------------------------------------------ 9.4 Sagan's Contact: a circle hidden in the digits
def sagan_circle() -> SVG:
    N = 23
    c = 3.05
    W = H = N * c + 4
    s = SVG(W, H)
    s.rect(0.5, 0.5, W - 1, H - 1, fill=TINT, rx=1)
    mid = (N - 1) / 2
    R = 8.2
    for i in range(N):
        for j in range(N):
            d = math.hypot(i - mid, j - mid)
            one = abs(d - R) < 0.62
            s.text(2 + c / 2 + j * c, 2 + c * 0.78 + i * c, "1" if one else "0", size=6.2 if one else 5.6,
                   anchor="middle", family="mono", weight=800 if one else 400,
                   fill=ACCENT_DEEP if one else INK3)
    return s


# ------------------------------------------------------------------ 9.5 the decimals Kate Bush sings
def kate_bush() -> SVG:
    cols, cw, rh = 20, 4.1, 5.4
    rows = 7
    W, H = cols * cw + 2, rows * rh + 12
    s = SVG(W, H)
    for k in range(137):
        r, q = divmod(k, cols)
        x, y = 1 + q * cw + cw / 2, 4.6 + r * rh
        skipped = 78 <= k < 100
        if skipped:
            s.rect(x - cw / 2 + 0.2, y - 3.6, cw - 0.4, 4.8, fill=TINT2)
        s.text(x, y, DIGITS[k], size=7, anchor="middle", family="mono", weight=500 if skipped else 700,
               fill=INK3 if skipped else INK)
    y = 4.6 + rows * rh + 2.4
    s.rect(1, y - 3, 4, 4, fill=TINT2)
    s.text(6.6, y, "decimals 79 to 100: left out of the song", size=5.2, family="tight", fill=INK2)
    s.text(1, y + 5.6, "sung: decimals 1 to 78 and 101 to 137, 115 in all", size=5.2, family="tight", fill=INK2)
    return s


# ------------------------------------------------------------------ 9.5 digits as colour: the first 400 digits
def digit_art() -> SVG:
    n, c, g = 20, 3.7, 0.35
    W = n * c
    H = n * c + 9
    s = SVG(W, H)
    digs = "3" + DIGITS[:n * n - 1]
    for k, ch in enumerate(digs):
        r, q = divmod(k, n)
        s.rect(q * c + g / 2, r * c + g / 2, c - g, c - g, fill=PART_COLOURS[int(ch)], rx=0.35)
    y = n * c + 3.2
    w = W / 10
    for d in range(10):
        s.rect(d * w + 0.6, y, 3.2, 3.2, fill=PART_COLOURS[d], rx=0.35)
        s.text(d * w + 4.6, y + 2.7, str(d), size=6.4, family="mono", weight=700, fill=INK)
    return s


if __name__ == "__main__":
    memory_records().save("p9-memory.svg")
    tex_versions().save("p9-tex.svg")
    pi_melody().save("p9-melody.svg")
    sagan_circle().save("p9-sagan.svg")
    kate_bush().save("p9-katebush.svg")
    digit_art().save("p9-digitart.svg")
