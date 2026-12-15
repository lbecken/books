#!/usr/bin/env python3
"""
Generate all 20 vector SVG diagrams for Part 4 Alentejo monographs:
  - ch41: Esporão Reserva (Reguengos de Monsaraz)
  - ch42: Quinta do Carmo (Estremoz / Serra d'Ossa)
  - ch43: Marquês de Borba Reserva (Borba / Estremoz white marble)
  - ch44: Herdade dos Grous Reserva (Albernoa / Beja + 35->10°C chilling & 25-day curve)
  - ch45: Pêra-Manca Tinto (Évora + 17 Declared Vintages 1990-2019 & Cartuxa 48-mo timeline)
"""
from wine_charts import (
    make_alentejo_locator, make_blend_panel, make_sensory_profile, make_evolution_curve,
    write_svg, THEMES, GOLD, GOLD_TINT, SLATE, INK, INK2, INK3, PAPER, CREAM, RULE, FOREST
)

OCHRE, OCHRE_DEEP, OCHRE_SOFT, OCHRE_TINT = THEMES['alentejo']
CRIM = '#7E1F2E'


def gen_ch41_esporao():
    make_alentejo_locator(
        'ch41-locator.svg',
        'HERDADE DO ESPORÃO', 'Reguengos de Monsaraz · DOC Alentejo',
        (488, 114),
        'ESTATE TRANSECT · 1,840 HA BOUNDARIES UNCHANGED SINCE 1267',
        [(196, 236), (295, 224), (405, 214), (515, 224), (605, 234), (668, 244)],
        [(275, 226, 'Granite Plots (~240m)', 'Fragrant mineral lift'),
         (430, 216, 'Torre do Esporão (1457)', 'Clay-schist heart · organic'),
         (600, 234, 'Alqueva Lake Edge', 'Micro-climate cooling')],
        'REGUENGOS · 100% Organic since 2019 · 1,840 ha'
    )
    make_blend_panel(
        'ch41-blend.svg', 'alentejo',
        'THE ESPORÃO RESERVA SYMPHONY · ORGANIC ALENTEJO BLEND',
        'Five distinct varieties harvested and vinified separately across steel, concrete tulips, and marble lagares.',
        [
            ('Aragonez', 26, OCHRE, 'Savory dark plum &amp; spice backbone'),
            ('Alicante Bouschet', 22, '#531926', 'Crimson teinturier color &amp; cocoa'),
            ('Touriga Nacional', 20, CRIM, 'Bergamot perfume &amp; noble tannin'),
            ('Trincadeira &amp; Cab S.', 32, '#1A6466', 'Wild mint acid + firm cassis frame'),
        ],
        '100% CERTIFIED ORGANIC ALENTEJO DOC · 0% MERLOT',
        ['Vintage ratios adjust slightly each harvest (2022/23 benchmark shown); Touriga Franca &amp; Syrah',
         'appear in trace lots while zero Merlot ever enters this benchmark Reguengos flagship.']
    )
    make_sensory_profile(
        'ch41-sensory.svg', 'alentejo',
        [
            ('Body &amp; Concentration', 8.5, 'Generous, velvety, dry'),
            ('Tannin Grip', 7.8, 'Supple yet savory firm'),
            ('Freshness / Acidity', 8.0, 'Crisp 6.0 g/L · pH 3.61'),
            ('Oak Integration', 8.0, '12 mo French &amp; US oak'),
            ('Cellar Longevity', 8.2, '8–12+ years'),
        ],
        ('Ripe blackberry, black plum, wild Alentejo herbs,', 'crushed bay leaf &amp; warm cracked black pepper'),
        ('Sweet clove, toasted cedar, dark cocoa nibs,', 'warm vanilla spice from 50% American oak'),
        ('Cured tobacco leaf, dried fig, savory earth,', 'smooth leather &amp; lingering dry mineral finish'),
        sec_head='SECONDARY · 12 MO FRENCH &amp; AMERICAN OAK',
        tert_head='TERTIARY · 6–12 YEARS IN BOTTLE'
    )
    make_evolution_curve(
        'ch41-evolution.svg', 'alentejo', 14, 2.0, 4.0, 9.5,
        'Lush harmony (2018–2021 drinking prime)', 'Decant 30–45 min', 'Tobacco &amp; spice velvet'
    )


def gen_ch42_carmo():
    make_alentejo_locator(
        'ch42-locator.svg',
        'QUINTA DO CARMO', 'Estremoz · Foothills of Serra d\'Ossa',
        (468, 76),
        'FOOTHILL TRANSECT · COOL SERRA D\'OSSA AIR MEETS CLAY-SCHIST SLOPES',
        [(194, 238), (288, 224), (390, 206), (510, 198), (610, 222), (668, 236)],
        [(265, 228, 'Estremoz Plains (~360m)', 'Historic white-marble belt'),
         (418, 204, 'Quinta do Carmo (~420m)', 'Clay-schist · slow ripening'),
         (545, 202, 'Serra d\'Ossa (650m)', 'Cool mountain night drafts')],
        'ESTREMOZ · Lafite Heritage (1992–2008) · Bacalhôa'
    )
    make_blend_panel(
        'ch42-blend.svg', 'alentejo',
        'QUINTA DO CARMO RESERVA · BORDEAUX DISCIPLINE IN ALENTEJO',
        'Bottled only in top harvests; classic Tinto adds Trincadeira while Reserva locks onto structured power.',
        [
            ('Alicante Bouschet', 38, '#531926', 'Opaque color, dark cocoa &amp; iron grip'),
            ('Aragonez', 34, OCHRE, 'Savory Estremoz plum &amp; dried herb'),
            ('Cabernet Sauvignon', 18, '#1A6466', 'Lafite-era cassis &amp; cedar architecture'),
            ('Syrah', 10, CRIM, 'Cracked pepper &amp; orange-blossom lift'),
        ],
        '100% MERLOT-FREE ESTREMOZ FLAGSHIP · 18 MO NEW FRENCH ALLIER OAK',
        ['Aragonez &amp; Syrah pick mid-September; thick-skinned Alicante Bouschet &amp; Cabernet hang into',
         'late September before 7–15 days post-ferment maceration and 18 months in new Allier barrels.']
    )
    make_sensory_profile(
        'ch42-sensory.svg', 'alentejo',
        [
            ('Body &amp; Concentration', 8.9, 'Regal, dense, structured'),
            ('Tannin Grip', 8.8, 'Firm Left-Bank elegance'),
            ('Freshness / Acidity', 8.1, 'Serra d\'Ossa cool lift'),
            ('Oak Integration', 8.6, '18 mo new French Allier'),
            ('Cellar Longevity', 9.0, '12–18+ years'),
        ],
        ('Wild black cherry, ripe blackberry, orange blossom,', 'wild thyme &amp; crushed Estremoz schist'),
        ('Fine roasted coffee bean, Allier French cedar,', 'dark chocolate, nutmeg &amp; toasted hazelnut'),
        ('Cigar box, cured leather, savory black olive,', 'dried plum &amp; aristocratic dry mineral tail'),
        sec_head='SECONDARY · 18 MO NEW FRENCH ALLIER OAK',
        tert_head='TERTIARY · 8–18 YEARS IN BOTTLE'
    )
    make_evolution_curve(
        'ch42-evolution.svg', 'alentejo', 18, 3.0, 6.0, 14.0,
        'Aristocratic peak (2015–2018 prime now)', 'Decant 60 min young', 'Stand 24h · cedar silk'
    )


def gen_ch43_borba():
    make_alentejo_locator(
        'ch43-locator.svg',
        'MARQUÊS DE BORBA RES.', 'Estremoz / Borba · White Marble Belt',
        (506, 67),
        'GEOLOGICAL TRANSECT · ALKALINE WHITE MARBLE &amp; SCHIST (VILA SANTA)',
        [(194, 240), (305, 224), (425, 206), (540, 212), (620, 226), (668, 236)],
        [(285, 226, 'Estremoz Marble Belt', 'Alkaline chalky freshness'),
         (445, 206, 'Vila Santa Vineyards (~430m)', 'Schist &amp; crystalline limestone'),
         (605, 224, 'Borba DOC Slopes', 'Cool Alto Alentejo nights')],
        'BORBA DOC · Foot-Trodden in White Marble Lagares'
    )
    make_blend_panel(
        'ch43-blend.svg', 'alentejo',
        'MARQUÊS DE BORBA RESERVA · STRICTLY 0% MERLOT FORMULA',
        'Unlike entry Colheita (which sometimes adds Merlot), Reserva locks onto pure marble-lagar architecture.',
        [
            ('Aragonez', 35, OCHRE, 'Red-black plum &amp; savory Borba core'),
            ('Alicante Bouschet', 30, '#531926', 'Deep ink pigment &amp; muscular velvet'),
            ('Trincadeira', 20, CRIM, 'Wild mint, eucalyptus &amp; bright acid'),
            ('Cabernet Sauvignon', 15, '#1A6466', 'Linear cassis tension &amp; cedar spine'),
        ],
        'RESERVA = STRICTLY 0% MERLOT · FOOT-TRODDEN IN WHITE MARBLE LAGARES',
        ['Hand-harvested at dawn into 15 kg boxes, foot-trodden 4–5 days in gleaming Estremoz marble',
         'lagares, then aged 18 months in small new French barrels — 2019 awarded 95 pts (Wine Advocate).']
    )
    make_sensory_profile(
        'ch43-sensory.svg', 'alentejo',
        [
            ('Body &amp; Concentration', 9.0, 'Dense, seamless, rich'),
            ('Tannin Grip', 8.6, 'Marble-lagar velvet firm'),
            ('Freshness / Acidity', 8.5, 'Chalky balsamic tension'),
            ('Oak Integration', 8.4, '18 mo new French oak'),
            ('Cellar Longevity', 9.0, '12–16+ years'),
        ],
        ('Dark blackberry, crushed wild herbs, eucalyptus,', 'balsamic pine resin &amp; ripe black cherry'),
        ('French cedar, fine espresso toast, clove,', 'dark truffle cocoa &amp; subtle vanilla bean'),
        ('Black truffle, forest floor, cured tobacco,', 'savory slate &amp; polished long mineral finish'),
        sec_head='SECONDARY · 18 MO SMALL NEW FRENCH OAK',
        tert_head='TERTIARY · 8–16 YEARS IN BOTTLE'
    )
    make_evolution_curve(
        'ch43-evolution.svg', 'alentejo', 16, 3.0, 5.5, 13.0,
        'Velvet harmony (2017–2019 95-pt prime)', 'Decant 60 min young', 'Truffle &amp; balsamic silk'
    )


def gen_ch44_grous():
    make_alentejo_locator(
        'ch44-locator.svg',
        'HERDADE DOS GROUS', 'Albernoa · 17 km S of Beja (Baixo Alentejo)',
        (462, 146),
        'BAIXO ALENTEJO TRANSECT · 730 HA ESTATE, ARTIFICIAL LAKE &amp; CLAY-SCHIST',
        [(194, 236), (300, 224), (425, 228), (520, 240), (600, 226), (668, 222)],
        [(285, 226, 'Clay-Schist Ridges (~210m)', 'Water-retaining winter clay'),
         (445, 230, 'Grous Vineyards', 'Alicante B. · T. Nacional · T. Miúda'),
         (528, 240, 'Estate Micro-Lake', 'Migratory cranes &amp; cool air')],
        'BAIXO ALENTEJO · 35 °C → 10 °C Chilling · 25-Day Skin Contact'
    )
    # Bespoke Grous 570x188: Blend + 35°C->10°C Chilling & 25-Day Lagar Extraction Curve
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 570 188" width="100%">
  <rect x="0" y="0" width="570" height="188" fill="{CREAM}"/>
  <rect x="0" y="0" width="570" height="3" fill="{OCHRE}"/>
  <text x="14" y="19" font-family="Inter Tight, sans-serif" font-size="9.0" font-weight="800" letter-spacing="0.8" fill="{OCHRE_DEEP}">ALICANTE-LED BLEND &amp; 25-DAY COLD-START LAGAR EXTRACTION</text>
  <text x="14" y="31" font-family="Inter, sans-serif" font-size="7.5" fill="{INK2}">Luís Duarte's Baixo Alentejo signature: chill blazing Beja grapes to 10 °C, then extract patiently over 25 days.</text>

  <text x="14" y="50" font-family="Inter Tight, sans-serif" font-size="7.6" font-weight="800" fill="{INK}">HERDADE DOS GROUS RESERVA BLEND</text>
  <rect x="14" y="57" width="120" height="18" fill="#531926"/><text x="74" y="69" font-family="Inter Tight, sans-serif" font-size="7.3" font-weight="800" fill="{PAPER}" text-anchor="middle">Alicante B. ~48%</text>
  <rect x="136" y="57" width="76" height="18" fill="{CRIM}"/><text x="174" y="69" font-family="Inter Tight, sans-serif" font-size="7.2" font-weight="800" fill="{PAPER}" text-anchor="middle">T. Nac. ~30%</text>
  <rect x="214" y="57" width="60" height="18" fill="#1A6466"/><text x="244" y="69" font-family="Inter Tight, sans-serif" font-size="7.0" font-weight="800" fill="{PAPER}" text-anchor="middle">T. Miúda ~22%</text>

  <text x="14" y="92" font-family="Inter, sans-serif" font-size="7.4" fill="{INK}"><b>• Tinta Miúda (Graciano):</b> Secret electric acid</text>
  <text x="20" y="103" font-family="Inter, sans-serif" font-size="7.4" fill="{INK2}">keeper balancing Beja's blazing southern sun.</text>
  <text x="14" y="118" font-family="Inter, sans-serif" font-size="7.4" fill="{INK}"><b>• Instant 10 °C Arrival Chill:</b> Halts oxidation</text>
  <text x="20" y="129" font-family="Inter, sans-serif" font-size="7.4" fill="{INK2}">and locks vivid purple-violet aromatics.</text>
  <text x="14" y="144" font-family="Inter, sans-serif" font-size="7.4" fill="{INK}"><b>• 16 mo New French Oak:</b> Tight-grain 225 L</text>
  <text x="20" y="155" font-family="Inter, sans-serif" font-size="7.4" fill="{INK2}">barriques frame massive dark-berry density.</text>

  <line x1="288" y1="42" x2="288" y2="158" stroke="{RULE}" stroke-width="1"/>

  <text x="300" y="50" font-family="Inter Tight, sans-serif" font-size="7.6" font-weight="800" fill="{OCHRE_DEEP}">CHILL → 25-DAY EXTRACTION PROFILE</text>
  <rect x="300" y="57" width="256" height="90" fill="{PAPER}" stroke="{RULE}" stroke-width="0.8"/>
  <text x="305" y="69" font-family="JetBrains Mono, monospace" font-size="6.4" fill="#A2323E">35°C Harvest</text>
  <text x="305" y="140" font-family="JetBrains Mono, monospace" font-size="6.4" fill="#1D4B7A">10°C Chill Room</text>
  <path d="M 308,65 L 336,138 L 368,136 C 385,130 395,84 422,84 L 478,86 C 498,90 518,104 548,106" fill="none" stroke="{OCHRE}" stroke-width="2.6"/>
  <circle cx="336" cy="138" r="3.2" fill="#1D4B7A"/>
  <circle cx="435" cy="84" r="3.2" fill="{OCHRE}"/>
  <text x="438" y="77" font-family="Inter, sans-serif" font-size="6.6" font-weight="700" fill="{OCHRE_DEEP}" text-anchor="middle">Lagar ferment (25–26°C)</text>
  <text x="512" y="120" font-family="Inter, sans-serif" font-size="6.6" font-weight="700" fill="{INK2}" text-anchor="middle">25-day maceration</text>

  <rect x="14" y="162" width="542" height="19" fill="#E8F1EC"/>
  <rect x="14" y="162" width="4" height="19" fill="{FOREST}"/>
  <text x="285" y="174.5" font-family="Inter Tight, sans-serif" font-size="7.7" font-weight="800" letter-spacing="0.55" fill="{FOREST}" text-anchor="middle">VINHO REGIONAL ALENTEJANO · 0% MERLOT · SOME VINTAGES INCLUDE SYRAH</text>
</svg>"""
    write_svg('ch44-blend-cooling.svg', svg)

    make_sensory_profile(
        'ch44-sensory.svg', 'alentejo',
        [
            ('Body &amp; Concentration', 9.2, 'Opaque ink-purple power'),
            ('Tannin Grip', 8.7, 'Taut, fine-grained grip'),
            ('Freshness / Acidity', 8.3, 'Tinta Miúda cool snap'),
            ('Oak Integration', 8.5, '16 mo new French oak'),
            ('Cellar Longevity', 8.9, '10–15+ years'),
        ],
        ('Opaque blackcurrant, wild mulberry, crushed violet,', 'cracked black pepper &amp; savory black olive'),
        ('Exotic French wood spice, dark mocha toast,', 'sweet tobacco, clove &amp; bitter chocolate'),
        ('Cured leather, smoked cedar, balsamic fig,', 'earthy graphite &amp; powerful dry length'),
        sec_head='SECONDARY · 16 MO NEW FRENCH BARRIQUE',
        tert_head='TERTIARY · 8–15 YEARS IN BOTTLE'
    )
    make_evolution_curve(
        'ch44-evolution.svg', 'alentejo', 16, 2.5, 5.0, 12.0,
        'Velvet power (2017–2020 drinking prime)', 'Decant 60–90 min', 'Exotic tobacco &amp; cedar'
    )


def gen_ch45_peramanca():
    make_alentejo_locator(
        'ch45-locator.svg',
        'PÊRA-MANCA · CARTUXA', 'Évora · Granite Boulders &amp; Monastery Cellars',
        (352, 82),
        'ÉVORA GRANITE TRANSECT · OLD VINES TO 16TH-CENTURY MONASTERY VAULTS',
        [(194, 232), (305, 214), (420, 210), (540, 224), (620, 234), (668, 240)],
        [(290, 216, 'Évora Granite Ridges (~320m)', '30+ yr Aragonez &amp; Trincadeira'),
         (445, 212, 'Pedra Manca Boulders', 'Weathered non-calcareous rock'),
         (585, 232, 'Cartuxa Monastery Vaults', '36–48 mo silent bottle rest')],
        'ÉVORA DOC · Only 17 Declared Vintages Since 1990'
    )
    # Bespoke 570x188: 17 Declared Vintages (1990-2019) + 100% Native Duet & 48-mo Monastery Timeline
    vintages = ['1990','1991','1994','1995','1997','1998','2001','2003','2005',
                '2007','2008','2011','2013','2014','2015','2018','2019']
    pills = []
    for idx, yr in enumerate(vintages):
        col = idx % 9
        row = idx // 9
        px = 14 + col * 60.5
        py = 44 + row * 21
        hl = yr in ('1990', '2005', '2011', '2015', '2018', '2019')
        bg = OCHRE if hl else SLATE
        pills.append(f'<rect x="{px:.1f}" y="{py}" width="55" height="16" fill="{bg}"/>')
        pills.append(f'<text x="{px+27.5:.1f}" y="{py+11}" font-family="JetBrains Mono, monospace" font-size="7.3" font-weight="700" fill="{PAPER}" text-anchor="middle">{yr}</text>')

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 570 188" width="100%">
  <rect x="0" y="0" width="570" height="188" fill="{CREAM}"/>
  <rect x="0" y="0" width="570" height="3" fill="{OCHRE}"/>
  <text x="14" y="19" font-family="Inter Tight, sans-serif" font-size="9.0" font-weight="800" letter-spacing="0.8" fill="{OCHRE_DEEP}">THE SEVENTEEN DECLARED VINTAGES (1990–2019) &amp; NATIVE DUET</text>
  <text x="14" y="31" font-family="Inter, sans-serif" font-size="7.4" fill="{INK2}">Highlighted: 1990 (Modern Revival) · 2005 &amp; 2011 (Icons) · 2015, 2018 &amp; 2019 (Recent Monastery Releases).</text>
  {"".join(pills)}

  <line x1="14" y1="92" x2="556" y2="92" stroke="{RULE}" stroke-width="0.9"/>
  <text x="14" y="106" font-family="Inter Tight, sans-serif" font-size="7.8" font-weight="800" fill="{OCHRE_DEEP}">100% NATIVE ÉVORA DUET + 66-MONTH MONASTERY PATIENCE</text>

  <!-- Pure native duet bar -->
  <rect x="14" y="113" width="271" height="16" fill="{OCHRE}"/><text x="149" y="124" font-family="Inter, sans-serif" font-size="7.4" font-weight="700" fill="{PAPER}" text-anchor="middle">Aragonez (~50%) · Savory Spine &amp; Structure</text>
  <rect x="286" y="113" width="270" height="16" fill="{CRIM}"/><text x="421" y="124" font-family="Inter, sans-serif" font-size="7.4" font-weight="700" fill="{PAPER}" text-anchor="middle">Trincadeira (~50%) · Wild Mint, Clove &amp; Lift</text>

  <!-- 66 month timeline bar -->
  <rect x="14" y="136" width="150" height="16" fill="#6E521C"/><text x="89" y="147" font-family="Inter, sans-serif" font-size="7.0" font-weight="700" fill="{PAPER}" text-anchor="middle">18 mo French Oak Barrels</text>
  <rect x="165" y="136" width="391" height="16" fill="{SLATE}"/><text x="360" y="147" font-family="Inter, sans-serif" font-size="7.0" font-weight="700" fill="{PAPER}" text-anchor="middle">36–48 Months Silent Bottle Aging in 16th-c. Cartuxa Monastery Vaults</text>

  <rect x="14" y="160" width="542" height="20" fill="#E8F1EC"/>
  <rect x="14" y="160" width="4" height="20" fill="{FOREST}"/>
  <text x="285" y="173" font-family="Inter Tight, sans-serif" font-size="7.7" font-weight="800" letter-spacing="0.55" fill="{FOREST}" text-anchor="middle">ZERO INTERNATIONAL GRAPES · ZERO MERLOT · 100% NON-PROFIT FOUNDATION</text>
</svg>"""
    write_svg('ch45-peramanca-vintages.svg', svg)

    make_sensory_profile(
        'ch45-sensory.svg', 'alentejo',
        [
            ('Body &amp; Concentration', 8.9, 'Aristocratic, brooding'),
            ('Tannin Grip', 9.0, 'Tight silken granite'),
            ('Freshness / Acidity', 8.9, 'Trincadeira crisp lift'),
            ('Oak Integration', 8.8, '18 mo FR + 48 mo btl'),
            ('Cellar Longevity', 9.8, '25–35+ years proven'),
        ],
        ('Dried black cherry, wild plum, bay leaf, wild mint,', 'warm Évora granite &amp; subtle clove spice'),
        ('Seamless French cedar, fine cigar tobacco,', 'dried fig, roasted hazelnut &amp; dark cocoa'),
        ('Truffle, antique leather, dried wild thyme,', 'mineral earth &amp; endless noble dry resonance'),
        sec_head='SECONDARY · 18 MO OAK + 48 MO MONASTERY',
        tert_head='TERTIARY · 12–35 YEARS IN BOTTLE'
    )
    make_evolution_curve(
        'ch45-evolution.svg', 'alentejo', 30, 5.5, 10.0, 24.0,
        'Monastery peak (2005–2015 legends)', 'Decant 60 min young', 'Stand 24h · noble silk'
    )


if __name__ == '__main__':
    gen_ch41_esporao()
    gen_ch42_carmo()
    gen_ch43_borba()
    gen_ch44_grous()
    gen_ch45_peramanca()
    print('All 20 Part 4 Alentejo SVGs generated.')
