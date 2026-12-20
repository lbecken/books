#!/usr/bin/env python3
"""
Gera SVGs de referência de alta densidade para a Parte 6 e a Parte 7 em pt-BR:
  - p6-palate-constellation.svg (680x316): Mapa 2D de Paladar dos 12 Vinhos Centrais + 8 Novas Descobertas
  - p7-vintage-chart.svg (680x458): Matriz de Safras Portuguesas (2005–2024) no Douro, Alentejo e Setúbal
"""
import os

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "assets", "diagrams-pt-br"))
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
    print(f'SVG gerado: {name}')


def gen_palate_constellation():
    """Gráfico de Dispersão 2D 680x316: Estrutura/Firmeza (X) vs Perfil Aromático (Y)."""
    w, h = 680, 316
    gx, gy, gw, gh = 54, 34, 604, 240

    def sx(v):
        return gx + (v / 10.0) * gw

    def sy(v):
        # v=0 inferior (especiaria solar rica), v=10 superior (frescor mineral/costeiro)
        return gy + gh - (v / 10.0) * gh

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">']
    out.append(f'<rect width="{w}" height="{h}" fill="{CREAM}"/>')
    out.append(f'<rect width="{w}" height="3" fill="{PLUM}"/>')
    out.append(f'<text x="14" y="19" font-family="Inter Tight, sans-serif" font-size="9.4" font-weight="800" letter-spacing="0.85" fill="{PLUM}">CONSTELAÇÃO DE PALADAR DAS 20 GARRAFAS · 12 VINHOS CENTRAIS + 8 DESCOBERTAS</text>')

    # Fundo do gráfico e grade de quadrantes
    out.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" fill="{PAPER}" stroke="{RULE}" stroke-width="1"/>')
    out.append(f'<line x1="{gx+gw/2}" y1="{gy}" x2="{gx+gw/2}" y2="{gy+gh}" stroke="{RULE}" stroke-width="1" stroke-dasharray="4 3"/>')
    out.append(f'<line x1="{gx}" y1="{gy+gh/2}" x2="{gx+gw}" y2="{gy+gh/2}" stroke="{RULE}" stroke-width="1" stroke-dasharray="4 3"/>')

    # Rótulos sutis dos quadrantes nas margens externas
    out.append(f'<text x="{gx+8}" y="{gy+13}" font-family="Inter Tight, sans-serif" font-size="6.7" font-weight="800" fill="{INK3}" opacity="0.82">POLIDOS E DE FRESCOR MINERAL</text>')
    out.append(f'<text x="{gx+gw-8}" y="{gy+13}" text-anchor="end" font-family="Inter Tight, sans-serif" font-size="6.7" font-weight="800" fill="{INK3}" opacity="0.82">MONUMENTAIS E DE TENSÃO FRESCA</text>')
    out.append(f'<text x="{gx+8}" y="{gy+gh-6}" font-family="Inter Tight, sans-serif" font-size="6.7" font-weight="800" fill="{INK3}" opacity="0.82">VELUDO SOLAR E ACESSÍVEL</text>')
    out.append(f'<text x="{gx+gw-8}" y="{gy+gh-6}" text-anchor="end" font-family="Inter Tight, sans-serif" font-size="6.7" font-weight="800" fill="{INK3}" opacity="0.82">POTÊNCIA ESCURA E ESPECIARIAS</text>')

    # 12 Vinhos Centrais: (x_grip, y_fresh, label, color, dx, dy, anchor) — sem sobreposição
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

    # 8 Novas Descobertas (Losangos vazados em ameixa — sem sobreposição)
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

    # Títulos dos eixos
    out.append(f'<text x="{gx+gw/2}" y="{gy+gh+16}" text-anchor="middle" font-family="Inter Tight, sans-serif" font-size="7.8" font-weight="800" fill="{INK2}" letter-spacing="0.6">ARQUITETURA TÂNICA E GUARDA  →  (MACIO NO DIA A DIA  ····  ÍCONE DE 40 ANOS)</text>')
    out.append(f'<text x="16" y="{gy+gh/2}" text-anchor="middle" font-family="Inter Tight, sans-serif" font-size="7.0" font-weight="800" fill="{INK2}" letter-spacing="0.45" transform="rotate(-90 16 {gy+gh/2})">ESPECIARIA SOLAR  →  FRESCOR MINERAL / COSTEIRO</text>')

    # Barra de legenda no rodapé
    ly = 305
    out.append(f'<circle cx="62" cy="{ly-3}" r="4.2" fill="{CRIM}"/><text x="70" y="{ly}" font-family="Inter, sans-serif" font-size="7.4" fill="{INK}">Douro (5)</text>')
    out.append(f'<circle cx="132" cy="{ly-3}" r="4.2" fill="{OCHRE}"/><text x="140" y="{ly}" font-family="Inter, sans-serif" font-size="7.4" fill="{INK}">Alentejo (5)</text>')
    out.append(f'<circle cx="212" cy="{ly-3}" r="4.2" fill="{TEAL}"/><text x="220" y="{ly}" font-family="Inter, sans-serif" font-size="7.4" fill="{INK}">Setúbal (2)</text>')
    out.append(f'<polygon points="292,{ly-7.5} 296.5,{ly-3} 292,{ly+1.5} 287.5,{ly-3}" fill="{PAPER}" stroke="{PLUM}" stroke-width="1.7"/>')
    out.append(f'<text x="302" y="{ly}" font-family="Inter, sans-serif" font-size="7.4" font-weight="700" fill="{PLUM}">8 Novas Descobertas (Estritamente 0% Merlot)</text>')
    out.append('</svg>')
    save('p6-palate-constellation.svg', '\n'.join(out))


def gen_vintage_chart():
    """Matriz 680x458 de Qualidade de Safras Portuguesas (2005–2024) para Douro, Alentejo e Setúbal."""
    w, h = 680, 458
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">']
    out.append(f'<rect width="{w}" height="{h}" fill="{CREAM}"/>')
    out.append(f'<rect width="{w}" height="3" fill="{SLATE}"/>')
    out.append(f'<text x="14" y="20" font-family="Inter Tight, sans-serif" font-size="9.5" font-weight="800" letter-spacing="0.85" fill="{SLATE}">VINTE SAFRAS EM RESUMO · SAFRAS DE TINTOS PORTUGUESES (2005–2024)</text>')

    # Cabeçalhos das colunas
    headers = [
        (16, 'ANO', 'start'),
        (68, 'DOURO DOC', 'middle'),
        (140, 'ALENTEJO', 'middle'),
        (212, 'SETÚBAL', 'middle'),
        (276, 'ÍCONES', 'middle'),
        (312, 'CLIMA DA SAFRA E CARÁTER DE ADEGA', 'start'),
        (664, 'SITUAÇÃO 2026', 'end'),
    ]
    for hx, htxt, anch in headers:
        out.append(f'<text x="{hx}" y="38" text-anchor="{anch}" font-family="Inter Tight, sans-serif" font-size="7.3" font-weight="800" fill="{INK2}" letter-spacing="0.5">{htxt}</text>')
    out.append(f'<line x1="14" y1="44" x2="666" y2="44" stroke="{SLATE}" stroke-width="1.2"/>')

    RCOL = {5: '#7E1F2E', 4: '#265940', 3: '#9C7324', 2: '#8B8279'}
    RLBL = {5: '96–100', 4: '92–95', 3: '88–91', 2: '84–87'}

    rows = [
        (2024, 4, 4, 4, '—', 'Ano equilibrado; fruta vibrante e frescor refinado.', 'Barrica / Guarda'),
        (2023, 4, 4, 4, '—', 'Verão quente moderado por chuvas de set.; aromático e amplo.', 'Guardar · 2028+'),
        (2022, 4, 4, 4, '—', 'Seca extrema (46,5°C); vinhas velhas brilharam (Crasto 96 pts).', 'Guardar / Decantar'),
        (2021, 5, 4, 5, '—', 'Safra fresca e clássica; acidez cortante e 20 anos de guarda.', '★ Comprar e Guardar'),
        (2020, 4, 4, 4, '—', 'Colheita quente e curta; concentrado, especiado e macio.', 'Abrindo · Decantar'),
        (2019, 5, 5, 5, 'PM', 'Perfeição sedosa geral; 95 pts Crasto e Borba; 17º Pêra-Manca!', '★ Auge / Guardar'),
        (2018, 5, 5, 4, 'PM', 'Fresco, vertical e aromático; equilíbrio elétrico e preciso.', '★ No Auge Agora'),
        (2017, 5, 5, 4, '—', 'Safra precoce e seca; tintos densos e potentes para 15+ anos.', '★ Janela Ideal'),
        (2016, 4, 4, 4, '—', 'Primavera fresca e fim quente; gracioso, sedoso e perfumado.', '★ Beber Agora'),
        (2015, 5, 5, 5, 'BV·PM', 'Clássico ibérico! Barca Velha e Pêra-Manca ambos declarados.', '★ Auge Harmônico'),
        (2014, 3, 4, 4, 'PM', 'Douro seletivo (chuvas); Évora seca brilhou no Pêra-Manca.', 'Beber 2026–28'),
        (2013, 3, 4, 3, 'PM', 'Safra fresca e contida; porte elegante e tenso no Alentejo.', 'Beber Agora'),
        (2012, 4, 4, 4, '—', 'Inverno seco e verão ameno; harmonia fina e discreta.', 'Auge / Beber'),
        (2011, 5, 5, 5, 'BV·PM', 'Safra do século! Profundidade histórica e fôlego de 40 anos.', '★ Auge de Ícone'),
        (2010, 4, 4, 4, '—', 'Colheita generosa de acidez viva; cedro e figo evoluídos.', 'Auge Harmônico'),
        (2009, 4, 4, 4, '—', 'Quente, rico e opulento; notas terciárias de cacau e couro.', 'Beber em Breve'),
        (2008, 5, 5, 4, 'BV·PM', 'Elegância clássica fresca — lendas Barca Velha e Pêra-Manca!', '★ Auge Maduro'),
        (2007, 4, 5, 4, 'PM', 'Ano seco equilibrado; grande Porto e estrutura régia em Évora.', 'Auge Maduro'),
        (2006, 3, 3, 4, '—', 'Safra quente irregular; Setúbal e Alentejo mantiveram charme.', 'Beber Agora'),
        (2005, 5, 5, 5, 'PM', 'Crasto 3º no Mundo! Ícone Pêra-Manca; nobre graça de 20 anos.', '★ Grande Maduro'),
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

    # Legenda no rodapé
    ly = 447
    for lx, col, txt in [(16, '#7E1F2E', '96–100 Lendária'), (112, '#265940', '92–95 Excepcional'), (214, '#9C7324', '88–91 Muito Boa'), (310, '#8B8279', '84–87 Seletiva')]:
        out.append(f'<rect x="{lx}" y="{ly-7.5}" width="10" height="8.5" fill="{col}"/>')
        out.append(f'<text x="{lx+14}" y="{ly}" font-family="Inter, sans-serif" font-size="7.1" fill="{INK2}">{txt}</text>')
    out.append(f'<rect x="415" y="{ly-7.5}" width="26" height="8.5" fill="{CELLAR}"/><text x="428" y="{ly-0.6}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="5.8" fill="#E3C787">BV·PM</text>')
    out.append(f'<text x="446" y="{ly}" font-family="Inter, sans-serif" font-size="7.1" font-weight="700" fill="{INK}">Safra Declarada: Barca Velha (BV) / Pêra-Manca (PM)</text>')
    out.append('</svg>')
    save('p7-vintage-chart.svg', '\n'.join(out))


if __name__ == '__main__':
    gen_palate_constellation()
    gen_vintage_chart()
    print('SVGs de referência das Partes 6 e 7 gerados.')
