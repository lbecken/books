#!/usr/bin/env python3
"""
Generate all 8 vector SVG diagrams for Part 5 Península de Setúbal monographs:
  - ch51: Quinta da Bacalhôa (Azeitão / Serra da Arrábida + Merlot Paradox breakdown)
  - ch52: Dona Ermelinda Grande Reserva (Fernando Pó / Palmela deep Pliocene sands)
"""
from wine_charts import (
    make_setubal_locator, make_blend_panel, make_sensory_profile, make_evolution_curve,
    write_svg, THEMES, GOLD, GOLD_TINT, SLATE, INK, INK2, INK3, PAPER, CREAM, RULE, FOREST
)

TEAL, TEAL_DEEP, TEAL_SOFT, TEAL_TINT = THEMES['setubal']
CRIM = '#7E1F2E'


def gen_ch51_bacalhoa():
    make_setubal_locator(
        'ch51-locator.svg',
        'QUINTA DA BACALHÔA', 'Azeitão · Arrábida Coast',
        (348, 82),
        'COASTAL TRANSECT · ATLANTIC COOLING ACROSS SERRA DA ARRÁBIDA',
        [(194, 248), (275, 232), (355, 214), (455, 226), (565, 236), (668, 242)],
        [(238, 240, 'Atlantic Ocean', 'Cold Canary Current'),
         (355, 214, 'Serra da Arrábida (501m)', 'Limestone wind barrier'),
         (480, 228, 'Azeitão / Bacalhôa (~120m)', 'Sandy-loam over limestone')],
        'AZEITÃO · 46+ Consecutive Vintages Since 1979'
    )
    # Bespoke 570x188: The Merlot Paradox Structural Breakdown
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 570 188" width="100%">
  <rect x="0" y="0" width="570" height="188" fill="{CREAM}"/>
  <rect x="0" y="0" width="570" height="3" fill="{TEAL}"/>
  <text x="14" y="19" font-family="Inter Tight, sans-serif" font-size="9.0" font-weight="800" letter-spacing="0.8" fill="{TEAL_DEEP}">THE MERLOT PARADOX · WHY ~90% CABERNET DOMINATES THE GLASS</text>
  <text x="14" y="31" font-family="Inter, sans-serif" font-size="7.5" fill="{INK2}">Planted in 1974 by Thomas Scoville: Atlantic Cabernet builds 90% of the structure; ~10% Merlot is pure invisible mortar.</text>

  <!-- Stacked bar: 90% Cab / 10% Merlot -->
  <rect x="14" y="45" width="488" height="28" fill="{TEAL}"/>
  <text x="258" y="62.5" font-family="Inter Tight, sans-serif" font-size="9.0" font-weight="800" fill="{PAPER}" text-anchor="middle">CABERNET SAUVIGNON (~90%) · CASSIS, PINE, GRAPHITE &amp; 20-YR IRON GRIP</text>
  <rect x="504" y="45" width="52" height="28" fill="#A96118"/>
  <text x="530" y="62.5" font-family="Inter Tight, sans-serif" font-size="8.0" font-weight="800" fill="{PAPER}" text-anchor="middle">~10%</text>

  <!-- Two explanatory boxes below -->
  <rect x="14" y="83" width="334" height="68" fill="{PAPER}" stroke="{RULE}" stroke-width="0.9"/>
  <rect x="14" y="83" width="4" height="68" fill="{TEAL}"/>
  <text x="26" y="98" font-family="Inter Tight, sans-serif" font-size="7.8" font-weight="800" fill="{TEAL_DEEP}">WHAT THE 90% ATLANTIC CABERNET DOES</text>
  <text x="26" y="111" font-family="Inter, sans-serif" font-size="7.4" fill="{INK}">Thick-skinned Azeitão Cabernet ripens slowly under cool ocean</text>
  <text x="26" y="122" font-family="Inter, sans-serif" font-size="7.4" fill="{INK}">breezes off Serra da Arrábida — locking in crisp cassis, eucalyptus,</text>
  <text x="26" y="133" font-family="Inter, sans-serif" font-size="7.4" fill="{INK}">fine cedar, and Left Bank Pauillac grip for two full decades.</text>
  <text x="26" y="145" font-family="JetBrains Mono, monospace" font-size="6.8" fill="{TEAL}">Role: Architectural skeleton, acidity &amp; aging longevity</text>

  <rect x="358" y="83" width="198" height="68" fill="#FBF5EB" stroke="#DFC8A6" stroke-width="0.9"/>
  <rect x="358" y="83" width="4" height="68" fill="#A96118"/>
  <text x="370" y="98" font-family="Inter Tight, sans-serif" font-size="7.8" font-weight="800" fill="#8C4E10">WHAT THE ~10% MERLOT DOES</text>
  <text x="370" y="111" font-family="Inter, sans-serif" font-size="7.3" fill="{INK}">Acts strictly as subtle mortar —</text>
  <text x="370" y="122" font-family="Inter, sans-serif" font-size="7.3" fill="{INK}">rounding young Cabernet's sharp</text>
  <text x="370" y="133" font-family="Inter, sans-serif" font-size="7.3" fill="{INK}">mid-palate corners without jam.</text>
  <text x="370" y="145" font-family="JetBrains Mono, monospace" font-size="6.8" fill="#8C4E10">Role: Invisible seam · never plush</text>

  <rect x="14" y="160" width="542" height="20" fill="#F7EBD8"/>
  <rect x="14" y="160" width="4" height="20" fill="#A96118"/>
  <text x="285" y="173" font-family="Inter Tight, sans-serif" font-size="7.7" font-weight="800" letter-spacing="0.55" fill="#8C4E10" text-anchor="middle">THE LONE EXCEPTION AMONG YOUR 12 WINES — PROVING PROPORTION &amp; CLIMATE RULE ALL</text>
</svg>"""
    write_svg('ch51-paradox-blend.svg', svg)

    make_sensory_profile(
        'ch51-sensory.svg', 'setubal',
        [
            ('Body &amp; Concentration', 8.5, 'Poised, medium-full, firm'),
            ('Tannin Grip', 8.6, 'Classed-growth cassis'),
            ('Freshness / Acidity', 8.5, 'Atlantic Arrábida breeze'),
            ('Oak Integration', 8.2, '11–13 mo new FR Allier'),
            ('Cellar Longevity', 9.2, '15–20+ years proven'),
        ],
        ('Blackcurrant cassis, wild blueberry, pine resin,', 'fresh eucalyptus leaf &amp; coastal mint lift'),
        ('Fine French Allier cedar, subtle dark spice,', 'cigar box, graphite pencil &amp; light mocha'),
        ('Saddle leather, dried cassis, woodland truffle,', 'salty mineral echo &amp; noble Pauillac tail'),
        sec_head='SECONDARY · 11–13 MO NEW FRENCH ALLIER OAK',
        tert_head='TERTIARY · 10–20+ YEARS IN BOTTLE'
    )
    make_evolution_curve(
        'ch51-evolution.svg', 'setubal', 20, 2.5, 6.0, 15.0,
        'Bordeaux-like grace (2014–2019 prime)', 'Decant 45–60 min', 'Stand 24h · noble cedar'
    )


def gen_ch52_ermelinda():
    make_setubal_locator(
        'ch52-locator.svg',
        'CASA ERMELINDA FREITAS', 'Fernando Pó · Palmela · Deep Pliocene Sands',
        (566, 84),
        'SANDY PLAIN TRANSECT · DEEP PLIOCENE SANDS &amp; TWO-ESTUARY BREEZES',
        [(194, 246), (295, 224), (410, 226), (520, 232), (610, 236), (668, 240)],
        [(285, 226, 'Palmela Limestone Ridge', 'Coastal wind gateway'),
         (445, 228, 'Sado / Tagus Breezes', 'Cool maritime moderation'),
         (575, 234, 'Fernando Pó (~50m)', '550+ ha deep golden sands')],
        'FERNANDO PÓ · 4 Generations of Women · >1,500 Medals'
    )
    make_blend_panel(
        'ch52-blend.svg', 'setubal',
        'DONA ERMELINDA GRANDE RESERVA · FIVE-VARIETY SANDY SYMPHONY',
        'Strictly zero Merlot — uniting Touriga Nacional, Franca &amp; Trincadeira with Cabernet &amp; Syrah from Fernando Pó.',
        [
            ('Touriga Nacional', 35, TEAL, 'Violet perfume, deep pigment &amp; lift'),
            ('Touriga Franca &amp; Trinc.', 25, CRIM, 'Silky wild-herb grace &amp; bright acid'),
            ('Cabernet Sauvignon', 22, '#1D4B7A', 'Cassis structure &amp; sandy-soil cedar'),
            ('Syrah (+ Castelão root)', 18, GOLD, 'Black pepper, cocoa &amp; coastal velvet'),
        ],
        'VINHO REGIONAL PENÍNSULA DE SETÚBAL · STRICTLY 0% MERLOT · 18 MO OAK + 18 MO BTL',
        ['Deep Pliocene sands warm quickly by day and drain instantly — producing lush, deeply',
         'perfumed berries that absorb 18 months in French oak plus 18 months in glass effortlessly.']
    )
    make_sensory_profile(
        'ch52-sensory.svg', 'setubal',
        [
            ('Body &amp; Concentration', 8.9, 'Rich, enveloping, dense'),
            ('Tannin Grip', 8.3, 'Silky-firm sandy polish'),
            ('Freshness / Acidity', 8.0, 'Balanced 5.8 g/L poise'),
            ('Oak Integration', 8.7, '18 mo FR + 18 mo btl'),
            ('Cellar Longevity', 8.6, '10–14+ years'),
        ],
        ('Dark blackberry compote, ripe black cherry,', 'wild coastal pine, plum &amp; violet blossom'),
        ('Spiced French cedar, dark bitter chocolate,', 'toasted vanilla bean, clove &amp; espresso'),
        ('Sweet tobacco leaf, dried fig, warm sand,', 'velvet leather &amp; long polished spice finish'),
        sec_head='SECONDARY · 18 MO FRENCH OAK + 18 MO BOTTLE',
        tert_head='TERTIARY · 7–14 YEARS IN BOTTLE'
    )
    make_evolution_curve(
        'ch52-evolution.svg', 'setubal', 14, 3.0, 4.5, 10.5,
        'Ready &amp; lush (2018–2021 prime now)', 'Decant 45 min young', 'Chocolate &amp; fig velvet'
    )


if __name__ == '__main__':
    gen_ch51_bacalhoa()
    gen_ch52_ermelinda()
    print('All 8 Part 5 Setúbal SVGs generated.')
