#!/usr/bin/env python3
"""
Gera todos os diagramas SVG vetoriais (edição pt-BR) das monografias da Parte 3 (Douro):
  - ch31: Quinta dos Aciprestes Reserva
  - ch33: Duas Quintas Reserva
  - ch34: CARM Grande Reserva (+ diagrama de choque térmico)
  - ch35: Barca Velha (+ 21 safras declaradas 1952–2015 e evolução do corte 1983→2015)
(Os SVGs do ch32 Quinta do Crasto são gerados por ch32_crasto.py.)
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
        'PERFIL ALTITUDINAL · MARGEM ESQUERDA SOBRE A FOZ DO TUA',
        [(200, 250), (280, 240), (380, 214), (485, 204), (585, 224), (665, 244)],
        [(245, 244, 'Douro e Tua (~110 m)', 'Garganta quente do rio'),
         (440, 206, 'Parcelas 15–18 (~260–340 m)', 'Encostas de xisto e ciprestes'),
         (605, 228, 'Crista Alta (~400 m)', 'Brisas noturnas frescas')],
        'CIMA CORGO · ~650 mm chuva · 100+ ha'
    )
    make_blend_panel(
        'ch31-blend.svg', 'douro',
        'PARCELAS 15, 16, 17 E 18 · DUETO PURO DE TOURIGAS',
        'Selecionado de quatro parcelas de xisto voltadas a norte-leste, com as duas nobres Tourigas de Portugal.',
        [
            ('Touriga Nacional', 60, CRIM, 'Violeta, bergamota, estrutura'),
            ('Touriga Franca', 40, '#A9434F', 'Rosa silvestre, esteva, seda'),
        ],
        '100% CORTE DE TOURIGAS DO DOURO · 0% MERLOT',
        ['As proporções variam conforme o calor da safra; a Touriga Nacional lidera o poder aromático,',
         'enquanto a Touriga Franca arredonda o meio de boca para elegância imediata à mesa.']
    )
    make_sensory_profile(
        'ch31-sensory.svg', 'douro',
        [
            ('Corpo e Concentração', 7.8, 'Médio-encorpado, polido'),
            ('Taninos e Firmeza', 7.5, 'Finos, macios e firmes'),
            ('Frescor e Acidez', 8.0, 'Tensão viva de frutas'),
            ('Integração de Carvalho', 7.4, '12 m barrica francesa'),
            ('Potencial de Guarda', 8.0, '10–15 anos sem esforço'),
        ],
        ('Ameixa vermelha e preta madura, amora,', 'violeta silvestre, groselha e ervas da serra'),
        ('Especiaria sutil de carvalho francês, baunilha,', 'lápis de cedro fino e cacau amargo'),
        ('Mineral de xisto quente, cereja seca, louro,', 'couro macio e ameixa seca saborosa'),
        sec_head='SECUNDÁRIOS · 12 MESES EM BARRICA FRANCESA',
        tert_head='TERCIÁRIOS · 7–15 ANOS EM GARRAFA'
    )
    make_evolution_curve(
        'ch31-evolution.svg', 'douro', 15, 2.0, 4.0, 10.5,
        'Ponto ideal (ex.: 2018–2021 hoje)', 'Decantar 30–45 min', 'Maturidade sedosa e sápida'
    )


def gen_ch33_duas_quintas():
    make_douro_locator(
        'ch33-locator.svg',
        'ERVAMOIRA E BONS ARES', 'Douro Superior · Duas Quintas',
        604, 114, 'superior',
        'DOIS TERROIRS · XISTO BAIXO DO CÔA (140 m) + GRANITO ALTO (600 m)',
        [(196, 248), (275, 244), (355, 238), (470, 212), (575, 198), (665, 206)],
        [(270, 244, 'Q. de Ervamoira (110–210 m)', 'Xisto seco do Côa · força'),
         (445, 216, 'Transição de Encosta', '+400 m de elevação'),
         (585, 198, 'Q. dos Bons Ares (600 m)', 'Granito frio · acidez e perfume')],
        'DOURO SUPERIOR · 110 m Xisto + 600 m Granito'
    )
    make_blend_panel(
        'ch33-blend.svg', 'douro',
        'O CORTE DAS DUAS QUINTAS · FORÇA ENCONTRA ALTITUDE',
        'João Nicolau de Almeida uniu a pesquisa parcelar em Ervamoira ao granito frio de Bons Ares.',
        [
            ('Touriga Nacional', 64, CRIM, 'Coluna vertebral, violeta, amora'),
            ('Touriga Franca', 24, '#A9434F', 'Ervas finas, esteva e seda'),
            ('Tinta Barroca e V.V.', 12, GOLD, 'Fruta escura e profundidade'),
        ],
        '100% CORTE NATIVO DO DOURO SUPERIOR · 0% MERLOT',
        ['O xisto de Ervamoira entrega fruta escura densa; o granito a 600 m de Bons Ares injeta acidez',
         'elétrica — criando um tinto do Douro Superior vibrante mesmo nas safras mais quentes.']
    )
    make_sensory_profile(
        'ch33-sensory.svg', 'douro',
        [
            ('Corpo e Concentração', 8.8, 'Denso, focado, nobre'),
            ('Taninos e Firmeza', 8.7, 'Esculpidos em granito-xisto'),
            ('Frescor e Acidez', 8.6, 'Frescor de 600 m (Bons Ares)'),
            ('Integração de Carvalho', 8.0, '18 m barrica e tonel'),
            ('Potencial de Guarda', 9.2, '15–20+ anos'),
        ],
        ('Cassis silvestre, violeta esmagada, bergamota,', 'ardósia, eucalipto e esteva seca'),
        ('Cedro fino francês, grão de café torrado,', 'cardamomo negro, chocolate amargo e cravo'),
        ('Grafite, granito molhado, folha de tabaco,', 'figo preto, trufa e longa persistência mineral'),
        sec_head='SECUNDÁRIOS · 18 MESES EM CARVALHO FRANCÊS',
        tert_head='TERCIÁRIOS · 10–20 ANOS EM GARRAFA'
    )
    make_evolution_curve(
        'ch33-evolution.svg', 'douro', 18, 3.0, 6.0, 13.5,
        'Auge granito-xisto (2015–2019)', 'Decantar 60–90 min', 'Em pé 24 h · cedro nobre'
    )


def gen_ch34_carm():
    make_douro_locator(
        'ch34-locator.svg',
        'CARM · ALMENDRA', 'Douro Superior · Pioneiro Orgânico',
        626, 86, 'superior',
        'EXTREMO CONTINENTAL · PARCELAS ORGÂNICAS DE ALMENDRA (150–420 m)',
        [(196, 250), (290, 232), (410, 212), (520, 206), (610, 216), (668, 226)],
        [(235, 242, 'Rio Douro (~130 m)', 'Calor estival (44 °C)'),
         (425, 210, 'Quinta das Marvalhas', 'Vinhas velhas orgânicas'),
         (600, 216, 'Planalto de Almendra (~400 m)', 'Vento seco · zero fungos')],
        'ALMENDRA · 100% Orgânico · &lt;400 mm/ano'
    )
    # Painel dedicado CARM: corte + choque térmico (570x188)
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 570 188" width="100%">
  <rect x="0" y="0" width="570" height="188" fill="{CREAM}"/>
  <rect x="0" y="0" width="570" height="3" fill="{CRIM}"/>
  <text x="14" y="19" font-family="Inter Tight, sans-serif" font-size="9.0" font-weight="800" letter-spacing="0.8" fill="{CRIM_DEEP}">TRIO ORGÂNICO E EXTRAÇÃO POR CHOQUE TÉRMICO</text>
  <text x="14" y="31" font-family="Inter, sans-serif" font-size="7.5" fill="{INK2}">Resfriar rapidamente uvas de Almendra antes da fermentação preserva violetas e pH vibrante.</text>

  <!-- Esquerda: 3 barras de castas -->
  <text x="14" y="50" font-family="Inter Tight, sans-serif" font-size="7.6" font-weight="800" fill="{INK}">CORTE CARM GRANDE RESERVA</text>
  <rect x="14" y="57" width="104" height="18" fill="{CRIM}"/><text x="66" y="69" font-family="Inter Tight, sans-serif" font-size="7.5" font-weight="800" fill="{PAPER}" text-anchor="middle">T. Nacional ~40%</text>
  <rect x="120" y="57" width="90" height="18" fill="#A9434F"/><text x="165" y="69" font-family="Inter Tight, sans-serif" font-size="7.5" font-weight="800" fill="{PAPER}" text-anchor="middle">T. Franca ~35%</text>
  <rect x="212" y="57" width="64" height="18" fill="{GOLD}"/><text x="244" y="69" font-family="Inter Tight, sans-serif" font-size="7.4" font-weight="800" fill="{PAPER}" text-anchor="middle">Roriz ~25%</text>

  <text x="14" y="92" font-family="Inter, sans-serif" font-size="7.4" fill="{INK}"><tspan font-weight="700">• Orgânico Certificado:</tspan> Ventos secos continentais</text>
  <text x="20" y="103" font-family="Inter, sans-serif" font-size="7.4" fill="{INK2}">evitam podridão sem fungicidas sintéticos.</text>
  <text x="14" y="118" font-family="Inter, sans-serif" font-size="7.4" fill="{INK}"><tspan font-weight="700">• Carvalho Francês Fino:</tspan> 18–20 m em barricas</text>
  <text x="20" y="129" font-family="Inter, sans-serif" font-size="7.4" fill="{INK2}">novas de grão fino geram veludo de moca.</text>
  <text x="14" y="144" font-family="Inter, sans-serif" font-size="7.4" fill="{INK}"><tspan font-weight="700">• Realeza do Azeite:</tspan> Mesmas colinas somam 14×</text>
  <text x="20" y="155" font-family="Inter, sans-serif" font-size="7.4" fill="{INK2}">Prêmios Mario Solinas ("Nobel do Azeite").</text>

  <line x1="288" y1="42" x2="288" y2="158" stroke="{RULE}" stroke-width="1"/>

  <!-- Direita: minigráfico de choque térmico -->
  <text x="300" y="50" font-family="Inter Tight, sans-serif" font-size="7.6" font-weight="800" fill="{CRIM_DEEP}">CURVA DE CHOQUE TÉRMICO</text>
  <rect x="300" y="57" width="256" height="90" fill="{PAPER}" stroke="{RULE}" stroke-width="0.8"/>
  <text x="305" y="70" font-family="JetBrains Mono, monospace" font-size="6.6" fill="#A2323E">32 °C Campo</text>
  <text x="305" y="139" font-family="JetBrains Mono, monospace" font-size="6.6" fill="#1D4B7A">10 °C A frio</text>
  <path d="M 308,66 L 348,136 L 408,136 C 430,132 440,86 472,86 L 548,92" fill="none" stroke="{CRIM}" stroke-width="2.6"/>
  <circle cx="348" cy="136" r="3.4" fill="#1D4B7A"/>
  <text x="378" y="129" font-family="Inter, sans-serif" font-size="6.7" font-weight="700" fill="#1D4B7A" text-anchor="middle">12–24 h a frio</text>
  <circle cx="485" cy="86" r="3.4" fill="{CRIM}"/>
  <text x="495" y="79" font-family="Inter, sans-serif" font-size="6.7" font-weight="700" fill="{CRIM_DEEP}" text-anchor="middle">22–26 °C cuba rasa</text>

  <rect x="14" y="162" width="542" height="19" fill="#E8F1EC"/>
  <rect x="14" y="162" width="4" height="19" fill="{FOREST}"/>
  <text x="285" y="174.5" font-family="Inter Tight, sans-serif" font-size="7.7" font-weight="800" letter-spacing="0.55" fill="{FOREST}" text-anchor="middle">100% ORGÂNICO CERTIFICADO DOURO SUPERIOR · 0% MERLOT</text>
</svg>"""
    write_svg('ch34-blend-thermal.svg', svg)

    make_sensory_profile(
        'ch34-sensory.svg', 'douro',
        [
            ('Corpo e Concentração', 9.2, 'Opulento, escuro, firme'),
            ('Taninos e Firmeza', 8.8, 'Esculpidos, aveludados'),
            ('Frescor e Acidez', 8.2, 'Equilíbrio pós-choque'),
            ('Integração de Carvalho', 8.6, '18–20 m francês novo'),
            ('Potencial de Guarda', 9.2, '15–20 anos'),
        ],
        ('Compota de amora, ameixa preta, alcaçuz,', 'lavanda silvestre, esteva e ardósia quente'),
        ('Grão de café expresso, cacau meio-amargo,', 'cedro francês tostado, cravo e especiarias'),
        ('Figo balsâmico, grafite, pimenta defumada,', 'couro de sela e final mineral sápido e denso'),
        sec_head='SECUNDÁRIOS · 18–20 M CARVALHO FRANCÊS NOVO',
        tert_head='TERCIÁRIOS · 10–20 ANOS EM GARRAFA'
    )
    make_evolution_curve(
        'ch34-evolution.svg', 'douro', 18, 3.0, 6.0, 14.0,
        'Grande harmonia (2015–2019 no auge)', 'Decantar 60–90 min', 'Em pé 24 h · cedro macio'
    )


def gen_ch35_barca_velha():
    make_douro_locator(
        'ch35-locator.svg',
        'QUINTA DA LEDA · BARCA VELHA', 'Almendra (120–280 m) + Mêda (650 m)',
        632, 92, 'superior',
        'ARQUITETURA EM DUAS ALTITUDES · QUINTA DA LEDA + MÊDA ALTA',
        [(194, 248), (305, 242), (425, 224), (545, 200), (630, 194), (670, 202)],
        [(280, 242, 'Q. da Leda (120–280 m)', '170 ha · Profundidade e seda'),
         (445, 220, 'Encosta Douro Superior', 'Motor térmico de xisto seco'),
         (615, 195, 'Mêda Alta (~600–650 m)', 'Frescor elétrico · pH 3,60')],
        'APENAS 21 SAFRAS DECLARADAS DESDE 1952'
    )
    # Painel dedicado 570x188: 21 Safras Declaradas + Evolução do Corte 1983 -> 2015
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
  <text x="14" y="19" font-family="Inter Tight, sans-serif" font-size="8.6" font-weight="800" letter-spacing="0.65" fill="{CRIM_DEEP}">AS VINTE E UMA SAFRAS DECLARADAS (1952–2015) E EVOLUÇÃO DO CORTE</text>
  <text x="14" y="31" font-family="Inter, sans-serif" font-size="7.4" fill="{INK2}">Destaques: 1952 (Estreia com Gelo) · 1999 (Carvalho Francês) · 2004 (Quinta da Leda) · 2011 e 2015 (Ápices).</text>
  {"".join(pills)}

  <line x1="14" y1="92" x2="556" y2="92" stroke="{RULE}" stroke-width="0.9"/>
  <text x="14" y="106" font-family="Inter Tight, sans-serif" font-size="7.8" font-weight="800" fill="{CRIM_DEEP}">EVOLUÇÃO DO CORTE DO BARCA VELHA · 1983 VS. 2015</text>

  <!-- Barra 1983 -->
  <text x="14" y="122" font-family="JetBrains Mono, monospace" font-size="7.4" font-weight="700" fill="{INK2}">1983</text>
  <rect x="50" y="112" width="354" height="14" fill="{GOLD}"/><text x="227" y="122" font-family="Inter, sans-serif" font-size="7.2" font-weight="700" fill="{PAPER}" text-anchor="middle">Tinta Roriz ~70% (Era Histórica)</text>
  <rect x="405" y="112" width="151" height="14" fill="#A9434F"/><text x="480" y="122" font-family="Inter, sans-serif" font-size="7.0" font-weight="700" fill="{PAPER}" text-anchor="middle">T. Franca / Nacional ~30%</text>

  <!-- Barra 2015 -->
  <text x="14" y="144" font-family="JetBrains Mono, monospace" font-size="7.4" font-weight="700" fill="{CRIM_DEEP}">2015</text>
  <rect x="50" y="134" width="217" height="15" fill="#A9434F"/><text x="158" y="144.5" font-family="Inter, sans-serif" font-size="7.2" font-weight="700" fill="{PAPER}" text-anchor="middle">Touriga Franca 43%</text>
  <rect x="268" y="134" width="202" height="15" fill="{CRIM}"/><text x="369" y="144.5" font-family="Inter, sans-serif" font-size="7.2" font-weight="700" fill="{PAPER}" text-anchor="middle">Touriga Nacional 40%</text>
  <rect x="471" y="134" width="51" height="15" fill="#3B1D36"/><text x="496" y="144.5" font-family="Inter, sans-serif" font-size="6.7" font-weight="700" fill="{PAPER}" text-anchor="middle">Sousão 10%</text>
  <rect x="523" y="134" width="33" height="15" fill="{SLATE}"/><text x="539" y="144.5" font-family="Inter, sans-serif" font-size="6.2" font-weight="700" fill="{PAPER}" text-anchor="middle">7%</text>

  <rect x="14" y="160" width="542" height="20" fill="#E8F1EC"/>
  <rect x="14" y="160" width="4" height="20" fill="{FOREST}"/>
  <text x="285" y="173" font-family="Inter Tight, sans-serif" font-size="7.5" font-weight="800" letter-spacing="0.5" fill="{FOREST}" text-anchor="middle">COMPLEMENTO 2015: 5% TINTO CÃO + 2% TINTA RORIZ · 100% DOURO NATIVO · 0% MERLOT</text>
</svg>"""
    write_svg('ch35-barca-vintages.svg', svg)

    make_sensory_profile(
        'ch35-sensory.svg', 'douro',
        [
            ('Corpo e Concentração', 9.2, 'Majestoso, arquitetônico'),
            ('Taninos e Firmeza', 9.4, 'Núcleo de ferro e seda'),
            ('Frescor e Acidez', 9.3, 'pH 3,60 · 10% Sousão'),
            ('Integração de Carvalho', 9.0, '18 m · 75% francês novo'),
            ('Potencial de Guarda', 10.0, '35–50+ anos lendários'),
        ],
        ('Ameixa escura silvestre, cereja preta, pimenta,', 'resina de pinho, esteva e ardósia moída'),
        ('Caixa de cedro Havana, especiaria francesa,', 'cravo, cacau sutil e avelã torrada'),
        ('Folha de charuto, trufa, bosque, figo seco,', 'couro fino e final mineral transcendente'),
        sec_head='SECUNDÁRIOS · 18 M CARVALHO + 7 ANOS EM GAIA',
        tert_head='TERCIÁRIOS · 15–50+ ANOS EM GARRAFA'
    )
    make_evolution_curve(
        'ch35-evolution.svg', 'douro', 40, 8.5, 14.0, 30.0,
        'Auge transcendente (ícones 1995–2011)', 'Decantar 90 min jovem', 'Em pé 48 h · servir devagar'
    )


if __name__ == '__main__':
    gen_ch31_aciprestes()
    gen_ch33_duas_quintas()
    gen_ch34_carm()
    gen_ch35_barca_velha()
    print('All Part 3 Douro pt-BR SVGs generated.')
