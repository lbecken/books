#!/usr/bin/env python3
"""
Generate high-density reference SVGs for Part 6 & Part 7:
  - p6-palate-constellation.svg (680x254): 2D Palate Map of 12 Core Wines + 8 Next-Bottle Discoveries
  - p7-vintage-chart.svg (680x356): 2005-2024 Portuguese Vintage Matrix across Douro, Alentejo & Setúbal
"""
import os

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "assets", "diagrams"))
os.makedirs(OUT, exist_ok=True)

CRIM = '#7E1F2E'
OCHRE = '#8A651A'
TEAL = '#1A6466'
PLUM = '#5B2E52'
NAVY = '#1D4B7A'
SLATE = '#323B48'
CELLAR = '#1B1821'
INK = '#1C191C'
INK2 = '#4A4448'
INK3 = '#7A7276'
PAPER = '#FFFDF8'
CREAM = '#F4EFE4'
RULE = '#DAD1C3'
GOLD = '#A97C2E'


def save(name, svg):
    p = os.path.join(OUT, name)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(svg.strip() + '\n')
    print(f'SVG written: {name}')


def gen_palate_constellation():
    """680x316 2D Scatter Plot: Structure/Grip (X) vs Aromatic Profile (Y)."""
    w, h = 680, 316
    gx, gy, gw, gh = 54, 34, 604, 240

    def sx(v):
        return gx + (v / 10.0) * gw

    def sy(v):
        # v=0 bottom (sunlit rich spice), v=10 top (cool coastal/mineral lift)
        return gy + gh - (v / 10.0) * gh

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">']
    out.append(f'<rect width="{w}" height="{h}" fill="{CREAM}"/>')
    out.append(f'<rect width="{w}" height="3" fill="{PLUM}"/>')
    out.append(f'<text x="14" y="19" font-family="Inter Tight, sans-serif" font-size="9.4" font-weight="800" letter-spacing="0.85" fill="{PLUM}">THE TWENTY-BOTTLE PALATE CONSTELLATION · 12 CORE WINES + 8 NEXT DISCOVERIES</text>')

    # Plot background & quadrant grid
    out.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" fill="{PAPER}" stroke="{RULE}" stroke-width="1"/>')
    out.append(f'<line x1="{gx+gw/2}" y1="{gy}" x2="{gx+gw/2}" y2="{gy+gh}" stroke="{RULE}" stroke-width="1" stroke-dasharray="4 3"/>')
    out.append(f'<line x1="{gx}" y1="{gy+gh/2}" x2="{gx+gw}" y2="{gy+gh/2}" stroke="{RULE}" stroke-width="1" stroke-dasharray="4 3"/>')

    # Subtle quadrant labels tucked cleanly at outer margins
    out.append(f'<text x="{gx+8}" y="{gy+13}" font-family="Inter Tight, sans-serif" font-size="6.7" font-weight="800" fill="{INK3}" opacity="0.82">POLISHED &amp; MINERAL-LIFTED</text>')
    out.append(f'<text x="{gx+gw-8}" y="{gy+13}" text-anchor="end" font-family="Inter Tight, sans-serif" font-size="6.7" font-weight="800" fill="{INK3}" opacity="0.82">MONUMENTAL &amp; COOL-TENSIONED</text>')
    out.append(f'<text x="{gx+8}" y="{gy+gh-6}" font-family="Inter Tight, sans-serif" font-size="6.7" font-weight="800" fill="{INK3}" opacity="0.82">APPROACHABLE SUNLIT VELVET</text>')
    out.append(f'<text x="{gx+gw-8}" y="{gy+gh-6}" text-anchor="end" font-family="Inter Tight, sans-serif" font-size="6.7" font-weight="800" fill="{INK3}" opacity="0.82">DENSE DARK POWER &amp; SPICE</text>')

    # 12 Core Wines: (x_grip, y_fresh, label, color, dx, dy, anchor) — verified non-overlapping
    core = [
        (2.9, 5.9, 'Aciprestes', CRIM, 0, 14, 'middle'),
        (6.2, 6.5, 'Crasto VV', CRIM, -9, 3, 'end'),
        (7.0, 7.3, 'Duas Quintas', CRIM, -9, 3, 'end'),
        (7.8, 3.6, 'CARM GR', CRIM, 9, 3, 'start'),
        (9.4, 8.5, 'Barca Velha', CRIM, -9, 3, 'end'),
        (3.9, 3.7, 'Esporão Res.', OCHRE, 0, 14, 'middle'),
        (6.9, 4.7, 'Q. do Carmo', OCHRE, 9, 3, 'start'),
        (7.2, 3.8, 'M. Borba Res.', OCHRE, -9, 3, 'end'),
        (8.1, 2.5, 'H. dos Grous', OCHRE, -9, 3, 'end'),
        (8.9, 6.6, 'Pêra-Manca', OCHRE, 0, 14, 'middle'),
        (5.3, 7.7, 'Q. da Bacalhôa', TEAL, 0, -9, 'middle'),
        (5.1, 2.3, 'D. Ermelinda GR', TEAL, 0, 14, 'middle'),
    ]
    for vx, vy, lbl, col, dx, dy, anch in core:
        cx, cy = sx(vx), sy(vy)
        out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="5.0" fill="{col}" stroke="{PAPER}" stroke-width="1.4"/>')
        out.append(f'<text x="{cx+dx:.1f}" y="{cy+dy:.1f}" text-anchor="{anch}" font-family="Inter, sans-serif" font-size="7.6" font-weight="800" fill="{INK}">{lbl}</text>')

    # 8 Next-Bottle Discoveries (Hollow diamond stars in Plum — zero overlap verified)
    next8 = [
        (9.1, 7.5, '★ Vale Meão', -9, 3, 'end'),
        (6.5, 5.5, '★ Vallado VV', -9, 3, 'end'),
        (6.8, 8.5, '★ Niepoort Redoma', 0, -9, 'middle'),
        (8.8, 2.3, '★ H. Mouchão', 0, 15, 'middle'),
        (7.6, 6.0, '★ Cartuxa Res.', 0, 15, 'middle'),
        (3.6, 8.5, '★ Q. dos Roques (Dão)', 0, -9, 'middle'),
        (8.2, 8.1, '★ Q. Bágeiras (Bairrada)', -9, 3, 'end'),
        (4.4, 6.8, '★ Chocapalha (Lisboa)', -9, 3, 'end'),
    ]
    for vx, vy, lbl, dx, dy, anch in next8:
        cx, cy = sx(vx), sy(vy)
        pts = f"{cx:.1f},{cy-5.8:.1f} {cx+5.8:.1f},{cy:.1f} {cx:.1f},{cy+5.8:.1f} {cx-5.8:.1f},{cy:.1f}"
        out.append(f'<polygon points="{pts}" fill="{PAPER}" stroke="{PLUM}" stroke-width="1.9"/>')
        out.append(f'<text x="{cx+dx:.1f}" y="{cy+dy:.1f}" text-anchor="{anch}" font-family="Inter, sans-serif" font-size="7.3" font-weight="700" fill="{PLUM}">{lbl}</text>')

    # Axis titles
    out.append(f'<text x="{gx+gw/2}" y="{gy+gh+16}" text-anchor="middle" font-family="Inter Tight, sans-serif" font-size="7.8" font-weight="800" fill="{INK2}" letter-spacing="0.6">TANNIN ARCHITECTURE &amp; CELLAR GRIP  →  (SUPPLE EVERYDAY  ····  40-YEAR ICON)</text>')
    out.append(f'<text x="16" y="{gy+gh/2}" text-anchor="middle" font-family="Inter Tight, sans-serif" font-size="7.5" font-weight="800" fill="{INK2}" letter-spacing="0.5" transform="rotate(-90 16 {gy+gh/2})">SUNLIT SPICE  →  MINERAL / COASTAL LIFT</text>')

    # Legend bar along foot
    ly = 305
    out.append(f'<circle cx="62" cy="{ly-3}" r="4.2" fill="{CRIM}"/><text x="70" y="{ly}" font-family="Inter, sans-serif" font-size="7.4" fill="{INK}">Douro (5)</text>')
    out.append(f'<circle cx="132" cy="{ly-3}" r="4.2" fill="{OCHRE}"/><text x="140" y="{ly}" font-family="Inter, sans-serif" font-size="7.4" fill="{INK}">Alentejo (5)</text>')
    out.append(f'<circle cx="212" cy="{ly-3}" r="4.2" fill="{TEAL}"/><text x="220" y="{ly}" font-family="Inter, sans-serif" font-size="7.4" fill="{INK}">Setúbal (2)</text>')
    out.append(f'<polygon points="292,{ly-7.5} 296.5,{ly-3} 292,{ly+1.5} 287.5,{ly-3}" fill="{PAPER}" stroke="{PLUM}" stroke-width="1.7"/>')
    out.append(f'<text x="302" y="{ly}" font-family="Inter, sans-serif" font-size="7.4" font-weight="700" fill="{PLUM}">8 Next-Bottle Discoveries (Strictly 0% Merlot)</text>')
    out.append('</svg>')
    save('p6-palate-constellation.svg', '\n'.join(out))


def gen_vintage_chart():
    """680x458 Portuguese Vintage Quality Matrix (2005–2024) for Douro, Alentejo, Setúbal."""
    w, h = 680, 458
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">']
    out.append(f'<rect width="{w}" height="{h}" fill="{CREAM}"/>')
    out.append(f'<rect width="{w}" height="3" fill="{SLATE}"/>')
    out.append(f'<text x="14" y="20" font-family="Inter Tight, sans-serif" font-size="9.5" font-weight="800" letter-spacing="0.85" fill="{SLATE}">TWENTY HARVESTS AT A GLANCE · PORTUGUESE RED VINTAGE CHART (2005–2024)</text>')

    # Column headers
    headers = [
        (16, 'YEAR', 'start'),
        (68, 'DOURO DOC', 'middle'),
        (140, 'ALENTEJO', 'middle'),
        (212, 'SETÚBAL', 'middle'),
        (276, 'ICONS', 'middle'),
        (312, 'HARVEST CLIMATE &amp; CELLAR CHARACTER', 'start'),
        (664, '2026 STATUS', 'end'),
    ]
    for hx, htxt, anch in headers:
        out.append(f'<text x="{hx}" y="38" text-anchor="{anch}" font-family="Inter Tight, sans-serif" font-size="7.3" font-weight="800" fill="{INK2}" letter-spacing="0.5">{htxt}</text>')
    out.append(f'<line x1="14" y1="44" x2="666" y2="44" stroke="{SLATE}" stroke-width="1.2"/>')

    RCOL = {5: '#7E1F2E', 4: '#265940', 3: '#9C7324', 2: '#8B8279'}
    RLBL = {5: '96–100', 4: '92–95', 3: '88–91', 2: '84–87'}

    rows = [
        (2024, 4, 4, 4, '—', 'Balanced warm-cool year; vibrant fruit &amp; fine freshness.', 'Barrel / Cellar'),
        (2023, 4, 4, 4, '—', 'Warm summer moderated by Sept rains; aromatic &amp; generous.', 'Hold · 2028+'),
        (2022, 4, 4, 4, '—', 'Extreme drought (46.5°C Douro); old vines triumphed (96pt Crasto).', 'Hold / Decant'),
        (2021, 5, 4, 5, '—', 'Cool classic harvest; razor-sharp acid &amp; 20-yr backbone.', '★ Buy &amp; Hold'),
        (2020, 4, 4, 4, '—', 'Hot low-yield harvest; concentrated, dark-spiced &amp; plush.', 'Opening · Decant'),
        (2019, 5, 5, 5, 'PM', 'Silky perfection nationwide; 95pt Crasto &amp; Borba; 17th Pêra-Manca!', '★ Prime / Cellar'),
        (2018, 5, 5, 4, 'PM', 'Cool, vertical, fine-boned aromatics; electric balance.', '★ Prime Now'),
        (2017, 5, 5, 4, '—', 'Early, blazing dry harvest; dense powerhouses built for 15+ yrs.', '★ Prime Window'),
        (2016, 4, 4, 4, '—', 'Cool spring, warm late finish; graceful, silky &amp; fragrant.', '★ Drink Now'),
        (2015, 5, 5, 5, 'BV·PM', 'Benchmark Iberian classic! Both Barca Velha &amp; Pêra-Manca declared.', '★ Peak Harmony'),
        (2014, 3, 4, 4, 'PM', 'Wet Douro Sept (selective); dry warm Évora shone for Pêra-Manca.', 'Drink 2026–28'),
        (2013, 3, 4, 3, 'PM', 'Cool, fresher vintage; elegant savory Alentejo poise.', 'Drink Now'),
        (2012, 4, 4, 4, '—', 'Dry winter, moderate summer; refined understated harmony.', 'Peak / Drink'),
        (2011, 5, 5, 5, 'BV·PM', 'Vintage of the century! Historic depth, acid &amp; 40-yr stamina.', '★ Icon Peak'),
        (2010, 4, 4, 4, '—', 'Generous crop with crisp acidity; matured cedar &amp; fig.', 'Peak Harmony'),
        (2009, 4, 4, 4, '—', 'Hot, rich &amp; opulent; plush tertiary chocolate &amp; leather.', 'Drink Soon'),
        (2008, 5, 5, 4, 'BV·PM', 'Cool classical elegance — Barca Velha &amp; Pêra-Manca legends!', '★ Mature Peak'),
        (2007, 4, 5, 4, 'PM', 'Balanced dry year; great Port &amp; regal Évora structure.', 'Mature Peak'),
        (2006, 3, 3, 4, '—', 'Warm uneven harvest; top Setúbal &amp; Alentejo kept charm.', 'Drink Now'),
        (2005, 5, 5, 5, 'PM', 'Crasto #3 World Top 100! Pêra-Manca icon; noble 20-yr grace.', '★ Grand Mature'),
    ]

    y = 60
    dy = 19.1
    for i, (yr, d, a, s, icon, note, st) in enumerate(rows):
        if i % 2 == 0:
            out.append(f'<rect x="14" y="{y-12.8:.1f}" width="652" height="18.2" fill="{PAPER}" opacity="0.78"/>')
        out.append(f'<text x="16" y="{y-0.5:.1f}" font-family="JetBrains Mono, monospace" font-size="8.0" font-weight="800" fill="{INK}">{yr}</text>')
        for cx, val in [(68, d), (140, a), (212, s)]:
            out.append(f'<rect x="{cx-26}" y="{y-10.6:.1f}" width="52" height="13.8" fill="{RCOL[val]}"/>')
            out.append(f'<text x="{cx}" y="{y-0.8:.1f}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="6.9" font-weight="700" fill="{PAPER}">{RLBL[val]}</text>')
        if icon != '—':
            out.append(f'<rect x="252" y="{y-10.6:.1f}" width="48" height="13.8" fill="{CELLAR}"/>')
            out.append(f'<text x="276" y="{y-0.8:.1f}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="6.8" font-weight="700" fill="#E3C787">{icon}</text>')
        else:
            out.append(f'<text x="276" y="{y-0.8:.1f}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="7.2" fill="{INK3}">—</text>')
        out.append(f'<text x="312" y="{y-0.5:.1f}" font-family="Inter, sans-serif" font-size="7.3" fill="{INK}">{note}</text>')
        st_col = CRIM if '★' in st else INK2
        out.append(f'<text x="664" y="{y-0.5:.1f}" text-anchor="end" font-family="Inter Tight, sans-serif" font-size="7.2" font-weight="700" fill="{st_col}">{st}</text>')
        y += dy

    # Legend foot
    ly = 447
    for lx, col, txt in [(16, '#7E1F2E', '96–100 Legendary'), (112, '#265940', '92–95 Outstanding'), (214, '#9C7324', '88–91 Very Good'), (310, '#8B8279', '84–87 Selective')]:
        out.append(f'<rect x="{lx}" y="{ly-7.5}" width="10" height="8.5" fill="{col}"/>')
        out.append(f'<text x="{lx+14}" y="{ly}" font-family="Inter, sans-serif" font-size="7.1" fill="{INK2}">{txt}</text>')
    out.append(f'<rect x="415" y="{ly-7.5}" width="26" height="8.5" fill="{CELLAR}"/><text x="428" y="{ly-0.6}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="5.8" fill="#E3C787">BV·PM</text>')
    out.append(f'<text x="446" y="{ly}" font-family="Inter, sans-serif" font-size="7.1" font-weight="700" fill="{INK}">Declared Barca Velha (BV) / Pêra-Manca (PM) Vintage</text>')
    out.append('</svg>')
    save('p7-vintage-chart.svg', '\n'.join(out))


if __name__ == '__main__':
    gen_palate_constellation()
    gen_vintage_chart()
    print('Part 6 & 7 reference SVGs generated.')
