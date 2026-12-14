#!/usr/bin/env python3
"""Generate publication-grade vector SVG diagrams for Chapter 3.2:
Quinta do Crasto Reserva Vinhas Velhas.

All coordinates and dimensions are tuned for A4 facing spreads (DESIGN.md).
"""
import math
import os
import random

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "assets", "diagrams"))
os.makedirs(OUT, exist_ok=True)

# Shared palette matching tokens.css (Part 3: Douro Garnet)
GARNET = "#7E1F2E"
GARNET_DEEP = "#5E1420"
GARNET_SOFT = "#B8606E"
GARNET_TINT = "#F5ECEE"
GOLD = "#B5893D"
GOLD_TINT = "#F7F1E2"
SLATE = "#1C1A24"
INK = "#1E191B"
INK2 = "#4E464A"
INK3 = "#7E7579"
PAPER = "#FBF8F2"
CREAM = "#F2ECE1"
RULE = "#D9CFC0"
RIVER = "#3E6B89"
RIVER_SOFT = "#C9DCE8"
ALENTEJO = "#B89B5E"
SETUBAL = "#4A8889"
FOREST = "#2E5D45"


def write_svg(name, content):
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"SVG written: {name}")


def make_locator_map():
    """Portugal inset + zoomed Cima Corgo Douro river map + elevation transect."""
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 285" width="100%">
  <defs>
    <linearGradient id="riverGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#35617D"/>
      <stop offset="100%" stop-color="#4D7E9D"/>
    </linearGradient>
    <linearGradient id="schistSlope" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#E9DFCF"/>
      <stop offset="100%" stop-color="#D4C5AF"/>
    </linearGradient>
    <clipPath id="mapBox">
      <rect x="192" y="10" width="478" height="168" rx="4"/>
    </clipPath>
  </defs>

  <!-- Background container -->
  <rect x="0" y="0" width="680" height="285" fill="{PAPER}" rx="4"/>

  <!-- LEFT PANEL: Portugal Overview Map -->
  <rect x="10" y="10" width="170" height="265" fill="{CREAM}" stroke="{RULE}" stroke-width="1" rx="4"/>
  <text x="22" y="29" font-family="Inter Tight, Inter, sans-serif" font-size="9.5" font-weight="800" letter-spacing="0.9" fill="{GARNET_DEEP}">PORTUGAL · 3 CORE TERROIRS</text>

  <!-- Stylized mainland Portugal silhouette (accurate north-south proportions) -->
  <g transform="translate(36, 40) scale(1.02)">
    <!-- Atlantic hint -->
    <text x="-8" y="110" font-family="Inter, sans-serif" font-size="7.5" font-style="italic" fill="{RIVER}" opacity="0.7" transform="rotate(-82 -8 110)">ATLANTIC OCEAN</text>
    <!-- Portugal landmass -->
    <path d="M 38,6 L 58,4 L 78,12 L 96,10 L 106,20 L 100,44 L 90,56 L 94,76 L 86,98 L 92,118 L 86,144 L 92,166 L 80,192 L 82,208 L 62,212 L 32,214 L 22,206 L 26,188 L 32,168 L 28,150 L 18,142 L 26,128 L 16,122 L 24,104 L 20,86 L 28,62 L 32,36 Z"
          fill="{PAPER}" stroke="#8C7E70" stroke-width="1.4" stroke-linejoin="round"/>

    <!-- Alentejo region highlight -->
    <path d="M 30,136 L 88,126 L 86,144 L 92,166 L 80,192 L 32,188 L 32,168 L 28,150 Z"
          fill="{ALENTEJO}" opacity="0.34"/>
    <text x="58" y="164" font-family="Inter Tight, sans-serif" font-size="7.5" font-weight="700" fill="#6B5218" text-anchor="middle">Alentejo</text>

    <!-- Península de Setúbal highlight -->
    <path d="M 22,127 L 37,128 L 35,142 L 20,141 Z" fill="{SETUBAL}" opacity="0.48"/>
    <text x="50" y="138" font-family="Inter Tight, sans-serif" font-size="6.8" font-weight="700" fill="#175456">Setúbal</text>

    <!-- Douro DOC highlight -->
    <path d="M 48,30 L 97,27 L 94,45 L 48,46 Z" fill="{GARNET}" opacity="0.82"/>
    <!-- Douro river across north -->
    <path d="M 30,42 C 45,40 62,36 78,37 C 88,37 97,33 102,30" fill="none" stroke="{RIVER}" stroke-width="1.6"/>
    <!-- Zoom box indicator -->
    <rect x="44" y="24" width="58" height="26" fill="none" stroke="{GARNET_DEEP}" stroke-width="1.3" stroke-dasharray="2.5 2"/>
    <circle cx="67" cy="37" r="3.2" fill="{GOLD}" stroke="{PAPER}" stroke-width="1"/>

    <!-- Cities -->
    <circle cx="26" cy="43" r="2.2" fill="{INK}"/>
    <text x="22" y="45" font-family="Inter, sans-serif" font-size="7.2" font-weight="600" fill="{INK}" text-anchor="end">Porto</text>
    <circle cx="22" cy="126" r="2.2" fill="{INK}"/>
    <text x="18" y="128" font-family="Inter, sans-serif" font-size="7.2" font-weight="600" fill="{INK}" text-anchor="end">Lisbon</text>
    <text x="73" y="20" font-family="Inter Tight, sans-serif" font-size="8" font-weight="800" fill="{GARNET_DEEP}" text-anchor="middle">DOURO</text>
  </g>
  <line x1="142" y1="68" x2="192" y2="52" stroke="{GARNET}" stroke-width="0.9" stroke-dasharray="3 2.5"/>
  <line x1="142" y1="90" x2="192" y2="145" stroke="{GARNET}" stroke-width="0.9" stroke-dasharray="3 2.5"/>

  <!-- TOP RIGHT PANEL: Zoomed Douro Sub-Regions & Cima Corgo -->
  <rect x="192" y="10" width="478" height="168" fill="#F6F1E7" stroke="{RULE}" stroke-width="1" rx="4"/>
  <g clip-path="url(#mapBox)">
    <!-- Sub-region subtle vertical bands -->
    <rect x="192" y="10" width="122" height="168" fill="#EAE2D4" opacity="0.55"/>
    <rect x="314" y="10" width="206" height="168" fill="{GARNET_TINT}" opacity="0.9"/>
    <rect x="520" y="10" width="150" height="168" fill="#EFE8D9" opacity="0.6"/>

    <!-- Sub-region dividers -->
    <line x1="314" y1="10" x2="314" y2="178" stroke="{GARNET_SOFT}" stroke-width="0.9" stroke-dasharray="4 3"/>
    <line x1="520" y1="10" x2="520" y2="178" stroke="{GARNET_SOFT}" stroke-width="0.9" stroke-dasharray="4 3"/>

    <!-- Subtle topographic contour rings -->
    <path d="M 330,45 Q 395,28 455,55 Q 480,68 430,82 Q 360,84 330,45 Z" fill="none" stroke="#D7C8BA" stroke-width="0.8"/>
    <path d="M 350,52 Q 398,38 436,57 Q 452,66 420,74 Q 372,76 350,52 Z" fill="none" stroke="#D7C8BA" stroke-width="0.8"/>
    <path d="M 220,122 Q 280,104 345,126" fill="none" stroke="#D7C8BA" stroke-width="0.8"/>
    <path d="M 535,128 Q 595,112 652,135" fill="none" stroke="#D7C8BA" stroke-width="0.8"/>

    <!-- Tributary rivers: Corgo, Pinhão, Tua, Côa -->
    <path d="M 294,10 C 296,45 302,75 308,108" fill="none" stroke="{RIVER}" stroke-width="1.3" opacity="0.65"/>
    <path d="M 455,10 C 452,42 448,72 445,98" fill="none" stroke="{RIVER}" stroke-width="1.3" opacity="0.65"/>
    <path d="M 520,10 C 522,48 518,76 518,105" fill="none" stroke="{RIVER}" stroke-width="1.5" opacity="0.7"/>
    <path d="M 622,178 C 618,150 615,126 618,102" fill="none" stroke="{RIVER}" stroke-width="1.4" opacity="0.65"/>

    <!-- Main Douro River winding west-to-east -->
    <path d="M 190,118 C 235,124 275,114 310,108 C 350,101 368,118 400,110 C 425,104 438,96 462,99 C 488,103 505,112 528,105 C 558,95 590,104 622,100 C 645,97 662,88 674,84"
          fill="none" stroke="{RIVER_SOFT}" stroke-width="10" stroke-linecap="round"/>
    <path d="M 190,118 C 235,124 275,114 310,108 C 350,101 368,118 400,110 C 425,104 438,96 462,99 C 488,103 505,112 528,105 C 558,95 590,104 622,100 C 645,97 662,88 674,84"
          fill="none" stroke="url(#riverGrad)" stroke-width="4.2" stroke-linecap="round"/>

    <!-- Sub-region headers -->
    <text x="252" y="27" font-family="Inter Tight, sans-serif" font-size="8.5" font-weight="800" letter-spacing="0.8" fill="{INK2}" text-anchor="middle">BAIXO CORGO</text>
    <text x="252" y="38" font-family="Inter, sans-serif" font-size="7.2" fill="{INK3}" text-anchor="middle">Cooler · ~900 mm rain/yr</text>

    <text x="417" y="27" font-family="Inter Tight, sans-serif" font-size="9.5" font-weight="800" letter-spacing="1" fill="{GARNET_DEEP}" text-anchor="middle">CIMA CORGO</text>
    <text x="417" y="38" font-family="Inter, sans-serif" font-size="7.3" font-weight="600" fill="{GARNET}" text-anchor="middle">Heart of the Douro · ~630 mm/yr</text>

    <text x="595" y="27" font-family="Inter Tight, sans-serif" font-size="8.5" font-weight="800" letter-spacing="0.8" fill="{INK2}" text-anchor="middle">DOURO SUPERIOR</text>
    <text x="595" y="38" font-family="Inter, sans-serif" font-size="7.2" fill="{INK3}" text-anchor="middle">Wild &amp; dry · &lt;450 mm/yr</text>

    <!-- River label -->
    <text x="234" y="133" font-family="Inter, sans-serif" font-size="7.5" font-style="italic" font-weight="600" fill="{RIVER}">Douro River</text>
    <text x="526" y="70" font-family="Inter, sans-serif" font-size="6.8" font-style="italic" fill="{RIVER}">Tua R.</text>
    <text x="625" y="148" font-family="Inter, sans-serif" font-size="6.8" font-style="italic" fill="{RIVER}">Côa R.</text>

    <!-- Towns & companion estates -->
    <circle cx="308" cy="108" r="3.4" fill="{SLATE}"/>
    <text x="304" y="124" font-family="Inter, sans-serif" font-size="8" font-weight="700" fill="{INK}" text-anchor="end">Peso da Régua</text>

    <circle cx="445" cy="98" r="3.4" fill="{SLATE}"/>
    <text x="453" y="95" font-family="Inter, sans-serif" font-size="8" font-weight="700" fill="{INK}">Pinhão</text>

    <!-- Sibling Douro estates faintly plotted for context -->
    <circle cx="511" cy="117" r="2.6" fill="{INK3}"/>
    <text x="511" y="130" font-family="Inter, sans-serif" font-size="7" fill="{INK2}" text-anchor="middle">Aciprestes (Ch 3.1)</text>

    <circle cx="622" cy="118" r="2.6" fill="{INK3}"/>
    <text x="622" y="131" font-family="Inter, sans-serif" font-size="7" fill="{INK2}" text-anchor="middle">Ervamoira · CARM</text>

    <circle cx="648" cy="96" r="2.6" fill="{INK3}"/>
    <text x="646" y="83" font-family="Inter, sans-serif" font-size="7" fill="{INK2}" text-anchor="end">Quinta da Leda (Barca Velha)</text>

    <!-- STAR MARKER: QUINTA DO CRASTO (Right / North Bank between Régua and Pinhão) -->
    <circle cx="385" cy="94" r="11" fill="{GARNET}" opacity="0.18"/>
    <circle cx="385" cy="94" r="6" fill="{GARNET}" stroke="{PAPER}" stroke-width="1.8"/>
    <circle cx="385" cy="94" r="2" fill="{GOLD}"/>
    <!-- Callout box -->
    <line x1="385" y1="88" x2="385" y2="71" stroke="{GARNET_DEEP}" stroke-width="1.2"/>
    <rect x="319" y="51" width="132" height="23" rx="3" fill="{SLATE}"/>
    <text x="385" y="61" font-family="Inter Tight, sans-serif" font-size="8.2" font-weight="800" fill="{PAPER}" text-anchor="middle">QUINTA DO CRASTO</text>
    <text x="385" y="70" font-family="JetBrains Mono, monospace" font-size="6.4" fill="#E6C98F" text-anchor="middle">Gouvinhas · 41°10'N 7°38'W</text>

    <!-- Scale bar & North arrow -->
    <g transform="translate(204, 160)">
      <line x1="0" y1="0" x2="54" y2="0" stroke="{INK2}" stroke-width="1.4"/>
      <line x1="0" y1="-3" x2="0" y2="3" stroke="{INK2}" stroke-width="1.2"/>
      <line x1="54" y1="-3" x2="54" y2="3" stroke="{INK2}" stroke-width="1.2"/>
      <text x="27" y="-4" font-family="Inter Tight, sans-serif" font-size="7" font-weight="700" fill="{INK2}" text-anchor="middle">~20 km</text>
    </g>
    <g transform="translate(652, 160)">
      <polygon points="0,-11 -4,-1 0,-3 4,-1" fill="{INK}"/>
      <text x="0" y="8" font-family="Inter Tight, sans-serif" font-size="7.5" font-weight="800" fill="{INK}" text-anchor="middle">N</text>
    </g>
  </g>

  <!-- BOTTOM RIGHT PANEL: South-Facing Amphitheatre Elevation Transect -->
  <rect x="192" y="186" width="478" height="89" fill="{CREAM}" stroke="{RULE}" stroke-width="1" rx="4"/>
  <text x="204" y="199" font-family="Inter Tight, sans-serif" font-size="8.2" font-weight="800" letter-spacing="0.8" fill="{GARNET_DEEP}">ESTATE ELEVATION TRANSECT · RIGHT (SOUTH-FACING) BANK</text>

  <!-- River & terraced schist profile -->
  <path d="M 204,262 L 256,262 L 266,255 L 284,255 L 292,248 L 314,248 L 324,240 L 352,240 L 364,232 L 396,232 L 410,224 L 444,224 L 462,218 L 502,218 L 522,212 L 568,212 L 605,208 L 658,208 L 658,262 Z"
        fill="url(#schistSlope)" stroke="#8E7E6C" stroke-width="1"/>
  <!-- River basin -->
  <rect x="204" y="253" width="52" height="9" fill="{RIVER}" opacity="0.85"/>
  <text x="230" y="249" font-family="Inter Tight, sans-serif" font-size="7" font-weight="700" fill="{RIVER}" text-anchor="middle">Douro River</text>
  <text x="230" y="271" font-family="JetBrains Mono, monospace" font-size="6.8" fill="{INK3}" text-anchor="middle">~100 m</text>

  <!-- Old Vines band (120-450m) -->
  <path d="M 268,253 L 284,253 L 292,246 L 314,246 L 324,238 L 352,238 L 364,230 L 396,230 L 410,222 L 444,222 L 462,216 L 500,216"
        fill="none" stroke="{GARNET}" stroke-width="3.2" stroke-linecap="round"/>
  <line x1="276" y1="265" x2="494" y2="265" stroke="{GARNET}" stroke-width="1.1"/>
  <line x1="276" y1="262.5" x2="276" y2="267.5" stroke="{GARNET}" stroke-width="1.1"/>
  <line x1="494" y1="262.5" x2="494" y2="267.5" stroke="{GARNET}" stroke-width="1.1"/>
  <text x="385" y="272" font-family="Inter Tight, sans-serif" font-size="7.1" font-weight="800" fill="{GARNET_DEEP}" text-anchor="middle">VINHAS VELHAS · 40 ha · 42 LOTS · 120–450 m</text>

  <!-- Estate house & high ridge -->
  <rect x="424" y="216" width="11" height="7" fill="{PAPER}" stroke="{INK}" stroke-width="0.9"/>
  <polygon points="423,216 429.5,211 436,216" fill="{GARNET}"/>
  <text x="429.5" y="208.5" font-family="Inter, sans-serif" font-size="6.7" font-weight="700" fill="{INK}" text-anchor="middle">Quinta House</text>

  <text x="584" y="226" font-family="Inter Tight, sans-serif" font-size="7.4" font-weight="700" fill="{INK2}" text-anchor="middle">Upper Cool Blocks</text>
  <text x="584" y="236" font-family="JetBrains Mono, monospace" font-size="7" fill="{INK3}" text-anchor="middle">up to ~600 m</text>
  <text x="584" y="247" font-family="Inter, sans-serif" font-size="6.8" fill="{INK3}" text-anchor="middle">Grade A Schist (Xisto)</text>
</svg>
"""
    write_svg("ch32-locator-map.svg", svg)


def make_field_blend_mosaic():
    """Old-Vine Field Blend Genetic Mosaic: co-planted parcel matrix + ripening spectrum."""
    rng = random.Random(1615)
    # 7 key Douro castas + heritage mix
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

    # Build a 14x6 parcel grid representing a single mixed Vinha Velha terrace
    cells = []
    gx0, gy0 = 16, 46
    cw, ch, gap = 15, 13, 3.2
    for r in range(6):
        for c in range(14):
            col = rng.choices(colors, weights=weights, k=1)[0]
            x = gx0 + c * (cw + gap)
            y = gy0 + r * (ch + gap)
            cells.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cw}" height="{ch}" rx="2.5" fill="{col}" opacity="0.92"/>')

    # Legend & role bars on the right
    legend_rows = []
    lx = 294
    ly0 = 46
    for i, (name, col, role, _) in enumerate(varieties):
        y = ly0 + i * 16.5
        legend_rows.append(
            f'<rect x="{lx}" y="{y}" width="10" height="10" rx="2" fill="{col}"/>'
            f'<text x="{lx+16}" y="{y+8.2}" font-family="Inter, sans-serif" font-size="8.2" font-weight="700" fill="{INK}">{name}</text>'
            f'<text x="556" y="{y+8.2}" font-family="Inter, sans-serif" font-size="7.5" fill="{INK2}" text-anchor="end">{role}</text>'
        )

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 570 198" width="100%">
  <rect x="0" y="0" width="570" height="198" fill="{CREAM}" stroke="{RULE}" stroke-width="1" rx="4"/>

  <text x="16" y="21" font-family="Inter Tight, sans-serif" font-size="9.5" font-weight="800" letter-spacing="0.9" fill="{GARNET_DEEP}">THE FIELD-BLEND MOSAIC · 25 TO 30 CO-PLANTED CASTAS</text>
  <text x="16" y="34" font-family="Inter, sans-serif" font-size="7.8" fill="{INK2}">Unlike modern single-variety blocks, Quinta do Crasto's 42 old-vine lots (~70 yrs) interplant dozens of native grapes harvested together.</text>

  <!-- Left: Mixed vine parcel matrix -->
  {"".join(cells)}
  <text x="16" y="154" font-family="Inter Tight, sans-serif" font-size="7.5" font-weight="800" fill="{GARNET_DEEP}">WHY NATURE'S BLEND WORKS:</text>
  <text x="16" y="166" font-family="Inter, sans-serif" font-size="7.2" fill="{INK2}">Early ripeners (Tinta Barroca, Roriz) give lush fruit</text>
  <text x="16" y="177" font-family="Inter, sans-serif" font-size="7.2" fill="{INK2}">while late ripeners (Tinto Cão, Touriga Franca) hold</text>
  <text x="16" y="188" font-family="Inter, sans-serif" font-size="7.2" fill="{INK2}">bright acidity — buffering heat at ~3,000 L/ha.</text>

  <!-- Right: Variety role legend -->
  <line x1="280" y1="45" x2="280" y2="188" stroke="{RULE}" stroke-width="1"/>
  {"".join(legend_rows)}

  <!-- Zero Merlot Stamp -->
  <rect x="294" y="164" width="262" height="22" rx="3" fill="#E8F1EC" stroke="{FOREST}" stroke-width="0.9"/>
  <text x="425" y="178" font-family="Inter Tight, sans-serif" font-size="8" font-weight="800" letter-spacing="0.5" fill="{FOREST}" text-anchor="middle">100% INDIGENOUS DOURO FIELD BLEND · 0% MERLOT</text>
</svg>
"""
    write_svg("ch32-field-blend-mosaic.svg", svg)


def make_sensory_profile():
    """Tasting structure bars + Three-Tier Aromatic Architecture (Primary, Secondary, Tertiary)."""
    metrics = [
        ("Body &amp; Concentration", 8.8, "Full, dense, layered"),
        ("Tannin Grip", 8.5, "Firm, velvety, fine-grained"),
        ("Freshness / Acidity", 8.0, "Lively 5.8 g/L schist lift"),
        ("Oak Integration", 7.8, "18 mo · 85% FR / 15% US"),
        ("Cellar Longevity", 9.0, "15+ years effortless"),
    ]
    bars = []
    y0 = 36
    for i, (label, val, note) in enumerate(metrics):
        y = y0 + i * 26
        bars.append(f'<text x="14" y="{y}" font-family="Inter, sans-serif" font-size="8.4" font-weight="700" fill="{INK}">{label}</text>')
        bars.append(f'<text x="272" y="{y}" font-family="Inter, sans-serif" font-size="7.4" fill="{INK3}" text-anchor="end">{note}</text>')
        # 10 segmented pills
        for k in range(10):
            bx = 14 + k * 25.8
            filled = (k + 1) <= round(val)
            fill = GARNET if filled else "#E4DDD0"
            bars.append(f'<rect x="{bx:.1f}" y="{y+5}" width="22.5" height="6.5" rx="1.8" fill="{fill}"/>')

    # Right side: Three-Layer Aromatic Pyramid / Rings
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 570 176" width="100%">
  <rect x="0" y="0" width="570" height="176" fill="{PAPER}" stroke="{RULE}" stroke-width="1" rx="4"/>

  <!-- Left: Structural Architecture -->
  <text x="14" y="19" font-family="Inter Tight, sans-serif" font-size="9" font-weight="800" letter-spacing="0.8" fill="{GARNET_DEEP}">PALATE STRUCTURE</text>
  {"".join(bars)}

  <line x1="290" y1="14" x2="290" y2="162" stroke="{RULE}" stroke-width="1"/>

  <!-- Right: Three-Layer Aromatic Architecture -->
  <text x="304" y="19" font-family="Inter Tight, sans-serif" font-size="9" font-weight="800" letter-spacing="0.8" fill="{GARNET_DEEP}">AROMATIC LAYERS · YOUNG TO MATURE</text>

  <!-- Layer 1: Primary -->
  <rect x="304" y="30" width="252" height="40" rx="3.5" fill="{GARNET_TINT}" stroke="{GARNET_SOFT}" stroke-width="0.9"/>
  <rect x="304" y="30" width="5" height="40" rx="1.5" fill="{GARNET}"/>
  <text x="317" y="43" font-family="Inter Tight, sans-serif" font-size="7.8" font-weight="800" letter-spacing="0.6" fill="{GARNET_DEEP}">PRIMARY · VINEYARD &amp; OLD-VINE FRUIT</text>
  <text x="317" y="55" font-family="Inter, sans-serif" font-size="7.9" fill="{INK}">Wild blackberry, dark cherry, crushed mulberry,</text>
  <text x="317" y="65" font-family="Inter, sans-serif" font-size="7.9" fill="{INK}">fresh wild <tspan font-style="italic">esteva</tspan> (gum rockrose), mountain herbs</text>

  <!-- Layer 2: Secondary -->
  <rect x="304" y="76" width="252" height="40" rx="3.5" fill="{GOLD_TINT}" stroke="#D8BE86" stroke-width="0.9"/>
  <rect x="304" y="76" width="5" height="40" rx="1.5" fill="{GOLD}"/>
  <text x="317" y="89" font-family="Inter Tight, sans-serif" font-size="7.8" font-weight="800" letter-spacing="0.6" fill="#7D5B1C">SECONDARY · 18 MONTHS IN BARRIQUE</text>
  <text x="317" y="101" font-family="Inter, sans-serif" font-size="7.9" fill="{INK}">Fine French cedar, clove, dark cocoa, black pepper,</text>
  <text x="317" y="111" font-family="Inter, sans-serif" font-size="7.9" fill="{INK}">whisper of toasted vanilla from 15% American oak</text>

  <!-- Layer 3: Tertiary -->
  <rect x="304" y="122" width="252" height="40" rx="3.5" fill="#ECEAEF" stroke="#B6B0BF" stroke-width="0.9"/>
  <rect x="304" y="122" width="5" height="40" rx="1.5" fill="{SLATE}"/>
  <text x="317" y="135" font-family="Inter Tight, sans-serif" font-size="7.8" font-weight="800" letter-spacing="0.6" fill="{SLATE}">TERTIARY · 8+ YEARS IN UNFILTERED BOTTLE</text>
  <text x="317" y="147" font-family="Inter, sans-serif" font-size="7.9" fill="{INK}">Wet schist graphite, woodland floor, dried fig,</text>
  <text x="317" y="157" font-family="Inter, sans-serif" font-size="7.9" fill="{INK}">cured tobacco leaf, supple savory leather</text>
</svg>
"""
    write_svg("ch32-sensory-profile.svg", svg)


def make_evolution_curve():
    """16-Year Cellar Evolution Curve from Harvest to Mature Elegance."""
    # Smooth complexity curve points (x: year 0..16 mapped to 46..546, y: bottom 136 -> top 54)
    def px(yr):
        return 46 + (yr / 16.0) * 500

    pts = [
        (0, 132), (1.5, 126), (2.5, 116), (4, 92), (6, 66),
        (8, 55), (10, 53), (12, 58), (14, 68), (16, 80)
    ]
    path_d = f"M {px(pts[0][0]):.1f},{pts[0][1]}"
    for i in range(1, len(pts)):
        x0, y0 = px(pts[i - 1][0]), pts[i - 1][1]
        x1, y1 = px(pts[i][0]), pts[i][1]
        mx = (x0 + x1) / 2
        path_d += f" C {mx:.1f},{y0} {mx:.1f},{y1} {x1:.1f},{y1}"

    area_d = path_d + f" L {px(16):.1f},136 L {px(0):.1f},136 Z"

    ticks = []
    for yr in [0, 2, 4, 6, 8, 10, 12, 14, 16]:
        x = px(yr)
        lbl = "Harvest" if yr == 0 else f"+{yr} yr"
        ticks.append(f'<line x1="{x:.1f}" y1="136" x2="{x:.1f}" y2="141" stroke="{INK3}" stroke-width="1"/>')
        ticks.append(f'<text x="{x:.1f}" y="152" font-family="JetBrains Mono, monospace" font-size="7.3" fill="{INK2}" text-anchor="middle">{lbl}</text>')

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 570 168" width="100%">
  <defs>
    <linearGradient id="curveFill" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{GARNET}" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="{GARNET}" stop-opacity="0.03"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="570" height="168" fill="{CREAM}" stroke="{RULE}" stroke-width="1" rx="4"/>
  <text x="16" y="19" font-family="Inter Tight, sans-serif" font-size="9" font-weight="800" letter-spacing="0.8" fill="{GARNET_DEEP}">CELLAR EVOLUTION &amp; DECANTING TIMELINE (YEARS FROM VINTAGE)</text>

  <!-- Phase background bands -->
  <rect x="{px(0):.1f}" y="28" width="{px(2.5)-px(0):.1f}" height="108" fill="#E8E1D5" opacity="0.7"/>
  <rect x="{px(2.5):.1f}" y="28" width="{px(5.5)-px(2.5):.1f}" height="108" fill="#F2E7E5" opacity="0.6"/>
  <rect x="{px(5.5):.1f}" y="28" width="{px(12)-px(5.5):.1f}" height="108" fill="{GARNET_TINT}" opacity="0.95"/>
  <rect x="{px(12):.1f}" y="28" width="{px(16)-px(12):.1f}" height="108" fill="{GOLD_TINT}" opacity="0.75"/>

  <!-- Phase labels at top (clean clearance above curve peak) -->
  <text x="{px(1.25):.1f}" y="39" font-family="Inter Tight, sans-serif" font-size="6.8" font-weight="800" fill="{INK3}" text-anchor="middle">WINERY</text>
  <text x="{px(4.0):.1f}" y="39" font-family="Inter Tight, sans-serif" font-size="7" font-weight="800" fill="{GARNET}" text-anchor="middle">YOUTHFUL GRIP</text>
  <text x="{px(8.75):.1f}" y="39" font-family="Inter Tight, sans-serif" font-size="7.5" font-weight="800" fill="{GARNET_DEEP}" text-anchor="middle">★ PRIME HARMONY WINDOW</text>
  <text x="{px(14.0):.1f}" y="39" font-family="Inter Tight, sans-serif" font-size="7" font-weight="800" fill="#7D5B1C" text-anchor="middle">TERTIARY MATURITY</text>

  <!-- Horizontal guide -->
  <line x1="46" y1="136" x2="546" y2="136" stroke="{INK2}" stroke-width="1"/>
  {"".join(ticks)}

  <!-- Filled complexity curve -->
  <path d="{area_d}" fill="url(#curveFill)"/>
  <path d="{path_d}" fill="none" stroke="{GARNET}" stroke-width="2.6" stroke-linecap="round"/>

  <!-- Milestone dots -->
  <circle cx="{px(2.5):.1f}" cy="116" r="3.5" fill="{SLATE}" stroke="{PAPER}" stroke-width="1.3"/>
  <text x="{px(2.5)+6:.1f}" y="122" font-family="Inter, sans-serif" font-size="6.9" font-weight="700" fill="{SLATE}">Unfiltered Release</text>

  <circle cx="{px(4.2):.1f}" cy="88" r="3.2" fill="{GARNET}" stroke="{PAPER}" stroke-width="1.2"/>
  <text x="{px(4.2):.1f}" y="105" font-family="Inter, sans-serif" font-size="6.9" font-weight="600" fill="{GARNET_DEEP}" text-anchor="middle">Decant 60 min</text>

  <circle cx="{px(9.2):.1f}" cy="53.5" r="4.2" fill="{GOLD}" stroke="{GARNET_DEEP}" stroke-width="1.6"/>
  <text x="{px(9.2):.1f}" y="73" font-family="Inter, sans-serif" font-size="7.2" font-weight="700" fill="{GARNET_DEEP}" text-anchor="middle">Peak complexity (e.g. 2015–2019 now)</text>

  <circle cx="{px(14.0):.1f}" cy="68" r="3.2" fill="#7D5B1C" stroke="{PAPER}" stroke-width="1.2"/>
  <text x="{px(14.0):.1f}" y="87" font-family="Inter, sans-serif" font-size="6.9" font-weight="600" fill="#7D5B1C" text-anchor="middle">Stand 24 h · decant</text>
  <text x="{px(14.0):.1f}" y="97" font-family="Inter, sans-serif" font-size="6.9" font-weight="600" fill="#7D5B1C" text-anchor="middle">gently off sediment</text>
</svg>
"""
    write_svg("ch32-evolution-curve.svg", svg)


if __name__ == "__main__":
    make_locator_map()
    make_field_blend_mosaic()
    make_sensory_profile()
    make_evolution_curve()
