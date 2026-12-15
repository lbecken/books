#!/usr/bin/env python3
"""
Generate all vector SVG diagrams for Part 3 Douro wine monographs:
  - ch31: Quinta dos Aciprestes Reserva
  - ch33: Duas Quintas Reserva
  - ch34: CARM Grande Reserva (+ thermal-shock cooling diagram)
  - ch35: Barca Velha (+ 21 declared vintages 1952-2015 & 1983->2015 blend shift)
(ch32 Quinta do Crasto SVGs already exist via ch32_crasto.py.)
"""
from wine_charts import (
    make_douro_locator, make_blend_panel, make_sensory_profile, make_evolution_curve,
    write_svg, THEMES, GOLD, GOLD_TINT, SLATE, INK, INK2, INK3, PAPER, CREAM, RULE, FOREST
)

CRIM, CRIM_DEEP, CRIM_SOFT, CRIM_TINT = THEMES['douro']


def gen_ch31_aciprestes():
    make_douro_locator(
        'ch31-locator.svg',
        'QUINTA DOS ACIPRESTES', 'Soutelo do Douro · Cima Corgo',
        472, 114, 'cima',
        'ELEVATION PROFILE · LEFT BANK OVERLOOKING THE TUA CONFLUENCE',
        [(200, 250), (280, 240), (380, 214), (485, 204), (585, 224), (665, 244)],
        [(245, 244, 'Douro & Tua (~110m)', 'Warm river gorge'),
         (440, 206, 'Parcels 15–18 (~260–340m)', 'Schist cypress slopes'),
         (605, 228, 'Upper Ridge (~400m)', 'Cool night breezes')],
        'CIMA CORGO · ~650 mm rain · 100+ ha estate'
    )
    make_blend_panel(
        'ch31-blend.svg', 'douro',
        'PARCELS 15, 16, 17 & 18 · PURE TOURIGA DUET',
        'Selected specifically from four north-to-east schist parcels planted to Portugal\'s two noble Tourigas.',
        [
            ('Touriga Nacional', 60, CRIM, 'Dark violet, bergamot, firm frame'),
            ('Touriga Franca', 40, '#A9434F', 'Wild rose, gum rockrose, supple silk'),
        ],
        '100% INDIGENOUS DOURO TOURIGA BLEND · 0% MERLOT',
        ['Exact proportions flex slightly with vintage heat; Touriga Nacional leads aromatic power,',
         'while Touriga Franca polishes the mid-palate for effortless everyday dinner-table poise.']
    )
    make_sensory_profile(
        'ch31-sensory.svg', 'douro',
        [
            ('Body &amp; Concentration', 7.8, 'Medium-full, polished'),
            ('Tannin Grip', 7.5, 'Fine, round yet firm'),
            ('Freshness / Acidity', 8.0, 'Crisp berry tension'),
            ('Oak Integration', 7.4, '12 mo French barrique'),
            ('Cellar Longevity', 8.0, '10–15 years effortless'),
        ],
        ('Ripe red &amp; black plum, crushed blackberry,', 'wild violet, redcurrant &amp; fresh mountain herbs'),
        ('Subtle French oak spice, light toasted vanilla,', 'fine cedar pencil &amp; dark cocoa'),
        ('Warm schist mineral, dried cherry, bay leaf,', 'smooth leather &amp; savory dried plum'),
        sec_head='SECONDARY · 12 MONTHS FRENCH BARRIQUE',
        tert_head='TERTIARY · 7–15 YEARS IN BOTTLE'
    )
    make_evolution_curve(
        'ch31-evolution.svg', 'douro', 15, 2.0, 4.0, 10.5,
        'Sweet spot (e.g. 2018–2021 now)', 'Decant 30–45 min', 'Silky savory maturity'
    )


def gen_ch33_duas_quintas():
    make_douro_locator(
        'ch33-locator.svg',
        'ERVAMOIRA &amp; BONS ARES', 'Douro Superior · Two Estates',
        604, 114, 'superior',
        'TWO-TERROIR TRANSECT · LOW CÔA SCHIST (140m) + HIGH GRANITE PLATEAU (600m)',
        [(196, 248), (275, 244), (355, 238), (470, 212), (575, 198), (665, 206)],
        [(270, 244, 'Q. de Ervamoira (110–210m)', 'Hot dry Côa schist · power'),
         (445, 216, 'Slope Transition', '+400 m vertical lift'),
         (585, 198, 'Q. dos Bons Ares (600m)', 'Cool granite · acid &amp; perfume')],
        'DOURO SUPERIOR · 110 m Schist + 600 m Granite'
    )
    make_blend_panel(
        'ch33-blend.svg', 'douro',
        'THE TWO-ESTATE BLEND · POWER MEETS ALTITUDE',
        'João Nicolau de Almeida pioneered single-varietal block research at Ervamoira paired with cool Bons Ares granite.',
        [
            ('Touriga Nacional', 64, CRIM, 'Dominant spine, violet &amp; blackberry'),
            ('Touriga Franca', 24, '#A9434F', 'Silky wild-herb grace &amp; esteva'),
            ('Tinta Barroca &amp; V.V.', 12, GOLD, 'Plush dark fruit &amp; complex bass note'),
        ],
        '100% DOURO SUPERIOR NATIVE BLEND · 0% MERLOT',
        ['Ervamoira schist gives rich dark fruit density; 600 m Bons Ares granite injects razor-bright',
         'acidity — creating a rare Douro Superior red that feels electric even in blistering vintages.']
    )
    make_sensory_profile(
        'ch33-sensory.svg', 'douro',
        [
            ('Body &amp; Concentration', 8.8, 'Dense, focused, noble'),
            ('Tannin Grip', 8.7, 'Chiseled granite-schist'),
            ('Freshness / Acidity', 8.6, '600 m Bons Ares lift'),
            ('Oak Integration', 8.0, '18 mo barrique &amp; foudre'),
            ('Cellar Longevity', 9.2, '15–20+ years'),
        ],
        ('Wild blackcurrant, crushed violet, bergamot,', 'crushed slate, eucalyptus &amp; dried rockrose'),
        ('Refined French oak cedar, roasted coffee bean,', 'black cardamom, dark chocolate &amp; clove'),
        ('Graphite, wet granite, cured tobacco leaf,', 'black fig, truffle &amp; taut mineral persistence'),
        sec_head='SECONDARY · 18 MONTHS FRENCH OAK',
        tert_head='TERTIARY · 10–20 YEARS IN BOTTLE'
    )
    make_evolution_curve(
        'ch33-evolution.svg', 'douro', 18, 3.0, 6.0, 13.5,
        'Peak granite-schist poise (2015–2019)', 'Decant 60–90 min', 'Stand 24h · noble cedar'
    )


def gen_ch34_carm():
    make_douro_locator(
        'ch34-locator.svg',
        'CARM · ALMENDRA', 'Douro Superior · Organic Pioneer',
        626, 86, 'superior',
        'CONTINENTAL EXTREME · ALMENDRA HIGH-SUN ORGANIC PARCELS (150–420m)',
        [(196, 250), (290, 232), (410, 212), (520, 206), (610, 216), (668, 226)],
        [(235, 242, 'Douro River (~130m)', 'Summer heat trap (44 °C)'),
         (425, 210, 'Quinta das Marvalhas', 'Organic old schist vines'),
         (600, 216, 'Almendra Plateau (~400m)', 'Dry wind · zero rot')],
        'ALMENDRA · 100% Organic · <400 mm rain/yr'
    )
    # Bespoke CARM blend + thermal shock panel (570x188)
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 570 188" width="100%">
  <rect x="0" y="0" width="570" height="188" fill="{CREAM}"/>
  <rect x="0" y="0" width="570" height="3" fill="{CRIM}"/>
  <text x="14" y="19" font-family="Inter Tight, sans-serif" font-size="9.0" font-weight="800" letter-spacing="0.8" fill="{CRIM_DEEP}">ORGANIC BLEND TRIO &amp; THERMAL-SHOCK EXTRACTION</text>
  <text x="14" y="31" font-family="Inter, sans-serif" font-size="7.5" fill="{INK2}">Chilling sunlit Almendra berries rapidly before shallow-tank fermentation locks violet aromatics &amp; crisp pH.</text>

  <!-- Left: 3 grape bars -->
  <text x="14" y="50" font-family="Inter Tight, sans-serif" font-size="7.6" font-weight="800" fill="{INK}">CARM GRANDE RESERVA BLEND</text>
  <rect x="14" y="57" width="104" height="18" fill="{CRIM}"/><text x="66" y="69" font-family="Inter Tight, sans-serif" font-size="7.5" font-weight="800" fill="{PAPER}" text-anchor="middle">T. Nacional ~40%</text>
  <rect x="120" y="57" width="90" height="18" fill="#A9434F"/><text x="165" y="69" font-family="Inter Tight, sans-serif" font-size="7.5" font-weight="800" fill="{PAPER}" text-anchor="middle">T. Franca ~35%</text>
  <rect x="212" y="57" width="64" height="18" fill="{GOLD}"/><text x="244" y="69" font-family="Inter Tight, sans-serif" font-size="7.4" font-weight="800" fill="{PAPER}" text-anchor="middle">Roriz ~25%</text>

  <text x="14" y="92" font-family="Inter, sans-serif" font-size="7.4" fill="{INK}"><b>• Certified Organic:</b> Dry continental winds prevent</text>
  <text x="20" y="103" font-family="Inter, sans-serif" font-size="7.4" fill="{INK2}">fungal rot without synthetic fungicides.</text>
  <text x="14" y="118" font-family="Inter, sans-serif" font-size="7.4" fill="{INK}"><b>• Extra-Fine French Oak:</b> 18–20 mo in 100% new</text>
  <text x="20" y="129" font-family="Inter, sans-serif" font-size="7.4" fill="{INK2}">fine-grain French barriques builds mocha velvet.</text>
  <text x="14" y="144" font-family="Inter, sans-serif" font-size="7.4" fill="{INK}"><b>• Olive Oil Royalty:</b> Same hills win 14× Mario</text>
  <text x="20" y="155" font-family="Inter, sans-serif" font-size="7.4" fill="{INK2}">Solinas Awards ("Nobel Prize of Olive Oil").</text>

  <line x1="288" y1="42" x2="288" y2="158" stroke="{RULE}" stroke-width="1"/>

  <!-- Right: Thermal shock mini graph -->
  <text x="300" y="50" font-family="Inter Tight, sans-serif" font-size="7.6" font-weight="800" fill="{CRIM_DEEP}">THERMAL-SHOCK CHILLING CURVE</text>
  <rect x="300" y="57" width="256" height="90" fill="{PAPER}" stroke="{RULE}" stroke-width="0.8"/>
  <text x="305" y="70" font-family="JetBrains Mono, monospace" font-size="6.6" fill="#A2323E">32°C Field Heat</text>
  <text x="305" y="139" font-family="JetBrains Mono, monospace" font-size="6.6" fill="#1D4B7A">10°C Cold Soak</text>
  <path d="M 308,66 L 348,136 L 408,136 C 430,132 440,86 472,86 L 548,92" fill="none" stroke="{CRIM}" stroke-width="2.6"/>
  <circle cx="348" cy="136" r="3.4" fill="#1D4B7A"/>
  <text x="378" y="129" font-family="Inter, sans-serif" font-size="6.7" font-weight="700" fill="#1D4B7A" text-anchor="middle">12–24h cold soak</text>
  <circle cx="485" cy="86" r="3.4" fill="{CRIM}"/>
  <text x="495" y="79" font-family="Inter, sans-serif" font-size="6.7" font-weight="700" fill="{CRIM_DEEP}" text-anchor="middle">22–26°C shallow vat</text>

  <rect x="14" y="162" width="542" height="19" fill="#E8F1EC"/>
  <rect x="14" y="162" width="4" height="19" fill="{FOREST}"/>
  <text x="285" y="174.5" font-family="Inter Tight, sans-serif" font-size="7.8" font-weight="800" letter-spacing="0.6" fill="{FOREST}" text-anchor="middle">100% CERTIFIED ORGANIC DOURO SUPERIOR · 0% MERLOT</text>
</svg>"""
    write_svg('ch34-blend-thermal.svg', svg)

    make_sensory_profile(
        'ch34-sensory.svg', 'douro',
        [
            ('Body &amp; Concentration', 9.2, 'Opulent, dark, muscular'),
            ('Tannin Grip', 8.8, 'Firm, sculpted, velvety'),
            ('Freshness / Acidity', 8.2, 'Thermal-shock poise'),
            ('Oak Integration', 8.6, '18–20 mo new French'),
            ('Cellar Longevity', 9.2, '15–20 years'),
        ],
        ('Wild blackberry compote, dark plum, black licorice,', 'crushed wild lavender, rockrose &amp; warm slate'),
        ('Roasted espresso bean, dark bittersweet cocoa,', 'toasted French cedar, clove &amp; sweet spice'),
        ('Balsamic fig, graphite, smoked black pepper,', 'saddle leather &amp; dense savory mineral tail'),
        sec_head='SECONDARY · 18–20 MO NEW FRENCH OAK',
        tert_head='TERTIARY · 10–20 YEARS IN BOTTLE'
    )
    make_evolution_curve(
        'ch34-evolution.svg', 'douro', 18, 3.0, 6.0, 14.0,
        'Grand harmony (2015–2019 prime now)', 'Decant 60–90 min', 'Stand 24h · plush cedar'
    )


def gen_ch35_barca_velha():
    make_douro_locator(
        'ch35-locator.svg',
        'QUINTA DA LEDA · BARCA VELHA', 'Almendra (120–280m) + High Mêda (650m)',
        632, 92, 'superior',
        'TWO-ALTITUDE ICON ARCHITECTURE · QUINTA DA LEDA + HIGH-ALTITUDE MÊDA',
        [(194, 248), (305, 242), (425, 224), (545, 200), (630, 194), (670, 202)],
        [(280, 242, 'Q. da Leda (120–280m)', '170 ha · Depth &amp; velvet'),
         (445, 220, 'Douro Superior Slope', 'Dry schist thermal engine'),
         (615, 195, 'High Mêda (~600–650m)', 'Electric pH 3.60 freshness')],
        'ONLY 21 DECLARED VINTAGES SINCE 1952'
    )
    # Bespoke 570x188: 21 Declared Vintages Timeline + 1983 -> 2015 Blend Evolution!
    vintages = ['1952','1953','1954','1955','1957','1964','1965','1966','1978','1981','1982',
                '1983','1985','1991','1995','1999','2000','2004','2008','2011','2015']
    pills = []
    for idx, yr in enumerate(vintages):
        col = idx % 11
        row = idx // 11
        px = 14 + col * 49.5
        py = 44 + row * 21
        hl = yr in ('1952', '1999', '2004', '2011', '2015')
        bg = CRIM if hl else SLATE
        pills.append(f'<rect x="{px:.1f}" y="{py}" width="45" height="16" fill="{bg}"/>')
        pills.append(f'<text x="{px+22.5:.1f}" y="{py+11}" font-family="JetBrains Mono, monospace" font-size="7.2" font-weight="700" fill="{PAPER}" text-anchor="middle">{yr}</text>')

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 570 188" width="100%">
  <rect x="0" y="0" width="570" height="188" fill="{CREAM}"/>
  <rect x="0" y="0" width="570" height="3" fill="{CRIM}"/>
  <text x="14" y="19" font-family="Inter Tight, sans-serif" font-size="9.0" font-weight="800" letter-spacing="0.8" fill="{CRIM_DEEP}">THE TWENTY-ONE DECLARED VINTAGES (1952–2015) &amp; BLEND SHIFT</text>
  <text x="14" y="31" font-family="Inter, sans-serif" font-size="7.4" fill="{INK2}">Highlighted: 1952 (Ice Debut) · 1999 (French Oak Era) · 2004 (Quinta da Leda Era) · 2011 &amp; 2015 (Modern Summits).</text>
  {"".join(pills)}

  <line x1="14" y1="92" x2="556" y2="92" stroke="{RULE}" stroke-width="0.9"/>
  <text x="14" y="106" font-family="Inter Tight, sans-serif" font-size="7.8" font-weight="800" fill="{CRIM_DEEP}">EVOLUTION OF THE BARCA VELHA BLEND · 1983 VS. 2015</text>

  <!-- 1983 bar -->
  <text x="14" y="122" font-family="JetBrains Mono, monospace" font-size="7.4" font-weight="700" fill="{INK2}">1983</text>
  <rect x="50" y="112" width="354" height="14" fill="{GOLD}"/><text x="227" y="122" font-family="Inter, sans-serif" font-size="7.2" font-weight="700" fill="{PAPER}" text-anchor="middle">Tinta Roriz ~70% (Historic Era)</text>
  <rect x="405" y="112" width="151" height="14" fill="#A9434F"/><text x="480" y="122" font-family="Inter, sans-serif" font-size="7.0" font-weight="700" fill="{PAPER}" text-anchor="middle">T. Franca / Nacional ~30%</text>

  <!-- 2015 bar -->
  <text x="14" y="144" font-family="JetBrains Mono, monospace" font-size="7.4" font-weight="700" fill="{CRIM_DEEP}">2015</text>
  <rect x="50" y="134" width="217" height="15" fill="#A9434F"/><text x="158" y="144.5" font-family="Inter, sans-serif" font-size="7.2" font-weight="700" fill="{PAPER}" text-anchor="middle">Touriga Franca 43%</text>
  <rect x="268" y="134" width="202" height="15" fill="{CRIM}"/><text x="369" y="144.5" font-family="Inter, sans-serif" font-size="7.2" font-weight="700" fill="{PAPER}" text-anchor="middle">Touriga Nacional 40%</text>
  <rect x="471" y="134" width="51" height="15" fill="#3B1D36"/><text x="496" y="144.5" font-family="Inter, sans-serif" font-size="6.7" font-weight="700" fill="{PAPER}" text-anchor="middle">Sousão 10%</text>
  <rect x="523" y="134" width="33" height="15" fill="{SLATE}"/><text x="539" y="144.5" font-family="Inter, sans-serif" font-size="6.2" font-weight="700" fill="{PAPER}" text-anchor="middle">7%</text>

  <rect x="14" y="160" width="542" height="20" fill="#E8F1EC"/>
  <rect x="14" y="160" width="4" height="20" fill="{FOREST}"/>
  <text x="285" y="173" font-family="Inter Tight, sans-serif" font-size="7.7" font-weight="800" letter-spacing="0.55" fill="{FOREST}" text-anchor="middle">2015 ADDITIONS: 5% TINTO CÃO + 2% TINTA RORIZ · 100% INDIGENOUS DOURO · 0% MERLOT</text>
</svg>"""
    write_svg('ch35-barca-vintages.svg', svg)

    make_sensory_profile(
        'ch35-sensory.svg', 'douro',
        [
            ('Body &amp; Concentration', 9.2, 'Regal, architectural'),
            ('Tannin Grip', 9.4, 'Silken iron core'),
            ('Freshness / Acidity', 9.3, 'pH 3.60 · 10% Sousão'),
            ('Oak Integration', 9.0, '18 mo 75% new French'),
            ('Cellar Longevity', 10.0, '35–50+ years legendary'),
        ],
        ('Wild dark plum, black cherry, cracked black pepper,', 'pine balsam, gum rockrose &amp; crushed slate'),
        ('Havana cedar box, fine French oak spice, clove,', 'subtle dark cocoa &amp; roasted hazelnut'),
        ('Cigar leaf, truffle, forest floor, dried fig,', 'saddle leather &amp; transcendent stony finish'),
        sec_head='SECONDARY · 18 MO FRENCH OAK + 7 YRS GAIA',
        tert_head='TERTIARY · 15–50+ YEARS IN BOTTLE'
    )
    make_evolution_curve(
        'ch35-evolution.svg', 'douro', 40, 8.5, 14.0, 30.0,
        'Transcendent peak (1995–2011 icons)', 'Decant 90 min young', 'Stand 48h · pour slow'
    )


if __name__ == '__main__':
    gen_ch31_aciprestes()
    gen_ch33_duas_quintas()
    gen_ch34_carm()
    gen_ch35_barca_velha()
    print('All Part 3 Douro SVGs generated.')
