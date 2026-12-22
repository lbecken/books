"""Diagrams for Part 6 (The Digit Hunters, 1945 - today)."""
import math
from pathlib import Path

import mpmath

from lib import (ACCENT, ACCENT_DEEP, INK, INK2, INK3, NAVY, PAPER, PART_COLOURS, RULE, TINT, TINT2,
                 SVG, Chart, f)

DIGITS = (Path(__file__).resolve().parents[1] / "data" / "pi-digits.txt").read_text().strip()   # decimals only

# The record table (research 01 §12): (year as a decimal, decimals, label or None)
RECORDS = [
    (1949.7, 2037, "ENIAC"), (1954.9, 3089, "NORC"), (1958.0, 10000, None), (1959.5, 16167, None),
    (1961.6, 100265, "IBM 7090"), (1966.1, 250000, None), (1967.1, 500000, None), (1973.4, 1001250, "CDC 7600: a million"),
    (1983.0, 16.7e6, None), (1985.9, 17526200, None), (1986.1, 29360111, None), (1988.0, 201326551, None),
    (1989.6, 1011196691, "Chudnovskys: a billion"), (1989.9, 1073741799, None), (1991.6, 2.26e9, None), (1994.4, 4.044e9, None),
    (1995.8, 6.44e9, None), (1997.0, 51.5e9, None), (1999.7, 206158430000, None), (2002.9, 1241100000000, "Kanada: a trillion"),
    (2009.6, 2576980370000, None), (2009.99, 2699999990000, "Bellard, desktop PC"), (2010.6, 5e12, None), (2011.8, 10000000000050, None),
    (2013.99, 12100000000050, None), (2014.8, 13.3e12, None), (2016.9, 22459157718361, None), (2019.05, 31415926535897, "Iwao, Google Cloud"),
    (2020.1, 50e12, None), (2021.6, 62831853071796, None), (2022.2, 100e12, None), (2024.2, 105e12, None), (2024.4, 202112290000000, None),
    (2025.25, 300e12, None), (2025.88, 314e12, "314 trillion"),
]


# ------------------------------------------------------------------ the record since 1949, log scale
def record_chart() -> SVG:
    W, H = 174, 92
    s = SVG(W, H)
    ch = Chart(s, 16, 6, 152, 74, (1945, 2030), (3, 15), ylog=False)
    yt = list(range(3, 16, 3))
    names = {3: "thousand", 6: "million", 9: "billion", 12: "trillion", 15: "quadrillion"}
    ch.grid(yticks=yt, xticks=[1950, 1960, 1970, 1980, 1990, 2000, 2010, 2020], yfmt=lambda v: "10" + str(v).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")), xfmt=str, size=5.8)
    for v in yt[1:]:
        s.text(ch.x0 + 1, ch.Y(v) - 1, names[v], size=5, fill=INK2, weight=600)
    # least-squares trend line
    xs = [r[0] for r in RECORDS]; ys = [math.log10(r[1]) for r in RECORDS]
    n = len(xs); mx = sum(xs) / n; my = sum(ys) / n
    sl = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    b = my - sl * mx
    s.line(ch.X(1947), ch.Y(sl * 1947 + b), ch.X(2028), ch.Y(sl * 2028 + b), stroke=ACCENT, sw=0.4, stroke_dasharray="1.6 1", opacity=0.8)
    pts = [(ch.X(x), ch.Y(math.log10(v))) for x, v, _ in RECORDS]
    s.poly(pts, closed=False, stroke=NAVY, sw=0.45)
    place = {"ENIAC": (1.6, -1.6, "start"), "NORC": (1.6, 3.6, "start"), "IBM 7090": (-1.6, -1.8, "end"),
             "CDC 7600: a million": (1.6, 3.8, "start"), "Chudnovskys: a billion": (-1.8, -1.6, "end"),
             "Kanada: a trillion": (-1.8, -1.6, "end"), "Bellard, desktop PC": (1.6, 4.2, "start"),
             "Iwao, Google Cloud": (-1.8, -2.0, "end"), "314 trillion": (-1.8, -2.6, "end")}
    for (x, v, lab), (px, py) in zip(RECORDS, pts):
        s.dot(px, py, 0.95 if lab else 0.65, fill=ACCENT if lab else NAVY)
        if lab:
            dx, dy, anc = place[lab]
            s.text(px + dx, py + dy, lab, size=5.6, anchor=anc, weight=750, family="tight", fill=INK)
    s.text(ch.x0 + ch.w, ch.y0 + ch.h + 9.6, "year of the record", size=5.6, anchor="end", fill=INK2)
    s.text(ch.X(1996), ch.Y(sl * 1996 + b) + 7.6, f"trend: ×{10 ** (10 * sl):.0f} every ten years", size=5.8, weight=750,
           fill=ACCENT_DEEP, family="tight")
    print(f"record trend: x{10 ** (10 * sl):.1f} per decade, doubling every {math.log10(2) / sl:.2f} years")
    return s


# ------------------------------------------------------------------ an 80-column punched card carrying pi
def punched_card() -> SVG:
    W, H = 174, 77
    s = SVG(W, H)
    cw, ch_ = 172, 75.8
    s.path(f"M1 {f(7)} L8 1 L{f(cw + 1)} 1 L{f(cw + 1)} {f(ch_ + 1)} L1 {f(ch_ + 1)} Z", fill="#F4E9C8", stroke="#C9B783", sw=0.35)
    text = "3.14159265358979323846264338327950288419716939937510"
    cols = 80
    x0, colw = 6.5, (cw - 9) / cols
    rows = ["12", "11", "0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
    y0, rowh = 13.5, 5.15
    # printed row digits in every column (as on a real card), small and faint
    for r, lab in enumerate(rows[2:], start=2):
        y = y0 + r * rowh
        for c in range(cols):
            s.text(x0 + c * colw + colw / 2, y + 1.1, lab, size=3.1, anchor="middle", fill="#B9A672", family="mono")
    # the punches: digits punch their row; the point is the 11-8-3 style? keep it simple: '.' = 12-3-8
    for c, chx in enumerate(text[:cols]):
        x = x0 + c * colw + colw / 2
        holes = [int(chx) + 2] if chx.isdigit() else [0, 5, 10]
        for r in holes:
            y = y0 + r * rowh
            s.rect(x - colw * 0.32, y - 1.5, colw * 0.64, 3.0, fill=NAVY)
        s.text(x, 7.4, chx, size=4.6, anchor="middle", family="mono", fill=INK, weight=600)
    s.text(cw - 1, ch_ - 1.6, "80 columns × 12 rows: one character per column", size=4.6, anchor="end", fill="#8C7A45", weight=600)
    return s


# ------------------------------------------------------------------ how long it took: then and now (log scale)
def then_now() -> SVG:
    W, H = 86, 50
    s = SVG(W, H)
    rows = [("ENIAC, 1949", "2,037 decimals", 70 * 3600, "70 hours"),
            ("IBM 7090, 1961", "100,265 decimals", 8 * 3600 + 43 * 60, "8 h 43 min"),
            ("a laptop today", "2,037 decimals", 0.001, "0.001 s"),
            ("a laptop today", "100,265 decimals", 0.02, "0.02 s")]
    x0, x1 = 30, 84
    lo, hi = -3.5, 7.2
    X = lambda v: x0 + (math.log10(v) - lo) / (hi - lo) * (x1 - x0)
    for i, (who, what, t, lab) in enumerate(rows):
        y = 4 + i * 11
        s.text(x0 - 1.6, y + 2.6, who, size=5.8, anchor="end", weight=750, family="tight")
        s.text(x0 - 1.6, y + 5.8, what, size=5, anchor="end", fill=INK2, family="tight")
        col = NAVY if i < 2 else ACCENT
        s.rect(x0, y, max(X(t) - x0, 0.6), 6, fill=col)
        s.text(X(t) + 1.2, y + 4.2, lab, size=5.6, weight=750, family="tight")
    for v, lab in [(1e-3, "0.001 s"), (1, "1 s"), (3600, "1 h"), (3.6e5, "100 h")]:
        s.line(X(v), 3, X(v), 46, stroke=RULE, sw=0.25)
        s.text(X(v), 49.4, lab, size=4.8, anchor="middle", fill=INK2)
    return s


# ------------------------------------------------------------------ terms needed for a million decimals
def terms_million() -> SVG:
    W, H = 86, 44
    s = SVG(W, H)
    per = [("Machin (1706)", 2 * math.log10(5), INK3), ("Ramanujan (1914)", math.log10(396 ** 4 / 256), ACCENT),
           ("Chudnovsky (1988)", math.log10(640320 ** 3 / 1728), NAVY)]
    x0, x1 = 30, 80
    hi = 6.0
    X = lambda v: x0 + math.log10(v) / hi * (x1 - x0)
    for i, (lab, dpt, col) in enumerate(per):
        terms = 1e6 / dpt
        y = 4 + i * 11
        s.text(x0 - 1.6, y + 2.8, lab, size=5.8, anchor="end", weight=750, family="tight")
        s.text(x0 - 1.6, y + 6, f"{dpt:.1f} decimals a term", size=4.8, anchor="end", fill=INK2, family="tight")
        s.rect(x0, y, X(terms) - x0, 6, fill=col)
        s.text(X(terms) + 1.2, y + 4.2, f"{round(terms, -3):,.0f}", size=5.6, weight=750, family="tight")
        print(lab, dpt, terms)
    for v, lab in [(10, "10"), (1000, "1,000"), (1e5, "100,000")]:
        s.line(X(v), 2, X(v), 37, stroke=RULE, sw=0.25)
        s.text(X(v), 40.6, lab, size=4.8, anchor="middle", fill=INK2)
    s.text(x0, 44, "terms needed for a million decimals (log scale)", size=4.8, fill=INK2)
    return s


# ------------------------------------------------------------------ e^(pi sqrt 163): almost a whole number
def m_zero() -> SVG:
    """A drawn impression of the Chudnovskys' home-built machine in a Manhattan flat."""
    W, H = 86, 70
    s = SVG(W, H)
    # room
    s.rect(0, 0, W, H, fill=TINT)
    s.rect(0, 56, W, 14, fill="#d9d4c7")
    # window with city
    s.rect(56, 8, 24, 26, fill="#cfe0ea", stroke=INK2, sw=0.5)
    for i, (bx, bh) in enumerate([(57, 12), (61, 18), (66, 9), (70, 15), (75, 20)]):
        s.rect(bx, 34 - bh, 4, bh, fill="#9fb4c2")
    s.line(68, 8, 68, 34, stroke=INK2, sw=0.4); s.line(56, 21, 80, 21, stroke=INK2, sw=0.4)
    # the machine: a tall open frame of boards with cables
    s.rect(12, 14, 26, 44, fill="#2b3445", rx=1)
    for k in range(7):
        y = 17 + k * 5.6
        s.rect(14, y, 22, 3.8, fill="#3f8f5a" if k % 2 else "#4aa36a", stroke="#1d2430", sw=0.2)
        for j in range(5):
            s.rect(15 + j * 4.2, y + 0.9, 2.4, 1.8, fill="#1d2430")
        s.circle(35, y + 1.9, 0.5, fill="#ffd24a", stroke="none")
    for k in range(5):
        s.path(f"M38 {f(20 + k * 7)} C 46 {f(22 + k * 7)}, 44 {f(52 + k)}, {f(50 + k * 2)} 56", stroke=PART_COLOURS[k % 10], sw=0.6)
    # a fan
    s.circle(46, 48, 5, fill="#e8e8e8", stroke=INK2, sw=0.4)
    for a in range(3):
        t = a * 2 * math.pi / 3
        s.path(f"M46 48 Q {f(46 + 5 * math.cos(t))} {f(48 + 5 * math.sin(t))} {f(46 + 4 * math.cos(t + 0.9))} {f(48 + 4 * math.sin(t + 0.9))} Z", fill=INK3)
    # thermometer
    s.rect(4, 22, 3, 22, fill=PAPER, stroke=INK2, sw=0.3, rx=1.5)
    s.rect(4.8, 26, 1.4, 18, fill=ACCENT)
    s.circle(5.5, 45, 2.2, fill=ACCENT)
    s.text(3, 19.6, "38 °C", size=5.4, weight=800, fill=ACCENT_DEEP, family="tight")
    s.text(25, 63.6, "m zero", size=7, anchor="middle", weight=800, family="tight", fill=INK)
    s.text(25, 67.6, "parts by mail order, about $70,000", size=4.6, anchor="middle", fill=INK2, family="tight")
    return s


# ------------------------------------------------------------------ the AGM: two sequences squeeze together
def agm_squeeze() -> SVG:
    W, H = 86, 50
    s = SVG(W, H)
    mpmath.mp.dps = 30
    a, b = mpmath.mpf(1), 1 / mpmath.sqrt(2)
    rows = [(0, a, b)]
    for i in range(1, 4):
        a, b = (a + b) / 2, mpmath.sqrt(a * b)
        rows.append((i, a, b))
    x0, x1 = 6, 80
    lo, hi = 0.70, 1.01
    X = lambda v: x0 + (float(v) - lo) / (hi - lo) * (x1 - x0)
    for i, a, b in rows:
        y = 8 + i * 11
        s.line(x0, y, x1, y, stroke=RULE, sw=0.3)
        s.line(X(b), y, X(a), y, stroke=ACCENT, sw=1.6, opacity=0.5)
        s.dot(X(a), y, 1.1, fill=NAVY); s.dot(X(b), y, 1.1, fill=ACCENT_DEEP)
        s.text(x0 - 1, y + 1.6, str(i), size=6, anchor="end", weight=800, family="tight", fill=INK2)
        if i < 2:
            wide = i == 0            # the first pair is far apart: keep its labels inside the line
            s.text(X(a) + (1 if wide else 1.6), y - 1.8, f"a = {mpmath.nstr(a, 6)}", size=5, anchor="end" if wide else "start", family="mono", fill=NAVY)
            s.text(X(b) - (1 if wide else 1.6), y - 1.8, f"b = {mpmath.nstr(b, 6)}", size=5, anchor="start" if wide else "end", family="mono", fill=ACCENT_DEEP)
        else:
            s.text(X(a) + 2, y + 1.6, f"a = {mpmath.nstr(a, 12)}", size=5, family="mono", fill=NAVY)
            s.text(X(a) + 2, y - 2.6, f"b = {mpmath.nstr(b, 12)}", size=5, family="mono", fill=ACCENT_DEEP)
    for v in (0.7, 0.8, 0.9, 1.0):
        s.text(X(v), 48.6, f"{v:.1f}", size=5, anchor="middle", fill=INK2)
    s.text(0, 4, "step", size=4.8, fill=INK2)
    return s


# ------------------------------------------------------------------ AGM: correct decimals per step (log scale)
def agm_bars() -> SVG:
    W, H = 86, 50
    s = SVG(W, H)
    vals = [2, 7, 18, 40, 83, 170, 344, 693, 1391, 2787]       # computed: digit-by-digit agreement with pi
    ch = Chart(s, 12, 4, 70, 36, (0.3, 10.7), (0, 4), ylog=False)
    ch.grid(yticks=[0, 1, 2, 3, 4], xticks=list(range(1, 11)), yfmt=lambda v: ["1", "10", "100", "1,000", "10,000"][int(v)], xfmt=str, size=5.4)
    for i, v in enumerate(vals, start=1):
        y = math.log10(v)
        s.rect(ch.X(i) - 2.3, ch.Y(y), 4.6, ch.Y(0) - ch.Y(y), fill=ACCENT if i == 10 else NAVY, opacity=0.9)
        s.text(ch.X(i), ch.Y(y) - 1, f"{v:,}", size=4.4, anchor="middle", weight=700, family="tight", fill=INK2)
    ch.labels("step", "correct decimals (log scale)", size=5.4)
    return s


# ------------------------------------------------------------------ schoolbook vs fast multiplication
def mult_cost() -> SVG:
    W, H = 86, 50
    s = SVG(W, H)
    ch = Chart(s, 12, 4, 70, 36, (3, 12), (6, 24))
    ch.grid(yticks=[6, 12, 18, 24], xticks=[3, 6, 9, 12], yfmt=lambda v: "10" + str(v).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")),
                xfmt=lambda v: "10" + str(v).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")), size=5.4)
    xs = [3 + i * 0.1 for i in range(91)]
    ch.line(xs, [2 * x for x in xs], stroke=INK3, sw=0.7)
    ch.line(xs, [x + math.log10(math.log2(10 ** x)) for x in xs], stroke=ACCENT, sw=0.9)
    s.text(ch.X(8.6), ch.Y(17.2) - 2, "schoolbook: n² steps", size=5.6, anchor="end", weight=750, fill=INK2, family="tight")
    s.text(ch.X(9.4), ch.Y(10.5) + 4, "FFT: about n log n", size=5.6, weight=750, fill=ACCENT_DEEP, family="tight")
    ch.labels("digits in each number, n", "steps", size=5.4)
    return s


# ------------------------------------------------------------------ BBP: jump straight to a far-off hex digit
def bbp_jump() -> SVG:
    W, H = 174, 40
    s = SVG(W, H)
    start = "3.243F6A8885A308D313198A2E03707344A4093822299F31D008"
    y = 22
    s.rect(0, y - 6, 70, 9, fill=TINT, rx=1)
    for i, ch in enumerate(start[:30]):
        s.text(2 + i * 2.2, y, ch, size=6.4, family="mono", fill=INK, weight=600)
    s.text(72, y, "· · · · · · · · · · · · ·", size=7, fill=INK3)
    s.rect(112, y - 6, 60, 9, fill=ACCENT, opacity=0.18, rx=1)
    seg = "…26C65E52…"
    for i, ch in enumerate(seg):
        s.text(118 + i * 4.4, y + 0.4, ch, size=9, family="mono", fill=ACCENT_DEEP, weight=800)
    s.path("M8 14 C 40 -4, 110 -4, 128 13", stroke=ACCENT_DEEP, sw=0.7)
    s.path("M128 13 l -3.4 -1.2 l 1.6 -2.6 Z", fill=ACCENT_DEEP, stroke="none")
    s.text(68, 6.4, "BBP jumps straight to position 1,000,000", size=6.2, anchor="middle", weight=800, fill=ACCENT_DEEP, family="tight")
    s.text(2, 34, "π in base 16, from the start", size=5.4, fill=INK2, weight=600)
    s.text(172, 34, "hexadecimal digits 1,000,000 to 1,000,007", size=5.4, anchor="end", fill=INK2, weight=600)
    return s


# ------------------------------------------------------------------ 314 trillion digits printed: a stack as tall as the Earth's radius
def printed_stack() -> SVG:
    W, H = 86, 76
    s = SVG(W, H)
    R = 6371.0
    scale = 64 / (R + 6280)          # mm per km, vertical
    base = 72
    cx = 30
    # Earth as a big arc: show a slice of the globe
    r = R * scale
    s.path(f"M{f(cx - r)} {f(base)} A{f(r)} {f(r)} 0 0 1 {f(cx + r)} {f(base)} Z", fill="#9fc3d9", stroke=NAVY, sw=0.4)
    top = base - r
    s.text(cx, base - r / 2, "the Earth", size=6.4, anchor="middle", weight=750, fill=NAVY, family="tight")
    s.text(cx, base - r / 2 + 4, "radius 6,371 km", size=5, anchor="middle", fill=NAVY, family="tight")
    h = 6280 * scale
    s.rect(cx - 2.2, top - h, 4.4, h, fill=ACCENT)
    s.line(cx + 3, top - h, cx + 12, top - h, stroke=INK2, sw=0.3)
    s.text(cx + 13, top - h + 1.6, "the stack: 6,280 km", size=6, weight=800, fill=ACCENT_DEEP, family="tight")
    s.text(cx + 13, top - h + 5.4, "62.8 billion sheets", size=5, fill=INK2, family="tight")
    iss = 408 * scale
    s.line(cx + 3, top - iss, cx + 12, top - iss, stroke=INK2, sw=0.3)
    s.text(cx + 13, top - iss + 1.6, "Space Station orbit, 400 km", size=5, fill=INK2, family="tight")
    return s


# ------------------------------------------------------------------ decimals needed to measure a circle to one hydrogen atom
def decimals_needed() -> SVG:
    W, H = 174, 62
    s = SVG(W, H)
    mpmath.mp.dps = 60
    atom = mpmath.mpf("1.058e-10")
    objs = [("a 1p coin", "0.01015"), ("football centre circle", "9.15"), ("the Earth", "6378137"), ("the Moon's orbit", "3.844e8"),
            ("the Earth's orbit", "1.496e11"), ("Voyager 1, one light-day", "2.5902068e13"), ("the Milky Way", "4.73e20"),
            ("the observable universe", "4.35e26")]
    res = []
    for name, r in objs:
        r = mpmath.mpf(r)
        for n in range(1, 60):
            pr = mpmath.mpf(mpmath.nstr(mpmath.pi, n + 1))
            if 2 * r * abs(mpmath.pi - pr) < atom:
                res.append((name, n)); break
    bw = 174 / len(res)
    ymax = 40
    for i, (name, n) in enumerate(res):
        x = i * bw
        hh = n / ymax * 40
        col = ACCENT if i == len(res) - 1 else (NAVY if name.startswith("Voyager") else INK3)
        s.rect(x + 3, 46 - hh, bw - 6, hh, fill=col, opacity=0.9)
        s.text(x + bw / 2, 46 - hh - 1.6, str(n), size=7.6, anchor="middle", weight=800, family="tight", fill=INK)
        words = name.split(" ")
        lines, cur = [], ""
        for w_ in words:
            if len(cur) + len(w_) > 13 and cur:
                lines.append(cur); cur = w_
            else:
                cur = (cur + " " + w_).strip()
        lines.append(cur)
        for k, line in enumerate(lines):
            s.text(x + bw / 2, 51 + k * 3.6, line, size=5.2, anchor="middle", family="tight", fill=INK2, weight=650)
    s.line(0, 46, 174, 46, stroke=INK, sw=0.35)
    print("decimals needed:", res)
    return s


if __name__ == "__main__":
    record_chart().save("p6-records.svg")
    punched_card().save("p6-punched-card.svg")
    then_now().save("p6-then-now.svg")
    terms_million().save("p6-terms-million.svg")
    m_zero().save("p6-m-zero.svg")
    agm_squeeze().save("p6-agm-squeeze.svg")
    agm_bars().save("p6-agm-bars.svg")
    mult_cost().save("p6-mult-cost.svg")
    bbp_jump().save("p6-bbp-jump.svg")
    printed_stack().save("p6-printed-stack.svg")
    decimals_needed().save("p6-decimals-needed.svg")
