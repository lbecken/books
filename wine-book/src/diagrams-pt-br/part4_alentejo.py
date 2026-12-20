#!/usr/bin/env python3
"""
Gera todos os 20 diagramas SVG vetoriais (edição pt-BR) das monografias da Parte 4 (Alentejo):
  - ch41: Esporão Reserva (Reguengos de Monsaraz)
  - ch42: Quinta do Carmo (Estremoz / Serra d'Ossa)
  - ch43: Marquês de Borba Reserva (Borba / mármore branco de Estremoz)
  - ch44: Herdade dos Grous Reserva (Albernoa / Beja + resfriamento 35→10 °C e curva de 25 dias)
  - ch45: Pêra-Manca Tinto (Évora + 17 Safras Declaradas 1990–2019 e estágio na Cartuxa)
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
        'PERFIL DA PROPRIEDADE · 1.840 HA INTACTOS DESDE 1267',
        [(196, 236), (295, 224), (405, 214), (515, 224), (605, 234), (668, 244)],
        [(275, 226, 'Parcelas Granito (~240 m)', 'Frescor mineral aromático'),
         (430, 216, 'Torre do Esporão (1457)', 'Xisto-argila · orgânico'),
         (600, 234, 'Margem do Alqueva', 'Resfriamento microclimático')],
        'REGUENGOS · 100% Orgânico (2019) · 1.840 ha'
    )
    make_blend_panel(
        'ch41-blend.svg', 'alentejo',
        'A SINFONIA ESPORÃO RESERVA · CORTE ORGÂNICO ALENTEJANO',
        'Cinco castas colhidas e vinificadas separadamente em inox, tulipas de concreto e lagares de mármore.',
        [
            ('Aragonez', 26, OCHRE, 'Ameixa escura e especiarias'),
            ('Alicante Bouschet', 22, '#531926', 'Cor tinta intensa e cacau'),
            ('Touriga Nacional', 20, CRIM, 'Bergamota e tanino nobre'),
            ('Trincadeira e Cab S.', 32, '#1A6466', 'Menta viva e cassis firme'),
        ],
        '100% ORGÂNICO CERTIFICADO ALENTEJO DOC · 0% MERLOT',
        ['As proporções ajustam-se a cada safra (referência 2022/23); Touriga Franca e Syrah entram em',
         'lotes pontuais, enquanto zero Merlot participa deste ícone clássico de Reguengos.']
    )
    make_sensory_profile(
        'ch41-sensory.svg', 'alentejo',
        [
            ('Corpo e Concentração', 8.5, 'Generoso, aveludado, seco'),
            ('Taninos e Firmeza', 7.8, 'Macios e sápidos'),
            ('Frescor e Acidez', 8.0, '6,0 g/L vivos · pH 3,61'),
            ('Integração de Carvalho', 8.0, '12 m francês e americano'),
            ('Potencial de Guarda', 8.2, '8–12+ anos'),
        ],
        ('Amora madura, ameixa preta, ervas alentejanas,', 'folha de louro e pimenta-do-reino moída'),
        ('Cravo doce, cedro tostado, cacau amargo,', 'baunilha especiada (50% carvalho americano)'),
        ('Tabaco curado, figo seco, terra sápida,', 'couro macio e final seco mineral persistente'),
        sec_head='SECUNDÁRIOS · 12 M CARVALHO FRANCÊS E EUA',
        tert_head='TERCIÁRIOS · 6–12 ANOS EM GARRAFA'
    )
    make_evolution_curve(
        'ch41-evolution.svg', 'alentejo', 14, 2.0, 4.0, 9.5,
        'Harmonia rica (2018–2021 no auge)', 'Decantar 30–45 min', 'Tabaco e especiaria sedosa'
    )


def gen_ch42_carmo():
    make_alentejo_locator(
        'ch42-locator.svg',
        'QUINTA DO CARMO', "Estremoz · Sopé da Serra d'Ossa",
        (468, 76),
        "PERFIL · SERRA D'OSSA E XISTO-ARGILA",
        [(194, 238), (288, 224), (390, 206), (510, 198), (610, 222), (668, 236)],
        [(265, 228, 'Planície Estremoz (~360 m)', 'Cinturão de mármore branco'),
         (418, 204, 'Quinta do Carmo (~420 m)', 'Xisto-argila · maturação lenta'),
         (545, 202, "Serra d'Ossa (650 m)", 'Brisas noturnas da serra')],
        'ESTREMOZ · Legado Lafite (1992–2008) · Bacalhôa'
    )
    make_blend_panel(
        'ch42-blend.svg', 'alentejo',
        'QUINTA DO CARMO RESERVA · DISCIPLINA DE BORDEAUX NO ALENTEJO',
        'Engarrafado apenas em grandes safras; o Tinto soma Trincadeira, o Reserva foca estrutura pura.',
        [
            ('Alicante Bouschet', 38, '#531926', 'Cor opaca, cacau e firmeza'),
            ('Aragonez', 34, OCHRE, 'Ameixa sápida e ervas secas'),
            ('Cabernet Sauvignon', 18, '#1A6466', 'Cassis Lafite e cedro firme'),
            ('Syrah', 10, CRIM, 'Pimenta preta e flor de laranjeira'),
        ],
        '100% SEM MERLOT EM ESTREMOZ · 18 M CARVALHO FRANCÊS ALLIER NOVO',
        ['Aragonez e Syrah colhem-se em meados de setembro; Alicante Bouschet e Cabernet ficam até o fim',
         'do mês, com 7–15 dias de maceração pós-fermentativa e 18 meses em barricas novas de Allier.']
    )
    make_sensory_profile(
        'ch42-sensory.svg', 'alentejo',
        [
            ('Corpo e Concentração', 8.9, 'Majestoso, denso, firme'),
            ('Taninos e Firmeza', 8.8, 'Elegância Margem Esquerda'),
            ('Frescor e Acidez', 8.1, "Frescor da Serra d'Ossa"),
            ('Integração de Carvalho', 8.6, '18 m francês Allier novo'),
            ('Potencial de Guarda', 9.0, '12–18+ anos'),
        ],
        ('Cereja preta silvestre, amora, flor de laranjeira,', 'tomilho selvagem e xisto de Estremoz'),
        ('Café torrado fino, cedro francês de Allier,', 'chocolate amargo, noz-moscada e avelã tostada'),
        ('Caixa de charuto, couro curado, azeitona preta,', 'ameixa seca e final mineral aristocrático'),
        sec_head='SECUNDÁRIOS · 18 M CARVALHO ALLIER NOVO',
        tert_head='TERCIÁRIOS · 8–18 ANOS EM GARRAFA'
    )
    make_evolution_curve(
        'ch42-evolution.svg', 'alentejo', 18, 3.0, 6.0, 14.0,
        'Auge aristocrático (2015–2018 hoje)', 'Decantar 60 min jovem', 'Em pé 24 h · seda de cedro'
    )


def gen_ch43_borba():
    make_alentejo_locator(
        'ch43-locator.svg',
        'MARQUÊS DE BORBA RES.', 'Estremoz / Borba · Mármore Branco',
        (506, 67),
        'PERFIL GEOLÓGICO · MÁRMORE BRANCO ALCALINO E XISTO (VILA SANTA)',
        [(194, 240), (305, 224), (425, 206), (540, 212), (620, 226), (668, 236)],
        [(285, 226, 'Faixa Mármore Estremoz', 'Frescor calcário alcalino'),
         (445, 206, 'Vinhas Vila Santa (~430 m)', 'Xisto e calcário cristalino'),
         (605, 224, 'Encostas Borba DOC', 'Noites frias Alto Alentejo')],
        'BORBA DOC · Pisa a Pé em Lagares de Mármore'
    )
    make_blend_panel(
        'ch43-blend.svg', 'alentejo',
        'MARQUÊS DE BORBA RESERVA · FÓRMULA RIGOROSA 0% MERLOT',
        'Ao contrário do Colheita (às vezes com Merlot), o Reserva foca arquitetura pura de lagar de mármore.',
        [
            ('Aragonez', 35, OCHRE, 'Ameixa e núcleo sápido de Borba'),
            ('Alicante Bouschet', 30, '#531926', 'Cor tinta e veludo muscular'),
            ('Trincadeira', 20, CRIM, 'Menta, eucalipto e acidez viva'),
            ('Cabernet Sauvignon', 15, '#1A6466', 'Cassis linear e espinha de cedro'),
        ],
        'RESERVA = 0% MERLOT · PISA A PÉ EM LAGARES DE MÁRMORE BRANCO',
        ['Colhido à mão ao amanhecer em caixas de 15 kg, pisado a pé 4–5 dias em lagares de mármore de',
         'Estremoz e estagiado 18 meses em carvalho francês novo — safra 2019 com 95 pts (Wine Advocate).']
    )
    make_sensory_profile(
        'ch43-sensory.svg', 'alentejo',
        [
            ('Corpo e Concentração', 9.0, 'Denso, coeso, rico'),
            ('Taninos e Firmeza', 8.6, 'Veludo firme de lagar'),
            ('Frescor e Acidez', 8.5, 'Tensão balsâmica calcária'),
            ('Integração de Carvalho', 8.4, '18 m carvalho francês novo'),
            ('Potencial de Guarda', 9.0, '12–16+ anos'),
        ],
        ('Amora escura, ervas silvestres, eucalipto,', 'resina balsâmica de pinho e cereja preta'),
        ('Cedro francês, expresso tostado fino, cravo,', 'cacau trufado e sutil fava de baunilha'),
        ('Trufa negra, chão de bosque, tabaco curado,', 'ardósia sápida e final mineral polido e longo'),
        sec_head='SECUNDÁRIOS · 18 M BARRICAS FRANCESAS NOVAS',
        tert_head='TERCIÁRIOS · 8–16 ANOS EM GARRAFA'
    )
    make_evolution_curve(
        'ch43-evolution.svg', 'alentejo', 16, 3.0, 5.5, 13.0,
        'Harmonia aveludada (2017–2019 · 95 pts)', 'Decantar 60 min jovem', 'Trufa e seda balsâmica'
    )


def gen_ch44_grous():
    make_alentejo_locator(
        'ch44-locator.svg',
        'HERDADE DOS GROUS', 'Albernoa · Beja (Baixo Alentejo)',
        (462, 146),
        'BAIXO ALENTEJO · 730 HA, LAGO ARTIFICIAL E SOLOS XISTO-ARGILA',
        [(194, 236), (300, 224), (425, 228), (520, 240), (600, 226), (668, 222)],
        [(285, 226, 'Colinas Xisto-Argila (~210 m)', 'Argila retém água do inverno'),
         (445, 230, 'Vinhedos dos Grous', 'Alicante B. · T. Nac. · T. Miúda'),
         (528, 240, 'Lago da Herdade', 'Grous migratórios · ar fresco')],
        'BAIXO ALENTEJO · 35 °C → 10 °C · 25 Dias de Pele'
    )
    # Painel dedicado Grous 570x188: Corte + Resfriamento 35 °C->10 °C e Curva de Extração 25 Dias
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 570 188" width="100%">
  <rect x="0" y="0" width="570" height="188" fill="{CREAM}"/>
  <rect x="0" y="0" width="570" height="3" fill="{OCHRE}"/>
  <text x="14" y="19" font-family="Inter Tight, sans-serif" font-size="8.9" font-weight="800" letter-spacing="0.75" fill="{OCHRE_DEEP}">CORTE DE ALICANTE E EXTRAÇÃO A FRIO DE 25 DIAS EM LAGAR</text>
  <text x="14" y="31" font-family="Inter, sans-serif" font-size="7.4" fill="{INK2}">Assinatura de Luís Duarte no Baixo Alentejo: resfriar uvas quentes de Beja a 10 °C e extrair por 25 dias.</text>

  <text x="14" y="50" font-family="Inter Tight, sans-serif" font-size="7.6" font-weight="800" fill="{INK}">CORTE HERDADE DOS GROUS RESERVA</text>
  <rect x="14" y="57" width="120" height="18" fill="#531926"/><text x="74" y="69" font-family="Inter Tight, sans-serif" font-size="7.3" font-weight="800" fill="{PAPER}" text-anchor="middle">Alicante B. ~48%</text>
  <rect x="136" y="57" width="76" height="18" fill="{CRIM}"/><text x="174" y="69" font-family="Inter Tight, sans-serif" font-size="7.2" font-weight="800" fill="{PAPER}" text-anchor="middle">T. Nac. ~30%</text>
  <rect x="214" y="57" width="60" height="18" fill="#1A6466"/><text x="244" y="69" font-family="Inter Tight, sans-serif" font-size="7.0" font-weight="800" fill="{PAPER}" text-anchor="middle">T. Miúda ~22%</text>

  <text x="14" y="92" font-family="Inter, sans-serif" font-size="7.4" fill="{INK}"><tspan font-weight="700">• Tinta Miúda (Graciano):</tspan> Guardiã da acidez</text>
  <text x="20" y="103" font-family="Inter, sans-serif" font-size="7.4" fill="{INK2}">elétrica que equilibra o sol intenso de Beja.</text>
  <text x="14" y="118" font-family="Inter, sans-serif" font-size="7.4" fill="{INK}"><tspan font-weight="700">• Choque a 10 °C na Chegada:</tspan> Detém oxidação</text>
  <text x="20" y="129" font-family="Inter, sans-serif" font-size="7.4" fill="{INK2}">e preserva aromas vivos de violeta.</text>
  <text x="14" y="144" font-family="Inter, sans-serif" font-size="7.4" fill="{INK}"><tspan font-weight="700">• 16 m Carvalho Francês Novo:</tspan> Barricas 225 L</text>
  <text x="20" y="155" font-family="Inter, sans-serif" font-size="7.4" fill="{INK2}">de grão fino moldam a fruta escura densa.</text>

  <line x1="288" y1="42" x2="288" y2="158" stroke="{RULE}" stroke-width="1"/>

  <text x="300" y="50" font-family="Inter Tight, sans-serif" font-size="7.6" font-weight="800" fill="{OCHRE_DEEP}">PERFIL RESFRIAMENTO → 25 DIAS</text>
  <rect x="300" y="57" width="256" height="90" fill="{PAPER}" stroke="{RULE}" stroke-width="0.8"/>
  <text x="305" y="69" font-family="JetBrains Mono, monospace" font-size="6.4" fill="#A2323E">35 °C Colheita</text>
  <text x="305" y="140" font-family="JetBrains Mono, monospace" font-size="6.4" fill="#1D4B7A">10 °C Frio</text>
  <path d="M 308,65 L 336,138 L 368,136 C 385,130 395,84 422,84 L 478,86 C 498,90 518,104 548,106" fill="none" stroke="{OCHRE}" stroke-width="2.6"/>
  <circle cx="336" cy="138" r="3.2" fill="#1D4B7A"/>
  <circle cx="435" cy="84" r="3.2" fill="{OCHRE}"/>
  <text x="438" y="77" font-family="Inter, sans-serif" font-size="6.5" font-weight="700" fill="{OCHRE_DEEP}" text-anchor="middle">Fermentação lagar (25–26 °C)</text>
  <text x="512" y="120" font-family="Inter, sans-serif" font-size="6.6" font-weight="700" fill="{INK2}" text-anchor="middle">Maceração 25 dias</text>

  <rect x="14" y="162" width="542" height="19" fill="#E8F1EC"/>
  <rect x="14" y="162" width="4" height="19" fill="{FOREST}"/>
  <text x="285" y="174.5" font-family="Inter Tight, sans-serif" font-size="7.6" font-weight="800" letter-spacing="0.5" fill="{FOREST}" text-anchor="middle">VINHO REGIONAL ALENTEJANO · 0% MERLOT · ALGUMAS SAFRAS INCLUEM SYRAH</text>
</svg>"""
    write_svg('ch44-blend-cooling.svg', svg)

    make_sensory_profile(
        'ch44-sensory.svg', 'alentejo',
        [
            ('Corpo e Concentração', 9.2, 'Força púrpura opaca'),
            ('Taninos e Firmeza', 8.7, 'Tensão firme de grão fino'),
            ('Frescor e Acidez', 8.3, 'Corte vivo da Tinta Miúda'),
            ('Integração de Carvalho', 8.5, '16 m carvalho francês novo'),
            ('Potencial de Guarda', 8.9, '10–15+ anos'),
        ],
        ('Cassis opaco, amora silvestre, violeta,', 'pimenta preta moída e azeitona preta sápida'),
        ('Especiaria exótica francesa, moca tostado,', 'tabaco doce, cravo e chocolate amargo'),
        ('Couro curado, cedro defumado, figo balsâmico,', 'grafite terroso e final seco e potente'),
        sec_head='SECUNDÁRIOS · 16 M BARRICA FRANCESA NOVA',
        tert_head='TERCIÁRIOS · 8–15 ANOS EM GARRAFA'
    )
    make_evolution_curve(
        'ch44-evolution.svg', 'alentejo', 16, 2.5, 5.0, 12.0,
        'Potência sedosa (2017–2020 no auge)', 'Decantar 60–90 min', 'Tabaco exótico e cedro'
    )


def gen_ch45_peramanca():
    make_alentejo_locator(
        'ch45-locator.svg',
        'PÊRA-MANCA · CARTUXA', 'Évora · Granito e Mosteiro Cartuxa',
        (352, 82),
        'TRANSECTO DE ÉVORA · VINHAS VELHAS ÀS ABÓBADAS DO SÉC. XVI',
        [(194, 232), (305, 214), (420, 210), (540, 224), (620, 234), (668, 240)],
        [(290, 216, 'Granito de Évora (~320 m)', 'Aragonez e Trincadeira 30+ anos'),
         (445, 212, 'Blocos Pedra Manca', 'Rocha granítica não calcária'),
         (585, 232, 'Mosteiro da Cartuxa', '36–48 m de repouso em garrafa')],
        'ÉVORA DOC · Só 17 Safras Declaradas Desde 1990'
    )
    # Painel dedicado 570x188: 17 Safras Declaradas (1990–2019) + Dueto Nativo e 48 m no Mosteiro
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
  <text x="14" y="19" font-family="Inter Tight, sans-serif" font-size="8.8" font-weight="800" letter-spacing="0.75" fill="{OCHRE_DEEP}">AS DEZESSETE SAFRAS DECLARADAS (1990–2019) E O DUETO NATIVO</text>
  <text x="14" y="31" font-family="Inter, sans-serif" font-size="7.4" fill="{INK2}">Destaques: 1990 (Renascimento) · 2005 e 2011 (Ícones) · 2015, 2018 e 2019 (Lançamentos do Mosteiro).</text>
  {"".join(pills)}

  <line x1="14" y1="92" x2="556" y2="92" stroke="{RULE}" stroke-width="0.9"/>
  <text x="14" y="106" font-family="Inter Tight, sans-serif" font-size="7.8" font-weight="800" fill="{OCHRE_DEEP}">DUETO 100% NATIVO DE ÉVORA + 66 MESES DE PACIÊNCIA NO MOSTEIRO</text>

  <!-- Barra do dueto nativo -->
  <rect x="14" y="113" width="271" height="16" fill="{OCHRE}"/><text x="149" y="124" font-family="Inter, sans-serif" font-size="7.4" font-weight="700" fill="{PAPER}" text-anchor="middle">Aragonez (~50%) · Espinha Sápida e Estrutura</text>
  <rect x="286" y="113" width="270" height="16" fill="{CRIM}"/><text x="421" y="124" font-family="Inter, sans-serif" font-size="7.4" font-weight="700" fill="{PAPER}" text-anchor="middle">Trincadeira (~50%) · Menta, Cravo e Frescor</text>

  <!-- Linha do tempo de 66 meses -->
  <rect x="14" y="136" width="150" height="16" fill="#6E521C"/><text x="89" y="147" font-family="Inter, sans-serif" font-size="7.0" font-weight="700" fill="{PAPER}" text-anchor="middle">18 m Barricas Francesas</text>
  <rect x="165" y="136" width="391" height="16" fill="{SLATE}"/><text x="360" y="147" font-family="Inter, sans-serif" font-size="6.9" font-weight="700" fill="{PAPER}" text-anchor="middle">36–48 Meses de Estágio Silencioso em Garrafa no Mosteiro da Cartuxa (Séc. XVI)</text>

  <rect x="14" y="160" width="542" height="20" fill="#E8F1EC"/>
  <rect x="14" y="160" width="4" height="20" fill="{FOREST}"/>
  <text x="285" y="173" font-family="Inter Tight, sans-serif" font-size="7.6" font-weight="800" letter-spacing="0.5" fill="{FOREST}" text-anchor="middle">ZERO UVAS INTERNACIONAIS · ZERO MERLOT · 100% FUNDAÇÃO SEM FINS LUCRATIVOS</text>
</svg>"""
    write_svg('ch45-peramanca-vintages.svg', svg)

    make_sensory_profile(
        'ch45-sensory.svg', 'alentejo',
        [
            ('Corpo e Concentração', 8.9, 'Aristocrático, profundo'),
            ('Taninos e Firmeza', 9.0, 'Seda tensa de granito'),
            ('Frescor e Acidez', 8.9, 'Frescor vivo Trincadeira'),
            ('Integração de Carvalho', 8.8, '18 m FR + 48 m garrafa'),
            ('Potencial de Guarda', 9.8, '25–35+ anos provados'),
        ],
        ('Cereja preta seca, ameixa, louro, menta,', 'granito quente de Évora e cravo sutil'),
        ('Cedro francês integrado, tabaco de charuto,', 'figo seco, avelã torrada e cacau amargo'),
        ('Trufa, couro antigo, tomilho seco,', 'terra mineral e ressonância nobre infindável'),
        sec_head='SECUNDÁRIOS · 18 M CARVALHO + 48 M MOSTEIRO',
        tert_head='TERCIÁRIOS · 12–35 ANOS EM GARRAFA'
    )
    make_evolution_curve(
        'ch45-evolution.svg', 'alentejo', 30, 5.5, 10.0, 24.0,
        'Auge do mosteiro (lendas 2005–2015)', 'Decantar 60 min jovem', 'Em pé 24 h · seda nobre'
    )


if __name__ == '__main__':
    gen_ch41_esporao()
    gen_ch42_carmo()
    gen_ch43_borba()
    gen_ch44_grous()
    gen_ch45_peramanca()
    print('All 20 Part 4 Alentejo pt-BR SVGs generated.')
