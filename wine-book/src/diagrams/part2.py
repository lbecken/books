#!/usr/bin/env python3
"""
Generate vector SVG diagrams for Part 2: The Craft (Terracotta #9E4A24 palette).
Outputs to ../../assets/diagrams/p2-*.svg
"""
import os

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'assets', 'diagrams'))
os.makedirs(OUT, exist_ok=True)

TERR = '#9E4A24'
TERR_DARK = '#703114'
TERR_SOFT = '#F4E8E0'
CRIM = '#7E1F2E'
GOLD = '#8A651A'
TEAL = '#1A6466'
NAVY = '#1D4B7A'
CELLAR = '#1B1821'
INK = '#1E1A18'
INK2 = '#4E4742'
MUTED = '#7A716A'
PAPER = '#FAF7F1'
CREAM = '#F3EFE6'
RULE = '#D6CFC2'

FONT_SANS = "Inter, 'Liberation Sans', sans-serif"
FONT_SERIF = "Newsreader, Georgia, serif"
FONT_MONO = "'JetBrains Mono', monospace"

def save(name, svg):
    p = os.path.join(OUT, name)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(svg.strip() + '\n')
    print(f'Wrote {name}')


def gen_castas_matrix(filename, title, subtitle, rows, accent_main):
    """Compact structural profile bar matrix for 6 grapes x 4 traits."""
    w, h = 680, 198
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">']
    out.append(f'<rect width="{w}" height="{h}" fill="{CREAM}"/>')
    out.append(f'<line x1="0" y1="0" x2="{w}" y2="0" stroke="{accent_main}" stroke-width="2.5"/>')
    out.append(f'<text x="16" y="21" font-family="{FONT_SANS}" font-size="9.5" font-weight="800" fill="{INK}" letter-spacing="0.9">{title}</text>')
    out.append(f'<text x="{w-16}" y="21" text-anchor="end" font-family="{FONT_MONO}" font-size="8" fill="{MUTED}">{subtitle}</text>')

    cols = [
        ('SKIN & COLOR', 186, CRIM),
        ('TANNIN GRIP', 310, TERR),
        ('ACIDITY', 434, NAVY),
        ('AROMATIC LIFT', 558, GOLD),
    ]
    for cname, cx, ccol in cols:
        out.append(f'<text x="{cx}" y="42" font-family="{FONT_SANS}" font-size="7.6" font-weight="800" fill="{ccol}" letter-spacing="0.6">{cname}</text>')

    out.append(f'<line x1="16" y1="48" x2="{w-16}" y2="48" stroke="{RULE}" stroke-width="0.9"/>')

    y0 = 67
    dy = 22.5
    bar_w = 104
    for i, (gname, tag, vals) in enumerate(rows):
        y = y0 + i * dy
        if i % 2 == 0:
            out.append(f'<rect x="12" y="{y-14}" width="{w-24}" height="21" fill="{PAPER}" opacity="0.65"/>')
        out.append(f'<text x="18" y="{y-1}" font-family="{FONT_SANS}" font-size="9.2" font-weight="700" fill="{INK}">{gname}</text>')
        out.append(f'<text x="172" y="{y-1}" text-anchor="end" font-family="{FONT_MONO}" font-size="7.2" fill="{MUTED}">{tag}</text>')
        for (cname, cx, ccol), val in zip(cols, vals):
            out.append(f'<rect x="{cx}" y="{y-10}" width="{bar_w}" height="8.5" fill="#E3DCD0"/>')
            bw = round(bar_w * (val / 5.0), 1)
            out.append(f'<rect x="{cx}" y="{y-10}" width="{bw}" height="8.5" fill="{ccol}"/>')
            # tick divisions for 1..5 scale
            for t in range(1, 5):
                tx = cx + t * (bar_w / 5.0)
                out.append(f'<line x1="{tx:.1f}" y1="{y-10}" x2="{tx:.1f}" y2="{y-1.5}" stroke="{PAPER}" stroke-width="0.9"/>')
    out.append('</svg>')
    save(filename, '\n'.join(out))


def gen_merlot_science():
    """Two-panel infographic: Skin-to-Pulp Polyphenol Ratio + Palate Evolution Curve."""
    w, h = 680, 206
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">']
    out.append(f'<rect width="{w}" height="{h}" fill="{CREAM}"/>')
    out.append(f'<line x1="0" y1="0" x2="{w}" y2="0" stroke="{TERR}" stroke-width="2.5"/>')

    # Left panel: Skin-to-pulp tannin/acid ratio scatter/bars
    out.append(f'<text x="16" y="20" font-family="{FONT_SANS}" font-size="9" font-weight="800" fill="{INK}" letter-spacing="0.8">SKIN-TO-PULP TANNIN &amp; ACID DENSITY</text>')
    out.append(f'<text x="16" y="32" font-family="{FONT_SANS}" font-size="7.6" fill="{MUTED}">Why smaller, thick-skinned Portuguese castas keep firm structure in heat</text>')

    bars = [
        ('Touriga Nacional', 92, 86, CRIM, 'Tiny berry · very thick skin'),
        ('Alicante Bouschet', 96, 82, '#531926', 'Red flesh + skin (teinturier)'),
        ('Cabernet Sauvignon', 88, 80, TEAL, 'Small berry · firm cassis'),
        ('Aragonez / T. Roriz', 78, 72, GOLD, 'Thick skin · dry backbone'),
        ('Warm-Climate Merlot', 46, 38, '#9A8E84', 'Larger berry · thin skin · low acid'),
    ]
    y = 54
    for name, tannin, acid, col, note in bars:
        out.append(f'<text x="16" y="{y}" font-family="{FONT_SANS}" font-size="8.4" font-weight="700" fill="{INK}">{name}</text>')
        out.append(f'<text x="318" y="{y}" text-anchor="end" font-family="{FONT_MONO}" font-size="6.9" fill="{MUTED}">{note}</text>')
        # Tannin bar
        out.append(f'<rect x="16" y="{y+4}" width="296" height="6.5" fill="#E3DCD0"/>')
        out.append(f'<rect x="16" y="{y+4}" width="{296*tannin/100:.1f}" height="6.5" fill="{col}"/>')
        # Acid bar
        out.append(f'<rect x="16" y="{y+12}" width="296" height="4.5" fill="#E3DCD0"/>')
        out.append(f'<rect x="16" y="{y+12}" width="{296*acid/100:.1f}" height="4.5" fill="{NAVY}" opacity="0.85"/>')
        y += 28

    out.append(f'<rect x="16" y="191" width="10" height="5" fill="{CRIM}"/>')
    out.append(f'<text x="30" y="196" font-family="{FONT_SANS}" font-size="7.2" fill="{INK2}">Skin Phenolic Tannin</text>')
    out.append(f'<rect x="136" y="191" width="10" height="5" fill="{NAVY}"/>')
    out.append(f'<text x="150" y="196" font-family="{FONT_SANS}" font-size="7.2" fill="{INK2}">Natural Acid Retention</text>')

    # Divider
    out.append(f'<line x1="336" y1="14" x2="336" y2="196" stroke="{RULE}" stroke-width="1"/>')

    # Right panel: Palate shape curve (Attack -> Mid-Palate -> Finish)
    px, py, pw, ph = 354, 46, 306, 124
    out.append(f'<text x="354" y="20" font-family="{FONT_SANS}" font-size="9" font-weight="800" fill="{INK}" letter-spacing="0.8">PALATE ARCHITECTURE ON THE TONGUE</text>')
    out.append(f'<text x="354" y="32" font-family="{FONT_SANS}" font-size="7.6" fill="{MUTED}">Tactile grip &amp; freshness from entry to 30-second finish</text>')
    out.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="{PAPER}" stroke="{RULE}" stroke-width="0.8"/>')
    for frac in (0.25, 0.5, 0.75):
        gy = py + ph * frac
        out.append(f'<line x1="{px}" y1="{gy:.1f}" x2="{px+pw}" y2="{gy:.1f}" stroke="#E6E0D5" stroke-width="0.7" stroke-dasharray="3,3"/>')

    # Portuguese Reserva curve: rising vertical spine, sustained crisp finish
    pt_path = f'M {px+8} {py+86} C {px+65} {py+48}, {px+130} {py+24}, {px+185} {py+20} S {px+265} {py+24}, {px+298} {py+34}'
    out.append(f'<path d="{pt_path}" fill="none" stroke="{CRIM}" stroke-width="3"/>')
    # Warm Merlot curve: sweet broad mid-palate peak, rapid soft drop-off
    mer_path = f'M {px+8} {py+62} C {px+55} {py+32}, {px+110} {py+34}, {px+162} {py+58} S {px+245} {py+104}, {px+298} {py+110}'
    out.append(f'<path d="{mer_path}" fill="none" stroke="#9A8E84" stroke-width="2.4" stroke-dasharray="5,3"/>')

    # Labels on curves
    out.append(f'<text x="{px+185}" y="{py+13}" font-family="{FONT_SANS}" font-size="7.8" font-weight="800" fill="{CRIM}">Portuguese Reserva (dry grip &amp; lift)</text>')
    out.append(f'<text x="{px+162}" y="{py+88}" font-family="{FONT_SANS}" font-size="7.6" font-weight="700" fill="#7D7268">Warm Merlot (plush entry, rapid fade)</text>')

    # X-axis labels
    out.append(f'<text x="{px+12}" y="{py+ph+13}" font-family="{FONT_MONO}" font-size="7.3" fill="{INK2}">ENTRY (0–3s)</text>')
    out.append(f'<text x="{px+pw/2}" y="{py+ph+13}" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.3" fill="{INK2}">MID-PALATE</text>')
    out.append(f'<text x="{px+pw-8}" y="{py+ph+13}" text-anchor="end" font-family="{FONT_MONO}" font-size="7.3" fill="{INK2}">FINISH (15–40s)</text>')
    out.append(f'<text x="{px}" y="196" font-family="{FONT_SANS}" font-size="7.2" fill="{MUTED}">Protein &amp; fat in dinner dishes bind dry tannins, unlocking fruit &amp; spice.</text>')
    out.append('</svg>')
    save('p2-merlot-palate-curve.svg', '\n'.join(out))


def gen_fermentation_temp():
    """Red Fermentation Thermal & Extraction Curve."""
    w, h = 680, 186
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">']
    out.append(f'<rect width="{w}" height="{h}" fill="{CREAM}"/>')
    out.append(f'<line x1="0" y1="0" x2="{w}" y2="0" stroke="{TERR}" stroke-width="2.5"/>')
    out.append(f'<text x="16" y="20" font-family="{FONT_SANS}" font-size="9.2" font-weight="800" fill="{INK}" letter-spacing="0.8">RED FERMENTATION THERMAL CURVE · WHY COOLING CHANGED PORTUGAL</text>')
    out.append(f'<text x="{w-16}" y="20" text-anchor="end" font-family="{FONT_MONO}" font-size="7.6" fill="{MUTED}">DAYS 1–24</text>')

    gx, gy, gw, gh = 48, 34, 610, 118
    out.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" fill="{PAPER}" stroke="{RULE}" stroke-width="0.8"/>')

    # Danger zone (>32°C)
    out.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="28" fill="#B23A48" opacity="0.13"/>')
    out.append(f'<text x="{gx+gw-8}" y="{gy+16}" text-anchor="end" font-family="{FONT_SANS}" font-size="7.5" font-weight="800" fill="#8C2332">DANGER ZONE (&gt;32 °C): Jammy cooked fruit · yeast stress · stuck ferment</text>')

    # Sweet spot band (24-28°C)
    out.append(f'<rect x="{gx}" y="{gy+34}" width="{gw}" height="26" fill="{TEAL}" opacity="0.12"/>')
    out.append(f'<text x="{gx+gw-8}" y="{gy+50}" text-anchor="end" font-family="{FONT_SANS}" font-size="7.5" font-weight="700" fill="{TEAL}">IDEAL EXTRACTION (24–28 °C): Color, noble tannins &amp; fresh aromatics</text>')

    # Y ticks: 36, 30, 24, 18, 12
    for temp, yoff in [(36, 10), (30, 34), (24, 60), (18, 86), (12, 110)]:
        yy = gy + yoff
        out.append(f'<line x1="{gx}" y1="{yy}" x2="{gx+gw}" y2="{yy}" stroke="#E6E0D5" stroke-width="0.7"/>')
        out.append(f'<text x="{gx-6}" y="{yy+3}" text-anchor="end" font-family="{FONT_MONO}" font-size="7.6" fill="{INK2}">{temp}°C</text>')

    # Uncontrolled hot ferment (dashed red)
    hot = f'M {gx+10} {gy+62} C {gx+75} {gy+50}, {gx+135} {gy+14}, {gx+210} {gy+8} C {gx+270} {gy+5}, {gx+325} {gy+26}, {gx+375} {gy+44}'
    out.append(f'<path d="{hot}" fill="none" stroke="#B23A48" stroke-width="2" stroke-dasharray="4,3"/>')
    out.append(f'<text x="{gx+195}" y="{gy+25}" font-family="{FONT_SANS}" font-size="7.2" font-weight="700" fill="#8C2332">Pre-1952 unchilled must</text>')

    # Modern controlled curve (bold terracotta)
    ctrl = f'M {gx+10} {gy+108} L {gx+85} {gy+106} C {gx+135} {gy+102}, {gx+165} {gy+44}, {gx+245} {gy+44} C {gx+335} {gy+44}, {gx+385} {gy+56}, {gx+455} {gy+74} L {gx+595} {gy+78}'
    out.append(f'<path d="{ctrl}" fill="none" stroke="{TERR}" stroke-width="3.2"/>')

    # Phase markers along X axis
    phases = [
        (48, '1. COLD SOAK (10–12 °C)', 'Days 1–3 · Color & perfume'),
        (240, '2. ACTIVE FERMENT (24–28 °C)', 'Days 4–12 · Cap punch / pump-over'),
        (430, '3. MACERATION (22–24 °C)', 'Days 13–20 · Tannin polish'),
        (560, '4. MALOLACTIC (~20 °C)', 'Softens malic → lactic'),
    ]
    for px, ptitle, psub in phases:
        out.append(f'<circle cx="{gx+px}" cy="{gy+118}" r="3" fill="{TERR}"/>')
        out.append(f'<text x="{gx+px}" y="{gy+133}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.2" font-weight="800" fill="{INK}">{ptitle}</text>')
        out.append(f'<text x="{gx+px}" y="{gy+144}" text-anchor="middle" font-family="{FONT_SANS}" font-size="6.8" fill="{MUTED}">{psub}</text>')

    out.append('</svg>')
    save('p2-fermentation-temp.svg', '\n'.join(out))


def gen_oak_comparison():
    """Oak Vessel Size (Surface-to-Volume Ratio) + French vs American Oak chemistry."""
    w, h = 680, 194
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">']
    out.append(f'<rect width="{w}" height="{h}" fill="{CREAM}"/>')
    out.append(f'<line x1="0" y1="0" x2="{w}" y2="0" stroke="{TERR}" stroke-width="2.5"/>')
    out.append(f'<text x="16" y="20" font-family="{FONT_SANS}" font-size="9" font-weight="800" fill="{INK}" letter-spacing="0.8">VESSEL SIZE &amp; WOOD CONTACT RATIO</text>')
    out.append(f'<text x="356" y="20" font-family="{FONT_SANS}" font-size="9" font-weight="800" fill="{INK}" letter-spacing="0.8">FRENCH VS. AMERICAN OAK CHEMISTRY</text>')

    # Left: 3 scaled barrel silhouettes + cm2/L ratio
    vessels = [
        (72, 108, 22, 30, '225 L Barrica', '91 cm²/L', 'Max spice & O₂', TERR),
        (178, 98, 30, 40, '500 L Tonneau', '69 cm²/L', 'Subtle framing', GOLD),
        (282, 82, 40, 56, '3,500 L Tonel', '36 cm²/L', 'Pure fruit & age', CRIM),
    ]
    for cx, cy, rx, ry, label, ratio, desc, col in vessels:
        out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{col}" opacity="0.16" stroke="{col}" stroke-width="2"/>')
        out.append(f'<line x1="{cx-rx+3}" y1="{cy-ry*0.45:.1f}" x2="{cx+rx-3}" y2="{cy-ry*0.45:.1f}" stroke="{col}" stroke-width="1.5"/>')
        out.append(f'<line x1="{cx-rx+3}" y1="{cy+ry*0.45:.1f}" x2="{cx+rx-3}" y2="{cy+ry*0.45:.1f}" stroke="{col}" stroke-width="1.5"/>')
        out.append(f'<text x="{cx}" y="{cy+4}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" font-weight="700" fill="{INK}">{ratio}</text>')
        out.append(f'<text x="{cx}" y="156" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.4" font-weight="800" fill="{INK}">{label}</text>')
        out.append(f'<text x="{cx}" y="169" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.3" fill="{MUTED}">{desc}</text>')

    out.append(f'<text x="16" y="185" font-family="{FONT_SANS}" font-size="7.1" fill="{INK2}">Doubling barrel capacity shrinks wood-to-wine surface ratio by ~21%, slowing oak imprint.</text>')
    out.append(f'<line x1="340" y1="14" x2="340" y2="184" stroke="{RULE}" stroke-width="1"/>')

    # Right: Paired bars French vs American oak across 4 compounds
    compounds = [
        ('Fine Ellagitannins (Silky Grip)', 92, 40),
        ('Clove & Dark Spice (Eugenol)', 82, 58),
        ('Sweet Coconut / Vanilla (Lactones)', 42, 94),
        ('Tight-Grain Slow Micro-O₂', 90, 56),
    ]
    y = 44
    for cname, fr, us in compounds:
        out.append(f'<text x="356" y="{y}" font-family="{FONT_SANS}" font-size="8" font-weight="700" fill="{INK}">{cname}</text>')
        # French
        out.append(f'<rect x="356" y="{y+5}" width="280" height="7" fill="#E3DCD0"/>')
        out.append(f'<rect x="356" y="{y+5}" width="{280*fr/100:.1f}" height="7" fill="{TERR}"/>')
        out.append(f'<text x="642" y="{y+11}" font-family="{FONT_MONO}" font-size="6.8" font-weight="700" fill="{TERR}">FR</text>')
        # American
        out.append(f'<rect x="356" y="{y+14}" width="280" height="7" fill="#E3DCD0"/>')
        out.append(f'<rect x="356" y="{y+14}" width="{280*us/100:.1f}" height="7" fill="{GOLD}"/>')
        out.append(f'<text x="642" y="{y+20}" font-family="{FONT_MONO}" font-size="6.8" font-weight="700" fill="{GOLD}">US</text>')
        y += 34

    out.append(f'<text x="356" y="185" font-family="{FONT_SANS}" font-size="7.1" fill="{INK2}">All 12 wines rely on French oak; Crasto (15%) &amp; Esporão blend American oak for spice lift.</text>')
    out.append('</svg>')
    save('p2-oak-comparison.svg', '\n'.join(out))


def gen_serving_decanting():
    """Precision Temperature Scale + Decanting Decision Guide."""
    w, h = 680, 184
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">']
    out.append(f'<rect width="{w}" height="{h}" fill="{CREAM}"/>')
    out.append(f'<line x1="0" y1="0" x2="{w}" y2="0" stroke="{TERR}" stroke-width="2.5"/>')
    out.append(f'<text x="16" y="20" font-family="{FONT_SANS}" font-size="9.2" font-weight="800" fill="{INK}" letter-spacing="0.8">THE SERVING THERMOMETER · WHY 16–18 °C UNLOCKS EVERY RESERVA</text>')

    # Horizontal temperature scale from 8°C to 24°C
    sx, sy, sw, sh = 24, 42, 632, 26
    # Zones: 8-12 (Brancos), 12-15 (Light reds/cellar), 15-16 (transition), 16-18 (SWEET SPOT), 18-24 (Too warm)
    def tx(t):
        return sx + (t - 8.0) / 16.0 * sw

    zones = [
        (8, 12, '#3B7EA1', 'CRISP BRANCOS (9–11 °C)'),
        (12, 16, '#6D8C78', 'CELLAR COOL (12–15 °C)'),
        (16, 18.5, CRIM, 'IDEAL 16–18 °C'),
        (18.5, 24, '#C86D51', 'TOO WARM (&gt;20 °C · ALCOHOL DOMINATES)'),
    ]
    for t0, t1, col, label in zones:
        x0, x1 = tx(t0), tx(t1)
        out.append(f'<rect x="{x0:.1f}" y="{sy}" width="{x1-x0:.1f}" height="{sh}" fill="{col}"/>')
        out.append(f'<text x="{(x0+x1)/2:.1f}" y="{sy+16}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.2" font-weight="800" fill="#FFFFFF">{label}</text>')

    # Highlight frame around 16-18.5
    out.append(f'<rect x="{tx(16):.1f}" y="{sy-4}" width="{tx(18.5)-tx(16):.1f}" height="{sh+8}" fill="none" stroke="{CELLAR}" stroke-width="2.2"/>')

    # Degree ticks
    for t in range(8, 25, 2):
        x = tx(t)
        out.append(f'<line x1="{x:.1f}" y1="{sy+sh}" x2="{x:.1f}" y2="{sy+sh+6}" stroke="{INK2}" stroke-width="1"/>')
        out.append(f'<text x="{x:.1f}" y="{sy+sh+17}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8" font-weight="700" fill="{INK}">{t}°C</text>')

    # Bottom 3-column Decanting Protocol Strip inside SVG
    cards = [
        (24, 'YOUNG RESERVA (2–5 YRS)', '45–90 min decant', 'Splash-decant into a wide carafe to soften firm mountain tannins and open dark berry &amp; herb perfume.', TERR),
        (238, 'PRIME MATURITY (6–12 YRS)', '30–45 min decant', 'Gentle pour to lift secondary leather, cedar &amp; graphite while checking for early natural sediment.', GOLD),
        (452, 'AGED / UNFILTERED (12+ YRS)', 'Stand 24h · pour slow', 'Pour steadily over a light source; stop at the shoulder sediment and serve within 45 min.', CRIM),
    ]
    for cx, ctitle, ctime, cdesc, col in cards:
        out.append(f'<rect x="{cx}" y="100" width="204" height="72" fill="{PAPER}" stroke="{RULE}" stroke-width="0.9"/>')
        out.append(f'<rect x="{cx}" y="100" width="204" height="4" fill="{col}"/>')
        out.append(f'<text x="{cx+10}" y="118" font-family="{FONT_SANS}" font-size="7.6" font-weight="800" fill="{col}" letter-spacing="0.4">{ctitle}</text>')
        out.append(f'<text x="{cx+10}" y="131" font-family="{FONT_SERIF}" font-size="10.5" font-weight="700" fill="{INK}">{ctime}</text>')
        # wrap cdesc manually into 2 lines
        words = cdesc.split(' ')
        line1, line2 = [], []
        for wd in words:
            if len(' '.join(line1 + [wd])) <= 40:
                line1.append(wd)
            else:
                line2.append(wd)
        out.append(f'<text x="{cx+10}" y="146" font-family="{FONT_SANS}" font-size="7.2" fill="{INK2}">{" ".join(line1)}</text>')
        out.append(f'<text x="{cx+10}" y="157" font-family="{FONT_SANS}" font-size="7.2" fill="{INK2}">{" ".join(line2[:7])}</text>')
        if len(line2) > 7:
            out.append(f'<text x="{cx+10}" y="167" font-family="{FONT_SANS}" font-size="7.2" fill="{INK2}">{" ".join(line2[7:])}</text>')

    out.append('</svg>')
    save('p2-serving-decanting.svg', '\n'.join(out))


if __name__ == '__main__':
    gen_castas_matrix(
        'p2-douro-castas-bars.svg',
        'DOURO NOBLE CASTAS · STRUCTURAL FINGERPRINT (1–5 SCALE)',
        'PART 3 ARCHITECTS',
        [
            ('Touriga Nacional', 'King · Bergamot', [5.0, 4.7, 4.2, 5.0]),
            ('Touriga Franca', 'Silk · Esteva', [4.2, 4.0, 3.8, 4.6]),
            ('Tinta Roriz', 'Spine · Plum', [4.3, 4.2, 3.6, 3.7]),
            ('Tinta Barroca', 'Plush · Slope', [3.6, 3.3, 3.2, 3.5]),
            ('Tinto Cão', 'Acid · Spice', [4.4, 4.3, 4.9, 4.2]),
            ('Sousão', 'Teinturier · Ink', [5.0, 4.6, 5.0, 3.8]),
        ],
        TERR
    )
    gen_castas_matrix(
        'p2-south-castas-bars.svg',
        'ALENTEJO, SETÚBAL &amp; STRATEGIC ALLIES · STRUCTURAL FINGERPRINT',
        'PARTS 4 &amp; 5 ARCHITECTS',
        [
            ('Alicante Bouschet', 'Red-Flesh Ink', [5.0, 4.8, 4.3, 4.0]),
            ('Aragonez', 'Alentejo Core', [4.2, 4.1, 3.7, 3.8]),
            ('Trincadeira', 'Mint · Elegance', [3.9, 3.8, 4.5, 4.6]),
            ('Castelão', 'Setúbal Sands', [3.8, 4.0, 4.3, 4.1]),
            ('Cabernet Sauvignon', 'Cassis · Frame', [4.7, 4.9, 4.2, 4.3]),
            ('Syrah', 'Pepper · Depth', [4.6, 4.2, 4.0, 4.5]),
        ],
        GOLD
    )
    gen_merlot_science()
    gen_fermentation_temp()
    gen_oak_comparison()
    gen_serving_decanting()
    print('All Part 2 diagrams generated.')
