#!/usr/bin/env python3
"""
Gera todos os 8 diagramas SVG vetoriais (edição pt-BR) das monografias da Parte 5 (Península de Setúbal):
  - ch51: Quinta da Bacalhôa (Azeitão / Serra da Arrábida + análise do Paradoxo do Merlot)
  - ch52: Dona Ermelinda Grande Reserva (Fernando Pó / Palmela, areias profundas do Plioceno)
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
        'QUINTA DA BACALHÔA', 'Azeitão · Costa da Arrábida',
        (348, 82),
        'TRANSECTO COSTEIRO · BRISA ATLÂNTICA SOBRE A SERRA DA ARRÁBIDA',
        [(194, 248), (275, 232), (355, 214), (455, 226), (565, 236), (668, 242)],
        [(238, 240, 'Oceano Atlântico', 'Corrente fria das Canárias'),
         (355, 214, 'Serra da Arrábida (501 m)', 'Barreira calcária de ventos'),
         (480, 228, 'Azeitão / Bacalhôa (~120 m)', 'Areia-argila sobre calcário')],
        'AZEITÃO · 46+ Safras Seguidas Desde 1979'
    )
    # Painel dedicado 570x188: Análise Estrutural do Paradoxo do Merlot
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 570 188" width="100%">
  <rect x="0" y="0" width="570" height="188" fill="{CREAM}"/>
  <rect x="0" y="0" width="570" height="3" fill="{TEAL}"/>
  <text x="14" y="19" font-family="Inter Tight, sans-serif" font-size="8.9" font-weight="800" letter-spacing="0.75" fill="{TEAL_DEEP}">O PARADOXO DO MERLOT · POR QUE ~90% DE CABERNET DOMINA A TAÇA</text>
  <text x="14" y="31" font-family="Inter, sans-serif" font-size="7.3" fill="{INK2}">Plantado em 1974 por Thomas Scoville: o Cabernet atlântico ergue 90% da estrutura; ~10% Merlot é argamassa invisível.</text>

  <!-- Barra empilhada: 90% Cab / 10% Merlot -->
  <rect x="14" y="45" width="488" height="28" fill="{TEAL}"/>
  <text x="258" y="62.5" font-family="Inter Tight, sans-serif" font-size="8.8" font-weight="800" fill="{PAPER}" text-anchor="middle">CABERNET SAUVIGNON (~90%) · CASSIS, PINHO, GRAFITE E 20 ANOS DE GARRA</text>
  <rect x="504" y="45" width="52" height="28" fill="#A96118"/>
  <text x="530" y="62.5" font-family="Inter Tight, sans-serif" font-size="8.0" font-weight="800" fill="{PAPER}" text-anchor="middle">~10%</text>

  <!-- Dois quadros explicativos abaixo -->
  <rect x="14" y="83" width="334" height="68" fill="{PAPER}" stroke="{RULE}" stroke-width="0.9"/>
  <rect x="14" y="83" width="4" height="68" fill="{TEAL}"/>
  <text x="26" y="98" font-family="Inter Tight, sans-serif" font-size="7.8" font-weight="800" fill="{TEAL_DEEP}">O QUE OS 90% DE CABERNET ATLÂNTICO FAZEM</text>
  <text x="26" y="111" font-family="Inter, sans-serif" font-size="7.3" fill="{INK}">O Cabernet de casca grossa em Azeitão amadurece lentamente sob</text>
  <text x="26" y="122" font-family="Inter, sans-serif" font-size="7.3" fill="{INK}">brisas frias da Serra da Arrábida — fixando cassis fresco, eucalipto,</text>
  <text x="26" y="133" font-family="Inter, sans-serif" font-size="7.3" fill="{INK}">cedro fino e firmeza de Pauillac (Margem Esquerda) por duas décadas.</text>
  <text x="26" y="145" font-family="JetBrains Mono, monospace" font-size="6.7" fill="{TEAL}">Papel: Esqueleto arquitetônico, acidez e longevidade</text>

  <rect x="358" y="83" width="198" height="68" fill="#FBF5EB" stroke="#DFC8A6" stroke-width="0.9"/>
  <rect x="358" y="83" width="4" height="68" fill="#A96118"/>
  <text x="370" y="98" font-family="Inter Tight, sans-serif" font-size="7.8" font-weight="800" fill="#8C4E10">O QUE OS ~10% DE MERLOT FAZEM</text>
  <text x="370" y="111" font-family="Inter, sans-serif" font-size="7.3" fill="{INK}">Atua só como argamassa sutil —</text>
  <text x="370" y="122" font-family="Inter, sans-serif" font-size="7.3" fill="{INK}">arredondando as arestas do</text>
  <text x="370" y="133" font-family="Inter, sans-serif" font-size="7.3" fill="{INK}">Cabernet jovem sem ser compota.</text>
  <text x="370" y="145" font-family="JetBrains Mono, monospace" font-size="6.7" fill="#8C4E10">Papel: Costura invisível · seco</text>

  <rect x="14" y="160" width="542" height="20" fill="#F7EBD8"/>
  <rect x="14" y="160" width="4" height="20" fill="#A96118"/>
  <text x="285" y="173" font-family="Inter Tight, sans-serif" font-size="7.6" font-weight="800" letter-spacing="0.5" fill="#8C4E10" text-anchor="middle">A ÚNICA EXCEÇÃO ENTRE OS 12 VINHOS — PROVANDO QUE PROPORÇÃO E CLIMA MANDAM</text>
</svg>"""
    write_svg('ch51-paradox-blend.svg', svg)

    make_sensory_profile(
        'ch51-sensory.svg', 'setubal',
        [
            ('Corpo e Concentração', 8.5, 'Equilibrado, médio-alto'),
            ('Taninos e Firmeza', 8.6, 'Cassis de Grand Cru'),
            ('Frescor e Acidez', 8.5, 'Brisa atlântica da Arrábida'),
            ('Integração de Carvalho', 8.2, '11–13 m Allier francês novo'),
            ('Potencial de Guarda', 9.2, '15–20+ anos provados'),
        ],
        ('Cassis de groselha, mirtilo, resina de pinho,', 'folha fresca de eucalipto e menta costeira'),
        ('Cedro francês fino de Allier, especiaria escura,', 'caixa de charuto, lápis grafite e moca leve'),
        ('Couro de sela, cassis seco, trufa de bosque,', 'eco mineral salino e final nobre de Pauillac'),
        sec_head='SECUNDÁRIOS · 11–13 M CARVALHO ALLIER NOVO',
        tert_head='TERCIÁRIOS · 10–20+ ANOS EM GARRAFA'
    )
    make_evolution_curve(
        'ch51-evolution.svg', 'setubal', 20, 2.5, 6.0, 15.0,
        'Graça bordalesa (2014–2019 no auge)', 'Decantar 45–60 min', 'Em pé 24 h · cedro nobre'
    )


def gen_ch52_ermelinda():
    make_setubal_locator(
        'ch52-locator.svg',
        'CASA ERMELINDA FREITAS', 'Fernando Pó · Palmela · Plioceno',
        (566, 84),
        'PLANÍCIE ARENOSA · AREIAS DO PLIOCENO E BRISAS DE DOIS ESTUÁRIOS',
        [(194, 246), (295, 224), (410, 226), (520, 232), (610, 236), (668, 240)],
        [(285, 226, 'Serra Calcária Palmela', 'Corredor de ventos costeiros'),
         (445, 228, 'Brisas Sado / Tejo', 'Moderação marítima fresca'),
         (575, 234, 'Fernando Pó (~50 m)', '550+ ha de areias douradas')],
        'FERNANDO PÓ · 4 Gerações Femininas · &gt;1.500 Medalhas'
    )
    make_blend_panel(
        'ch52-blend.svg', 'setubal',
        'DONA ERMELINDA GRANDE RESERVA · SINFONIA DE CINCO CASTAS',
        'Zero Merlot — unindo Touriga Nacional, Franca e Trincadeira a Cabernet e Syrah em Fernando Pó.',
        [
            ('Touriga Nacional', 35, TEAL, 'Violeta, cor intensa e frescor'),
            ('T. Franca e Trinc.', 25, CRIM, 'Ervas finas e acidez viva'),
            ('Cabernet Sauvignon', 22, '#1D4B7A', 'Cassis firme e cedro da areia'),
            ('Syrah (+ Castelão)', 18, GOLD, 'Pimenta preta, cacau e veludo'),
        ],
        'VINHO REGIONAL PENÍNSULA DE SETÚBAL · 0% MERLOT · 18 M CARVALHO + 18 M GARRAFA',
        ['Areias profundas do Plioceno aquecem depressa de dia e drenam de imediato — gerando uvas',
         'intensas que absorvem sem esforço 18 meses em carvalho francês mais 18 meses em garrafa.']
    )
    make_sensory_profile(
        'ch52-sensory.svg', 'setubal',
        [
            ('Corpo e Concentração', 8.9, 'Rico, envolvente, denso'),
            ('Taninos e Firmeza', 8.3, 'Sedosos e firmes na areia'),
            ('Frescor e Acidez', 8.0, 'Equilíbrio de 5,8 g/L'),
            ('Integração de Carvalho', 8.7, '18 m FR + 18 m garrafa'),
            ('Potencial de Guarda', 8.6, '10–14+ anos'),
        ],
        ('Compota de amora escura, cereja preta madura,', 'pinho costeiro, ameixa e flor de violeta'),
        ('Cedro francês especiado, chocolate amargo,', 'fava de baunilha tostada, cravo e expresso'),
        ('Tabaco doce, figo seco, areia aquecida,', 'couro aveludado e longo final especiado'),
        sec_head='SECUNDÁRIOS · 18 M CARVALHO + 18 M GARRAFA',
        tert_head='TERCIÁRIOS · 7–14 ANOS EM GARRAFA'
    )
    make_evolution_curve(
        'ch52-evolution.svg', 'setubal', 14, 3.0, 4.5, 10.5,
        'Pronto e rico (2018–2021 no auge)', 'Decantar 45 min jovem', 'Chocolate e veludo de figo'
    )


if __name__ == '__main__':
    gen_ch51_bacalhoa()
    gen_ch52_ermelinda()
    print('All 8 Part 5 Setúbal pt-BR SVGs generated.')
