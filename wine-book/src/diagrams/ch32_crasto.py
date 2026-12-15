#!/usr/bin/env python3
"""Generate publication-grade vector SVG diagrams (V2 Sharp Print Style)
for Chapter 3.2: Quinta do Crasto Reserva Vinhas Velhas.

All coordinates and dimensions are tuned for A4 facing spreads (DESIGN.md v2):
sharp print edges (no rounded web-card wrappers), full-bleed viewBoxes,
zero dead outer margin, matching tokens.css (#FFFDF8 / #F4EFE4 / #7E1F2E).
"""
import os
import random

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "assets", "diagrams"))
os.makedirs(OUT, exist_ok=True)

# Shared palette matching V2 tokens.css (Part 3: Douro Garnet)
GARNET = "#7E1F2E"
GARNET_DEEP = "#5E1420"
GARNET_SOFT = "#B8606E"
GARNET_TINT = "#F5ECEE"
GOLD = "#A97C2E"
GOLD_TINT = "#F8F2E4"
SLATE = "#1A1822"
INK = "#1C191C"
INK2 = "#4A4448"
INK3 = "#7A7276"
PAPER = "#FFFDF8"
CREAM = "#F4EFE4"
RULE = "#DAD1C3"
RIVER = "#35617D"
RIVER_SOFT = "#C6DAE7"
ALENTEJO = "#B89B5E"
SETUBAL = "#4A8889"
FOREST = "#265940"


def write_svg(name, content):
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"SVG written: {name}")


def make_locator_map():
    """Portugal inset + zoomed Cima Corgo Douro river map + elevation transect (edge-to-edge V2)."""
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 264" width="100%">
  <defs>
    <linearGradient id="riverGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#305A75"/>
      <stop offset="100%" stop-color="#4A7A99"/>
    </linearGradient>
    <linearGradient id="schistSlope" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#EAE0D0"/>
      <stop offset="100%" stop-color="#D4C5AE"/>
    </linearGradient>
    <clipPath id="mapBox">
      <rect x="180" y="0" width="500" height="168"/>
    </clipPath>
  </defs>

  <!-- LEFT PANEL: Portugal Overview Map (flush to left edge, sharp print borders) -->
  <rect x="0" y="0" width="170" height="264" fill="{CREAM}"/>
  <rect x="0" y="0" width="170" height="3" fill="{GARNET}"/>
  <text x="12" y="21" font-family="Inter Tight, Inter, sans-serif" font-size="9.2" font-weight="800" letter-spacing="0.9" fill="{GARNET_DEEP}">PORTUGAL · 3 CORE TERROIRS</text>

  <!-- Mainland Portugal silhouette -->
  <g transform="translate(34, 30) scale(1.03)">
    <text x="-8" y="110" font-family="Inter, sans-serif" font-size="7.4" font-style="italic" fill="{RIVER}" opacity="0.72" transform="rotate(-82 -8 110)">ATLANTIC OCEAN</text>
    <path d="M 38,6 L 58,4 L 78,12 L 96,10 L 106,20 L 100,44 L 90,56 L 94,76 L 86,98 L 92,118 L 86,144 L 92,166 L 80,192 L 82,208 L 62,212 L 32,214 L 22,206 L 26,188 L 32,168 L 28,150 L 18,142 L 26,128 L 16,122 L 24,104 L 20,86 L 28,62 L 32,36 Z"
          fill="{PAPER}" stroke="#8C7E70" stroke-width="1.35" stroke-linejoin="round"/>
    <path d="M 30,136 L 88,126 L 86,144 L 92,166 L 80,192 L 32,188 L 32,168 L 28,150 Z" fill="{ALENTEJO}" opacity="0.34"/>
    <text x="58" y="164" font-family="Inter Tight, sans-serif" font-size="7.5" font-weight="700" fill="#6B5218" text-anchor="middle">Alentejo</text>
    <path d="M 22,127 L 37,128 L 35,142 L 20,141 Z" fill="{SETUBAL}" opacity="0.48"/>
    <text x="50" y="138" font-family="Inter Tight, sans-serif" font-size="6.8" font-weight="700" fill="#175456">Setúbal</text>
    <path d="M 48,30 L 97,27 L 94,45 L 48,46 Z" fill="{GARNET}" opacity="0.84"/>
    <path d="M 30,42 C 45,40 62,36 78,37 C 88,37 97,33 102,30" fill="none" stroke="{RIVER}" stroke-width="1.6"/>
    <rect x="44" y="24" width="58" height="26" fill="none" stroke="{GARNET_DEEP}" stroke-width="1.3" stroke-dasharray="2.5 2"/>
    <circle cx="67" cy="37" r="3.2" fill="{GOLD}" stroke="{PAPER}" stroke-width="1"/>
    <circle cx="26" cy="43" r="2.2" fill="{INK}"/>
    <text x="22" y="45" font-family="Inter, sans-serif" font-size="7.2" font-weight="600" fill="{INK}" text-anchor="end">Porto</text>
    <circle cx="22" cy="126" r="2.2" fill="{INK}"/>
    <text x="18" y="128" font-family="Inter, sans-serif" font-size="7.2" font-weight="600" fill="{INK}" text-anchor="end">Lisbon</text>
    <text x="73" y="20" font-family="Inter Tight, sans-serif" font-size="8" font-weight="800" fill="{GARNET_DEEP}" text-anchor="middle">DOURO</text>
  </g>
  <line x1="140" y1="58" x2="180" y2="42" stroke="{GARNET}" stroke-width="0.95" stroke-dasharray="3 2.5"/>
  <line x1="140" y1="82" x2="180" y2="140" stroke="{GARNET}" stroke-width="0.95" stroke-dasharray="3 2.5"/>

  <!-- TOP RIGHT PANEL: Zoomed Douro Sub-Regions & Cima Corgo -->
  <rect x="180" y="0" width="500" height="168" fill="#F6F1E7"/>
  <g clip-path="url(#mapBox)">
    <rect x="180" y="0" width="128" height="168" fill="#EBE3D5" opacity="0.58"/>
    <rect x="308" y="0" width="214" height="168" fill="{GARNET_TINT}" opacity="0.92"/>
    <rect x="522" y="0" width="158" height="168" fill="#EFE8D9" opacity="0.62"/>
    <rect x="180" y="0" width="500" height="3" fill="{GARNET}"/>

    <line x1="308" y1="3" x2="308" y2="168" stroke="{GARNET_SOFT}" stroke-width="0.9" stroke-dasharray="4 3"/>
    <line x1="522" y1="3" x2="522" y2="168" stroke="{GARNET_SOFT}" stroke-width="0.9" stroke-dasharray="4 3"/>

    <!-- Topographic contours -->
    <path d="M 326,40 Q 395,22 458,50 Q 484,63 432,78 Q 358,80 326,40 Z" fill="none" stroke="#D7C8BA" stroke-width="0.8"/>
    <path d="M 348,47 Q 398,33 438,52 Q 454,61 422,70 Q 370,72 348,47 Z" fill="none" stroke="#D7C8BA" stroke-width="0.8"/>
    <path d="M 212,118 Q 275,98 340,122" fill="none" stroke="#D7C8BA" stroke-width="0.8"/>
    <path d="M 538,124 Q 600,108 660,132" fill="none" stroke="#D7C8BA" stroke-width="0.8"/>

    <!-- Tributaries -->
    <path d="M 288,3 C 290,40 296,70 302,104" fill="none" stroke="{RIVER}" stroke-width="1.3" opacity="0.65"/>
    <path d="M 456,3 C 453,38 449,68 446,94" fill="none" stroke="{RIVER}" stroke-width="1.3" opacity="0.65"/>
    <path d="M 522,3 C 524,42 520,72 520,101" fill="none" stroke="{RIVER}" stroke-width="1.5" opacity="0.7"/>
    <path d="M 628,168 C 624,142 621,120 624,96" fill="none" stroke="{RIVER}" stroke-width="1.4" opacity="0.65"/>

    <!-- Main Douro River -->
    <path d="M 178,114 C 225,120 268,110 304,104 C 346,97 366,114 398,106 C 424,100 438,92 464,95 C 490,99 508,108 532,101 C 562,91 596,100 628,96 C 652,93 668,84 682,80"
          fill="none" stroke="{RIVER_SOFT}" stroke-width="10" stroke-linecap="round"/>
    <path d="M 178,114 C 225,120 268,110 304,104 C 346,97 366,114 398,106 C 424,100 438,92 464,95 C 490,99 508,108 532,101 C 562,91 596,100 628,96 C 652,93 668,84 682,80"
          fill="none" stroke="url(#riverGrad)" stroke-width="4.2" stroke-linecap="round"/>

    <!-- Sub-region headers -->
    <text x="244" y="21" font-family="Inter Tight, sans-serif" font-size="8.6" font-weight="800" letter-spacing="0.8" fill="{INK2}" text-anchor="middle">BAIXO CORGO</text>
    <text x="244" y="32" font-family="Inter, sans-serif" font-size="7.2" fill="{INK3}" text-anchor="middle">Cooler · ~900 mm rain/yr</text>

    <text x="415" y="21" font-family="Inter Tight, sans-serif" font-size="9.6" font-weight="800" letter-spacing="1" fill="{GARNET_DEEP}" text-anchor="middle">CIMA CORGO</text>
    <text x="415" y="32" font-family="Inter, sans-serif" font-size="7.3" font-weight="600" fill="{GARNET}" text-anchor="middle">Heart of the Douro · ~630 mm/yr</text>

    <text x="601" y="21" font-family="Inter Tight, sans-serif" font-size="8.6" font-weight="800" letter-spacing="0.8" fill="{INK2}" text-anchor="middle">DOURO SUPERIOR</text>
    <text x="601" y="32" font-family="Inter, sans-serif" font-size="7.2" fill="{INK3}" text-anchor="middle">Wild &amp; dry · &lt;450 mm/yr</text>

    <!-- River labels -->
    <text x="226" y="130" font-family="Inter, sans-serif" font-size="7.5" font-style="italic" font-weight="600" fill="{RIVER}">Douro River</text>
    <text x="528" y="65" font-family="Inter, sans-serif" font-size="6.8" font-style="italic" fill="{RIVER}">Tua R.</text>
    <text x="631" y="142" font-family="Inter, sans-serif" font-size="6.8" font-style="italic" fill="{RIVER}">Côa R.</text>

    <!-- Towns & companion estates -->
    <circle cx="302" cy="104" r="3.4" fill="{SLATE}"/>
    <text x="298" y="120" font-family="Inter, sans-serif" font-size="8" font-weight="700" fill="{INK}" text-anchor="end">Peso da Régua</text>

    <circle cx="446" cy="94" r="3.4" fill="{SLATE}"/>
    <text x="454" y="91" font-family="Inter, sans-serif" font-size="8" font-weight="700" fill="{INK}">Pinhão</text>

    <circle cx="513" cy="113" r="2.6" fill="{INK3}"/>
    <text x="513" y="126" font-family="Inter, sans-serif" font-size="7" fill="{INK2}" text-anchor="middle">Aciprestes (Ch 3.1)</text>

    <circle cx="628" cy="114" r="2.6" fill="{INK3}"/>
    <text x="628" y="127" font-family="Inter, sans-serif" font-size="7" fill="{INK2}" text-anchor="middle">Ervamoira · CARM</text>

    <circle cx="654" cy="92" r="2.6" fill="{INK3}"/>
    <text x="652" y="79" font-family="Inter, sans-serif" font-size="7" fill="{INK2}" text-anchor="end">Quinta da Leda (Barca Velha)</text>

    <!-- STAR MARKER: QUINTA DO CRASTO -->
    <circle cx="384" cy="90" r="11" fill="{GARNET}" opacity="0.18"/>
    <circle cx="384" cy="90" r="6" fill="{GARNET}" stroke="{PAPER}" stroke-width="1.8"/>
    <circle cx="384" cy="90" r="2" fill="{GOLD}"/>
    <line x1="384" y1="84" x2="384" y2="66" stroke="{GARNET_DEEP}" stroke-width="1.2"/>
    <rect x="316" y="45" width="136" height="23" fill="{SLATE}"/>
    <text x="384" y="55.5" font-family="Inter Tight, sans-serif" font-size="8.3" font-weight="800" fill="{PAPER}" text-anchor="middle">QUINTA DO CRASTO</text>
    <text x="384" y="64.5" font-family="JetBrains Mono, monospace" font-size="6.4" fill="#E5C787" text-anchor="middle">Gouvinhas · 41°10'N 7°38'W</text>

    <!-- Scale bar & North arrow -->
    <g transform="translate(194, 154)">
      <line x1="0" y1="0" x2="54" y2="0" stroke="{INK2}" stroke-width="1.4"/>
      <line x1="0" y1="-3" x2="0" y2="3" stroke="{INK2}" stroke-width="1.2"/>
      <line x1="54" y1="-3" x2="54" y2="3" stroke="{INK2}" stroke-width="1.2"/>
      <text x="27" y="-4" font-family="Inter Tight, sans-serif" font-size="7" font-weight="700" fill="{INK2}" text-anchor="middle">~20 km</text>
    </g>
    <g transform="translate(662, 152)">
      <polygon points="0,-11 -4,-1 0,-3 4,-1" fill="{INK}"/>
      <text x="0" y="8" font-family="Inter Tight, sans-serif" font-size="7.5" font-weight="800" fill="{INK}" text-anchor="middle">N</text>
    </g>
  </g>

  <!-- BOTTOM RIGHT PANEL: South-Facing Elevation Transect -->
  <rect x="180" y="176" width="500" height="88" fill="{CREAM}"/>
  <text x="192" y="190" font-family="Inter Tight, sans-serif" font-size="8.2" font-weight="800" letter-spacing="0.8" fill="{GARNET_DEEP}">ESTATE ELEVATION TRANSECT · RIGHT (SOUTH-FACING) BANK</text>

  <path d="M 192,251 L 246,251 L 256,244 L 276,244 L 284,237 L 308,237 L 318,229 L 348,229 L 360,221 L 394,221 L 408,213 L 444,213 L 464,207 L 506,207 L 528,201 L 576,201 L 614,197 L 668,197 L 668,251 Z"
        fill="url(#schistSlope)" stroke="#8E7E6C" stroke-width="1"/>
  <rect x="192" y="242" width="54" height="9" fill="{RIVER}" opacity="0.88"/>
  <text x="219" y="238" font-family="Inter Tight, sans-serif" font-size="7" font-weight="700" fill="{RIVER}" text-anchor="middle">Douro River</text>
  <text x="219" y="260" font-family="JetBrains Mono, monospace" font-size="6.8" fill="{INK3}" text-anchor="middle">~100 m</text>

  <path d="M 258,242 L 276,242 L 284,235 L 308,235 L 318,227 L 348,227 L 360,219 L 394,219 L 408,211 L 444,211 L 464,205 L 504,205"
        fill="none" stroke="{GARNET}" stroke-width="3.2" stroke-linecap="round"/>
  <line x1="266" y1="254" x2="498" y2="254" stroke="{GARNET}" stroke-width="1.1"/>
  <line x1="266" y1="251.5" x2="266" y2="256.5" stroke="{GARNET}" stroke-width="1.1"/>
  <line x1="498" y1="251.5" x2="498" y2="256.5" stroke="{GARNET}" stroke-width="1.1"/>
  <text x="382" y="261.5" font-family="Inter Tight, sans-serif" font-size="7.2" font-weight="800" fill="{GARNET_DEEP}" text-anchor="middle">VINHAS VELHAS · 40 ha · 42 LOTS · 120–450 m</text>

  <rect x="424" y="205" width="11" height="7" fill="{PAPER}" stroke="{INK}" stroke-width="0.9"/>
  <polygon points="423,205 429.5,200 436,205" fill="{GARNET}"/>
  <text x="429.5" y="197.5" font-family="Inter, sans-serif" font-size="6.7" font-weight="700" fill="{INK}" text-anchor="middle">Quinta House</text>

  <text x="592" y="216" font-family="Inter Tight, sans-serif" font-size="7.5" font-weight="700" fill="{INK2}" text-anchor="middle">Upper Cool Blocks</text>
  <text x="592" y="226" font-family="JetBrains Mono, monospace" font-size="7" fill="{INK3}" text-anchor="middle">up to ~600 m</text>
  <text x="592" y="237" font-family="Inter, sans-serif" font-size="6.8" fill="{INK3}" text-anchor="middle">Grade A Schist (Xisto)</text>
</svg>
"""
    write_svg("ch32-locator-map.svg", svg)


def make_field_blend_mosaic():
    """Old-Vine Field Blend Genetic Mosaic: sharp print panel with 14x6 parcel matrix."""
    rng = random.Random(1615)
    varieties = [
        ("Touriga Nacional", "#6E1526", "Perfume · Fine Tannins", 0.22),
        ("Touriga Franca", "#9E2A3B", "Rockrose · Silky Core", 0.22),
        ("Tinta Roriz", "#B94A3E", "Red Plum · Spice", 0.14),
        ("Tinta Barroca", "#C97542", "Early Ripe Generosity", 0.10),
        ("Tinto Cão", "#4D2038", "Electric Acidity · Age", 0.08),
        ("Trincadeira", "#8C583A", "Wild Herbs · Freshness", 0.08),
        ("Sousão &amp; ~20 Heritage", "#322A3A", "Deep Color · Wild Complexity", 0.16),
    ]
    colors = [v[1] for v in varieties]
    weights = [v[3] for v in varieties]

    cells = []
    gx0, gy0 = 14, 42
    cw, ch, gap = 15.2, 12.2, 3.0
    for r in range(6):
        for c in range(14):
            col = rng.choices(colors, weights=weights, k=1)[0]
            x = gx0 + c * (cw + gap)
            y = gy0 + r * (ch + gap)
            cells.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cw}" height="{ch}" fill="{col}" opacity="0.93"/>')

    legend_rows = []
    lx = 294
    ly0 = 42
    for i, (name, col, role, _) in enumerate(varieties):
        y = ly0 + i * 16.0
        legend_rows.append(
            f'<rect x="{lx}" y="{y}" width="10" height="10" fill="{col}"/>'
            f'<text x="{lx+15}" y="{y+8.2}" font-family="Inter, sans-serif" font-size="8.2" font-weight="700" fill="{INK}">{name}</text>'
            f'<text x="556" y="{y+8.2}" font-family="Inter, sans-serif" font-size="7.5" fill="{INK2}" text-anchor="end">{role}</text>'
        )

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 570 188" width="100%">
  <rect x="0" y="0" width="570" height="188" fill="{CREAM}"/>
  <rect x="0" y="0" width="570" height="3" fill="{GARNET}"/>

  <text x="14" y="19" font-family="Inter Tight, sans-serif" font-size="9.3" font-weight="800" letter-spacing="0.9" fill="{GARNET_DEEP}">THE FIELD-BLEND MOSAIC · 25 TO 30 CO-PLANTED CASTAS</text>
  <text x="14" y="32" font-family="Inter, sans-serif" font-size="7.8" fill="{INK2}">Unlike modern single-variety blocks, Quinta do Crasto's 42 old-vine lots (~70 yrs) interplant dozens of native grapes harvested together.</text>

  {"".join(cells)}
  <text x="14" y="146" font-family="Inter Tight, sans-serif" font-size="7.5" font-weight="800" fill="{GARNET_DEEP}">WHY NATURE'S BLEND WORKS:</text>
  <text x="14" y="158" font-family="Inter, sans-serif" font-size="7.2" fill="{INK2}">Early ripeners (Tinta Barroca, Roriz) give lush fruit</text>
  <text x="14" y="168.5" font-family="Inter, sans-serif" font-size="7.2" fill="{INK2}">while late ripeners (Tinto Cão, Touriga Franca) hold</text>
  <text x="14" y="179" font-family="Inter, sans-serif" font-size="7.2" fill="{INK2}">bright acidity — buffering heat at ~3,000 L/ha.</text>

  <line x1="280" y1="41" x2="280" y2="178" stroke="{RULE}" stroke-width="1"/>
  {"".join(legend_rows)}

  <rect x="294" y="156" width="262" height="21" fill="#E8F1EC"/>
  <rect x="294" y="156" width="4" height="21" fill="{FOREST}"/>
  <text x="427" y="169.5" font-family="Inter Tight, sans-serif" font-size="7.9" font-weight="800" letter-spacing="0.55" fill="{FOREST}" text-anchor="middle">100% INDIGENOUS DOURO FIELD BLEND · 0% MERLOT</text>
</svg>
"""
    write_svg("ch32-field-blend-mosaic.svg", svg)


def make_sensory_profile():
    """Open-canvas Palate Structure bars + Three-Tier Aromatic Architecture (V2 sharp print)."""
    metrics = [
        ("Body &amp; Concentration", 8.8, "Full, dense, layered"),
        ("Tannin Grip", 8.5, "Firm, velvety, fine-grained"),
        ("Freshness / Acidity", 8.0, "Lively 5.8 g/L schist lift"),
        ("Oak Integration", 7.8, "18 mo · 85% FR / 15% US"),
        ("Cellar Longevity", 9.0, "15+ years effortless"),
    ]
    bars = []
    y0 = 30
    for i, (label, val, note) in enumerate(metrics):
        y = y0 + i * 25.5
        bars.append(f'<text x="0" y="{y}" font-family="Inter, sans-serif" font-size="8.4" font-weight="700" fill="{INK}">{label}</text>')
        bars.append(f'<text x="268" y="{y}" font-family="Inter, sans-serif" font-size="7.3" fill="{INK3}" text-anchor="end">{note}</text>')
        for k in range(10):
            bx = 0 + k * 27.1
            filled = (k + 1) <= round(val)
            fill = GARNET if filled else "#E6DFD3"
            bars.append(f'<rect x="{bx:.1f}" y="{y+5}" width="24.2" height="6.2" fill="{fill}"/>')

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 570 154" width="100%">
  <!-- Clean open-canvas editorial dividers (no rounded outer box) -->
  <line x1="0" y1="0.8" x2="268" y2="0.8" stroke="{GARNET}" stroke-width="1.6"/>
  <line x1="292" y1="0.8" x2="570" y2="0.8" stroke="{GARNET}" stroke-width="1.6"/>

  <text x="0" y="14" font-family="Inter Tight, sans-serif" font-size="8.8" font-weight="800" letter-spacing="0.9" fill="{GARNET_DEEP}">PALATE STRUCTURE</text>
  {"".join(bars)}

  <text x="292" y="14" font-family="Inter Tight, sans-serif" font-size="8.8" font-weight="800" letter-spacing="0.9" fill="{GARNET_DEEP}">AROMATIC LAYERS · YOUNG TO MATURE</text>

  <!-- Layer 1: Primary -->
  <rect x="292" y="23" width="278" height="39" fill="{GARNET_TINT}"/>
  <rect x="292" y="23" width="4" height="39" fill="{GARNET}"/>
  <text x="304" y="35.5" font-family="Inter Tight, sans-serif" font-size="7.6" font-weight="800" letter-spacing="0.6" fill="{GARNET_DEEP}">PRIMARY · VINEYARD &amp; OLD-VINE FRUIT</text>
  <text x="304" y="47" font-family="Inter, sans-serif" font-size="7.8" fill="{INK}">Wild blackberry, dark cherry, crushed mulberry,</text>
  <text x="304" y="56.5" font-family="Inter, sans-serif" font-size="7.8" fill="{INK}">fresh wild <tspan font-style="italic">esteva</tspan> (gum rockrose), mountain herbs</text>

  <!-- Layer 2: Secondary -->
  <rect x="292" y="68" width="278" height="39" fill="{GOLD_TINT}"/>
  <rect x="292" y="68" width="4" height="39" fill="{GOLD}"/>
  <text x="304" y="80.5" font-family="Inter Tight, sans-serif" font-size="7.6" font-weight="800" letter-spacing="0.6" fill="#755114">SECONDARY · 18 MONTHS IN BARRIQUE</text>
  <text x="304" y="92" font-family="Inter, sans-serif" font-size="7.8" fill="{INK}">Fine French cedar, clove, dark cocoa, black pepper,</text>
  <text x="304" y="101.5" font-family="Inter, sans-serif" font-size="7.8" fill="{INK}">whisper of toasted vanilla from 15% American oak</text>

  <!-- Layer 3: Tertiary -->
  <rect x="292" y="113" width="278" height="39" fill="#ECE9EF"/>
  <rect x="292" y="113" width="4" height="39" fill="{SLATE}"/>
  <text x="304" y="125.5" font-family="Inter Tight, sans-serif" font-size="7.6" font-weight="800" letter-spacing="0.6" fill="{SLATE}">TERTIARY · 8+ YEARS IN UNFILTERED BOTTLE</text>
  <text x="304" y="137" font-family="Inter, sans-serif" font-size="7.8" fill="{INK}">Wet schist graphite, woodland floor, dried fig,</text>
  <text x="304" y="146.5" font-family="Inter, sans-serif" font-size="7.8" fill="{INK}">cured tobacco leaf, supple savory leather</text>
</svg>
"""
    write_svg("ch32-sensory-profile.svg", svg)


def make_evolution_curve():
    """16-Year Cellar Evolution Curve (V2 sharp print panel, zero wasted margin)."""
    def px(yr):
        return 30 + (yr / 16.0) * 518

    pts = [
        (0, 128), (1.5, 122), (2.5, 112), (4, 88), (6, 62),
        (8, 52), (10, 50), (12, 55), (14, 65), (16, 76)
    ]
    path_d = f"M {px(pts[0][0]):.1f},{pts[0][1]}"
    for i in range(1, len(pts)):
        x0, y0 = px(pts[i - 1][0]), pts[i - 1][1]
        x1, y1 = px(pts[i][0]), pts[i][1]
        mx = (x0 + x1) / 2
        path_d += f" C {mx:.1f},{y0} {mx:.1f},{y1} {x1:.1f},{y1}"

    area_d = path_d + f" L {px(16):.1f},132 L {px(0):.1f},132 Z"

    ticks = []
    for yr in [0, 2, 4, 6, 8, 10, 12, 14, 16]:
        x = px(yr)
        lbl = "Harvest" if yr == 0 else f"+{yr} yr"
        ticks.append(f'<line x1="{x:.1f}" y1="132" x2="{x:.1f}" y2="137" stroke="{INK3}" stroke-width="1"/>')
        ticks.append(f'<text x="{x:.1f}" y="148" font-family="JetBrains Mono, monospace" font-size="7.3" fill="{INK2}" text-anchor="middle">{lbl}</text>')

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 570 158" width="100%">
  <defs>
    <linearGradient id="curveFill" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{GARNET}" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="{GARNET}" stop-opacity="0.03"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="570" height="158" fill="{CREAM}"/>
  <rect x="0" y="0" width="570" height="2.6" fill="{GARNET}"/>
  <text x="14" y="17" font-family="Inter Tight, sans-serif" font-size="8.8" font-weight="800" letter-spacing="0.85" fill="{GARNET_DEEP}">CELLAR EVOLUTION &amp; DECANTING TIMELINE (YEARS FROM VINTAGE)</text>

  <rect x="{px(0):.1f}" y="25" width="{px(2.5)-px(0):.1f}" height="107" fill="#E8E1D5" opacity="0.72"/>
  <rect x="{px(2.5):.1f}" y="25" width="{px(5.5)-px(2.5):.1f}" height="107" fill="#F2E7E5" opacity="0.62"/>
  <rect x="{px(5.5):.1f}" y="25" width="{px(12)-px(5.5):.1f}" height="107" fill="{GARNET_TINT}" opacity="0.96"/>
  <rect x="{px(12):.1f}" y="25" width="{px(16)-px(12):.1f}" height="107" fill="{GOLD_TINT}" opacity="0.78"/>

  <text x="{px(1.25):.1f}" y="36" font-family="Inter Tight, sans-serif" font-size="6.8" font-weight="800" fill="{INK3}" text-anchor="middle">WINERY</text>
  <text x="{px(4.0):.1f}" y="36" font-family="Inter Tight, sans-serif" font-size="7" font-weight="800" fill="{GARNET}" text-anchor="middle">YOUTHFUL GRIP</text>
  <text x="{px(8.75):.1f}" y="36" font-family="Inter Tight, sans-serif" font-size="7.5" font-weight="800" fill="{GARNET_DEEP}" text-anchor="middle">★ PRIME HARMONY WINDOW</text>
  <text x="{px(14.0):.1f}" y="36" font-family="Inter Tight, sans-serif" font-size="7" font-weight="800" fill="#755114" text-anchor="middle">TERTIARY MATURITY</text>

  <line x1="30" y1="132" x2="548" y2="132" stroke="{INK2}" stroke-width="1"/>
  {"".join(ticks)}

  <path d="{area_d}" fill="url(#curveFill)"/>
  <path d="{path_d}" fill="none" stroke="{GARNET}" stroke-width="2.6" stroke-linecap="round"/>

  <circle cx="{px(2.5):.1f}" cy="112" r="3.5" fill="{SLATE}" stroke="{PAPER}" stroke-width="1.3"/>
  <text x="{px(2.5)+6:.1f}" y="118" font-family="Inter, sans-serif" font-size="6.9" font-weight="700" fill="{SLATE}">Unfiltered Release</text>

  <circle cx="{px(4.2):.1f}" cy="84" r="3.2" fill="{GARNET}" stroke="{PAPER}" stroke-width="1.2"/>
  <text x="{px(4.2):.1f}" y="100" font-family="Inter, sans-serif" font-size="6.9" font-weight="600" fill="{GARNET_DEEP}" text-anchor="middle">Decant 60 min</text>

  <circle cx="{px(9.2):.1f}" cy="50.5" r="4.2" fill="{GOLD}" stroke="{GARNET_DEEP}" stroke-width="1.6"/>
  <text x="{px(9.2):.1f}" y="69" font-family="Inter, sans-serif" font-size="7.2" font-weight="700" fill="{GARNET_DEEP}" text-anchor="middle">Peak complexity (e.g. 2015–2019 now)</text>

  <circle cx="{px(14.0):.1f}" cy="65" r="3.2" fill="#755114" stroke="{PAPER}" stroke-width="1.2"/>
  <text x="{px(14.0):.1f}" y="84" font-family="Inter, sans-serif" font-size="6.9" font-weight="600" fill="#755114" text-anchor="middle">Stand 24 h · decant</text>
  <text x="{px(14.0):.1f}" y="94" font-family="Inter, sans-serif" font-size="6.9" font-weight="600" fill="#755114" text-anchor="middle">gently off sediment</text>
</svg>
"""
    write_svg("ch32-evolution-curve.svg", svg)


if __name__ == "__main__":
    make_locator_map()
    make_field_blend_mosaic()
    make_sensory_profile()
    make_evolution_curve()
