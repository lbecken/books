"""Diagram for the reference section: correct decimals of pi known, 1400 to 2025 (research 01 §12 and §16)."""
import math

from lib import ACCENT, ACCENT_DEEP, INK, INK2, INK3, NAVY, PART_COLOURS, RULE, TINT, SVG, Chart, f

HAND = [(1400, 10, None), (1424, 16, "al-Kāshī"), (1596, 20, "van Ceulen"), (1621, 35, None),
        (1630, 39, None), (1699, 71, None), (1706, 100, "Machin"), (1719, 112, None), (1794, 136, None),
        (1844, 200, "Dase"), (1853, 440, None), (1873, 527, "Shanks"), (1946, 620, None), (1947, 808, None),
        (1949, 1120, None)]
MACHINE = [(1949, 2037, "ENIAC"), (1954, 3089, None), (1958, 10000, None), (1959, 16167, None), (1961, 100265, "IBM 7090"),
           (1966, 250000, None), (1967, 500000, None), (1973, 1001250, "1 million"), (1983, 16.7e6, None),
           (1985, 17526200, None), (1986, 29360111, None), (1987, 134e6, None), (1989, 1011196691, "1 billion"),
           (1991, 2.26e9, None), (1995, 6.44e9, None), (1997, 51.5e9, None), (1999, 206.158e9, None),
           (2002, 1.2411e12, "1 trillion"), (2009, 2.7e12, "a desktop PC"), (2010, 5e12, None), (2011, 10e12, None),
           (2013, 12.1e12, None), (2014, 13.3e12, None), (2016, 22.459e12, None), (2019, 31.4e12, None),
           (2020, 50e12, None), (2021, 62.8e12, None), (2022, 100e12, None), (2024, 202e12, None),
           (2025, 314e12, "314 trillion")]


def records() -> SVG:
    W, H = 174, 136
    s = SVG(W, H)
    c = Chart(s, 16, 6, 154, 116, (1400, 2030), (1, 1e15), ylog=True)
    ticks = [1, 1e3, 1e6, 1e9, 1e12, 1e15]
    names = {1: "1", 1e3: "1,000", 1e6: "1 million", 1e9: "1 billion", 1e12: "1 trillion", 1e15: "1,000 trillion"}
    c.grid(yticks=ticks, xticks=range(1400, 2030, 100), yfmt=lambda v: names[v], size=6.2)
    c.labels("year", "correct decimals of π known (log scale: each grid line is 1,000 times the one below)", size=6.2)
    s.rect(c.X(1946), c.y0, c.X(2030) - c.X(1946), c.h, fill=TINT, opacity=0.55)
    s.text(c.X(1988), c.y0 + c.h - 3, "computers", size=6.4, anchor="middle", weight=750, fill=INK2, family="tight")
    s.text(c.X(1670), c.y0 + 4, "pencil, paper and patience", size=6.4, anchor="middle", weight=750, fill=INK2, family="tight")
    c.line([p[0] for p in HAND], [p[1] for p in HAND], stroke=PART_COLOURS[1], sw=0.55)
    c.dots([p[0] for p in HAND], [p[1] for p in HAND], r=0.85, fill=PART_COLOURS[1])
    c.line([p[0] for p in MACHINE], [p[1] for p in MACHINE], stroke=NAVY, sw=0.55)
    c.dots([p[0] for p in MACHINE], [p[1] for p in MACHINE], r=0.85, fill=NAVY)
    for x, y, lab in HAND:
        if lab:
            s.text(c.X(x), c.Y(y) - 2, lab, size=5.8, anchor="middle", fill=PART_COLOURS[1], weight=700, family="tight")
    for x, y, lab in MACHINE:
        if lab:
            s.text(c.X(x) - 1.6, c.Y(y) - 0.6, lab, size=5.8, anchor="end", fill=NAVY, weight=700, family="tight")
    return s


if __name__ == "__main__":
    records().save("ref-records.svg")
