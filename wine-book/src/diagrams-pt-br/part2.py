#!/usr/bin/env python3
"""
Gera diagramas SVG vetoriais da Parte 2: A Arte (paleta Terracota #9E4A24) em pt-BR.
Saída em ../../assets/diagrams-pt-br/p2-*.svg
"""
import os
import textwrap

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'assets', 'diagrams-pt-br'))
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
    print(f'SVG gerado: {name}')


def gen_castas_matrix(filename, title, subtitle, rows, accent_main):
    """Matriz compacta de barras estruturais para 6 castas x 4 atributos."""
    w, h = 680, 198
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">']
    out.append(f'<rect width="{w}" height="{h}" fill="{CREAM}"/>')
    out.append(f'<line x1="0" y1="0" x2="{w}" y2="0" stroke="{accent_main}" stroke-width="2.5"/>')
    out.append(f'<text x="16" y="21" font-family="{FONT_SANS}" font-size="9.5" font-weight="800" fill="{INK}" letter-spacing="0.9">{title}</text>')
    out.append(f'<text x="{w-16}" y="21" text-anchor="end" font-family="{FONT_MONO}" font-size="8" fill="{MUTED}">{subtitle}</text>')

    cols = [
        ('CASCA E COR', 186, CRIM),
        ('FIRMEZA TÂNICA', 310, TERR),
        ('ACIDEZ', 434, NAVY),
        ('AROMA E FRESCOR', 558, GOLD),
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
            # marcas de divisão na escala 1..5
            for t in range(1, 5):
                tx = cx + t * (bar_w / 5.0)
                out.append(f'<line x1="{tx:.1f}" y1="{y-10}" x2="{tx:.1f}" y2="{y-1.5}" stroke="{PAPER}" stroke-width="0.9"/>')
    out.append('</svg>')
    save(filename, '\n'.join(out))


def gen_merlot_science():
    """Infográfico duplo: Relação Casca-Polpa de Polifenóis + Curva de Evolução no Paladar."""
    w, h = 680, 206
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">']
    out.append(f'<rect width="{w}" height="{h}" fill="{CREAM}"/>')
    out.append(f'<line x1="0" y1="0" x2="{w}" y2="0" stroke="{TERR}" stroke-width="2.5"/>')

    # Painel esquerdo: relação casca-polpa de tanino/acidez
    out.append(f'<text x="16" y="20" font-family="{FONT_SANS}" font-size="8.6" font-weight="800" fill="{INK}" letter-spacing="0.7">TANINO E ACIDEZ NA RELAÇÃO CASCA-POLPA</text>')
    out.append(f'<text x="16" y="32" font-family="{FONT_SANS}" font-size="7.5" fill="{MUTED}">Por que castas portuguesas de casca grossa mantêm firmeza no calor</text>')

    bars = [
        ('Touriga Nacional', 92, 86, CRIM, 'Bago pequeno · casca grossa'),
        ('Alicante Bouschet', 96, 82, '#531926', 'Polpa e casca tintas'),
        ('Cabernet Sauvignon', 88, 80, TEAL, 'Bago pequeno · cassis firme'),
        ('Aragonez / T. Roriz', 78, 72, GOLD, 'Casca grossa · espinha seca'),
        ('Merlot (Clima Quente)', 46, 38, '#9A8E84', 'Bago maior · casca fina · pouca acidez'),
    ]
    y = 54
    for name, tannin, acid, col, note in bars:
        out.append(f'<text x="16" y="{y}" font-family="{FONT_SANS}" font-size="8.4" font-weight="700" fill="{INK}">{name}</text>')
        out.append(f'<text x="318" y="{y}" text-anchor="end" font-family="{FONT_MONO}" font-size="6.8" fill="{MUTED}">{note}</text>')
        # Barra de tanino
        out.append(f'<rect x="16" y="{y+4}" width="296" height="6.5" fill="#E3DCD0"/>')
        out.append(f'<rect x="16" y="{y+4}" width="{296*tannin/100:.1f}" height="6.5" fill="{col}"/>')
        # Barra de acidez
        out.append(f'<rect x="16" y="{y+12}" width="296" height="4.5" fill="#E3DCD0"/>')
        out.append(f'<rect x="16" y="{y+12}" width="{296*acid/100:.1f}" height="4.5" fill="{NAVY}" opacity="0.85"/>')
        y += 28

    out.append(f'<rect x="16" y="191" width="10" height="5" fill="{CRIM}"/>')
    out.append(f'<text x="30" y="196" font-family="{FONT_SANS}" font-size="7.2" fill="{INK2}">Tanino Fenólico da Casca</text>')
    out.append(f'<rect x="136" y="191" width="10" height="5" fill="{NAVY}"/>')
    out.append(f'<text x="150" y="196" font-family="{FONT_SANS}" font-size="7.2" fill="{INK2}">Retenção de Acidez Natural</text>')

    # Divisória
    out.append(f'<line x1="336" y1="14" x2="336" y2="196" stroke="{RULE}" stroke-width="1"/>')

    # Painel direito: curva de arquitetura de paladar (Ataque -> Meio de Boca -> Final)
    px, py, pw, ph = 354, 46, 306, 124
    out.append(f'<text x="354" y="20" font-family="{FONT_SANS}" font-size="9" font-weight="800" fill="{INK}" letter-spacing="0.8">ARQUITETURA DE PALADAR NA BOCA</text>')
    out.append(f'<text x="354" y="32" font-family="{FONT_SANS}" font-size="7.5" fill="{MUTED}">Firmeza tátil e frescor do ataque ao final de 30 segundos</text>')
    out.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="{PAPER}" stroke="{RULE}" stroke-width="0.8"/>')
    for frac in (0.25, 0.5, 0.75):
        gy = py + ph * frac
        out.append(f'<line x1="{px}" y1="{gy:.1f}" x2="{px+pw}" y2="{gy:.1f}" stroke="#E6E0D5" stroke-width="0.7" stroke-dasharray="3,3"/>')

    # Curva Reserva Português: coluna vertical crescente, final fresco sustentado
    pt_path = f'M {px+8} {py+86} C {px+65} {py+48}, {px+130} {py+24}, {px+185} {py+20} S {px+265} {py+24}, {px+298} {py+34}'
    out.append(f'<path d="{pt_path}" fill="none" stroke="{CRIM}" stroke-width="3"/>')
    # Curva Merlot quente: pico doce amplo no meio de boca, queda rápida e macia
    mer_path = f'M {px+8} {py+62} C {px+55} {py+32}, {px+110} {py+34}, {px+162} {py+58} S {px+245} {py+104}, {px+298} {py+110}'
    out.append(f'<path d="{mer_path}" fill="none" stroke="#9A8E84" stroke-width="2.4" stroke-dasharray="5,3"/>')

    # Rótulos das curvas
    out.append(f'<text x="{px+pw-6}" y="{py+13}" text-anchor="end" font-family="{FONT_SANS}" font-size="7.6" font-weight="800" fill="{CRIM}">Reserva Português (garra seca e frescor)</text>')
    out.append(f'<text x="{px+pw-6}" y="{py+54}" text-anchor="end" font-family="{FONT_SANS}" font-size="7.4" font-weight="700" fill="#7D7268">Merlot quente (macio, final curto)</text>')

    # Rótulos eixo X
    out.append(f'<text x="{px+12}" y="{py+ph+13}" font-family="{FONT_MONO}" font-size="7.3" fill="{INK2}">ATAQUE (0–3s)</text>')
    out.append(f'<text x="{px+pw/2}" y="{py+ph+13}" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.3" fill="{INK2}">MEIO DE BOCA</text>')
    out.append(f'<text x="{px+pw-8}" y="{py+ph+13}" text-anchor="end" font-family="{FONT_MONO}" font-size="7.3" fill="{INK2}">FINAL (15–40s)</text>')
    out.append(f'<text x="{px}" y="196" font-family="{FONT_SANS}" font-size="7.1" fill="{MUTED}">Proteína e gordura domam taninos secos, revelando fruta e especiarias.</text>')
    out.append('</svg>')
    save('p2-merlot-palate-curve.svg', '\n'.join(out))


def gen_fermentation_temp():
    """Curva Térmica e de Extração na Fermentação de Tintos."""
    w, h = 680, 186
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">']
    out.append(f'<rect width="{w}" height="{h}" fill="{CREAM}"/>')
    out.append(f'<line x1="0" y1="0" x2="{w}" y2="0" stroke="{TERR}" stroke-width="2.5"/>')
    out.append(f'<text x="16" y="20" font-family="{FONT_SANS}" font-size="9.2" font-weight="800" fill="{INK}" letter-spacing="0.8">CURVA TÉRMICA DA FERMENTAÇÃO · O PAPEL DO FRIO EM PORTUGAL</text>')
    out.append(f'<text x="{w-16}" y="20" text-anchor="end" font-family="{FONT_MONO}" font-size="7.6" fill="{MUTED}">DIAS 1–24</text>')

    gx, gy, gw, gh = 48, 34, 610, 118
    out.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" fill="{PAPER}" stroke="{RULE}" stroke-width="0.8"/>')

    # Zona de perigo (>32°C)
    out.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="28" fill="#B23A48" opacity="0.13"/>')
    out.append(f'<text x="{gx+gw-8}" y="{gy+16}" text-anchor="end" font-family="{FONT_SANS}" font-size="7.5" font-weight="800" fill="#8C2332">ZONA DE PERIGO (&gt;32 °C): Fruta cozida · estresse de leveduras · parada</text>')

    # Faixa ideal (24-28°C)
    out.append(f'<rect x="{gx}" y="{gy+34}" width="{gw}" height="26" fill="{TEAL}" opacity="0.12"/>')
    out.append(f'<text x="{gx+gw-8}" y="{gy+50}" text-anchor="end" font-family="{FONT_SANS}" font-size="7.5" font-weight="700" fill="{TEAL}">EXTRAÇÃO IDEAL (24–28 °C): Cor, taninos nobres e aromas frescos</text>')

    # Marcas Y: 36, 30, 24, 18, 12
    for temp, yoff in [(36, 10), (30, 34), (24, 60), (18, 86), (12, 110)]:
        yy = gy + yoff
        out.append(f'<line x1="{gx}" y1="{yy}" x2="{gx+gw}" y2="{yy}" stroke="#E6E0D5" stroke-width="0.7"/>')
        out.append(f'<text x="{gx-6}" y="{yy+3}" text-anchor="end" font-family="{FONT_MONO}" font-size="7.6" fill="{INK2}">{temp}°C</text>')

    # Fermentação quente sem controle (vermelho tracejado)
    hot = f'M {gx+10} {gy+62} C {gx+75} {gy+50}, {gx+135} {gy+14}, {gx+210} {gy+8} C {gx+270} {gy+5}, {gx+325} {gy+26}, {gx+375} {gy+44}'
    out.append(f'<path d="{hot}" fill="none" stroke="#B23A48" stroke-width="2" stroke-dasharray="4,3"/>')
    out.append(f'<text x="{gx+195}" y="{gy+25}" font-family="{FONT_SANS}" font-size="7.2" font-weight="700" fill="#8C2332">Mosto sem frio (pré-1952)</text>')

    # Curva moderna controlada (terracota forte)
    ctrl = f'M {gx+10} {gy+108} L {gx+85} {gy+106} C {gx+135} {gy+102}, {gx+165} {gy+44}, {gx+245} {gy+44} C {gx+335} {gy+44}, {gx+385} {gy+56}, {gx+455} {gy+74} L {gx+595} {gy+78}'
    out.append(f'<path d="{ctrl}" fill="none" stroke="{TERR}" stroke-width="3.2"/>')

    # Marcadores de fase no eixo X
    phases = [
        (48, '1. MACERAÇÃO A FRIO (10–12 °C)', 'Dias 1–3 · Cor e perfume'),
        (240, '2. FERMENTAÇÃO ATIVA (24–28 °C)', 'Dias 4–12 · Pisa e remontagem'),
        (430, '3. PÓS-MACERAÇÃO (22–24 °C)', 'Dias 13–20 · Polimento tânico'),
        (560, '4. MALOLÁTICA (~20 °C)', 'Ácido málico → lático'),
    ]
    for px, ptitle, psub in phases:
        out.append(f'<circle cx="{gx+px}" cy="{gy+118}" r="3" fill="{TERR}"/>')
        out.append(f'<text x="{gx+px}" y="{gy+133}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.1" font-weight="800" fill="{INK}">{ptitle}</text>')
        out.append(f'<text x="{gx+px}" y="{gy+144}" text-anchor="middle" font-family="{FONT_SANS}" font-size="6.8" fill="{MUTED}">{psub}</text>')

    out.append('</svg>')
    save('p2-fermentation-temp.svg', '\n'.join(out))


def gen_oak_comparison():
    """Tamanho do Casco (Relação Superfície/Volume) + Química do Carvalho Francês vs. Americano."""
    w, h = 680, 194
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">']
    out.append(f'<rect width="{w}" height="{h}" fill="{CREAM}"/>')
    out.append(f'<line x1="0" y1="0" x2="{w}" y2="0" stroke="{TERR}" stroke-width="2.5"/>')
    out.append(f'<text x="16" y="20" font-family="{FONT_SANS}" font-size="9" font-weight="800" fill="{INK}" letter-spacing="0.8">CASCO E RELAÇÃO MADEIRA / VINHO</text>')
    out.append(f'<text x="356" y="20" font-family="{FONT_SANS}" font-size="8.7" font-weight="800" fill="{INK}" letter-spacing="0.6">QUÍMICA: CARVALHO FRANCÊS VS. AMERICANO</text>')

    # Esquerda: 3 silhuetas proporcionais de cascos + razão cm²/L
    vessels = [
        (72, 108, 22, 30, 'Barrica 225 L', '91 cm²/L', 'Mais especiaria e O₂', TERR),
        (178, 98, 30, 40, 'Tonneau 500 L', '69 cm²/L', 'Moldura sutil', GOLD),
        (282, 82, 40, 56, 'Tonel 3.500 L', '36 cm²/L', 'Fruta pura e guarda', CRIM),
    ]
    for cx, cy, rx, ry, label, ratio, desc, col in vessels:
        out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{col}" opacity="0.16" stroke="{col}" stroke-width="2"/>')
        out.append(f'<line x1="{cx-rx+3}" y1="{cy-ry*0.45:.1f}" x2="{cx+rx-3}" y2="{cy-ry*0.45:.1f}" stroke="{col}" stroke-width="1.5"/>')
        out.append(f'<line x1="{cx-rx+3}" y1="{cy+ry*0.45:.1f}" x2="{cx+rx-3}" y2="{cy+ry*0.45:.1f}" stroke="{col}" stroke-width="1.5"/>')
        out.append(f'<text x="{cx}" y="{cy+4}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" font-weight="700" fill="{INK}">{ratio}</text>')
        out.append(f'<text x="{cx}" y="156" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.4" font-weight="800" fill="{INK}">{label}</text>')
        out.append(f'<text x="{cx}" y="169" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.3" fill="{MUTED}">{desc}</text>')

    out.append(f'<text x="16" y="185" font-family="{FONT_SANS}" font-size="7.1" fill="{INK2}">Dobrar o volume do casco reduz em ~21% o contato com a madeira, suavizando o carvalho.</text>')
    out.append(f'<line x1="340" y1="14" x2="340" y2="184" stroke="{RULE}" stroke-width="1"/>')

    # Direita: barras pareadas Francês vs. Americano em 4 compostos
    compounds = [
        ('Elagitaninos Finos (Textura Sedosa)', 92, 40),
        ('Cravo e Especiarias Escuras (Eugenol)', 82, 58),
        ('Coco Doce / Baunilha (Lactonas)', 42, 94),
        ('Grão Fino · Micro-oxigenação Lenta', 90, 56),
    ]
    y = 44
    for cname, fr, us in compounds:
        out.append(f'<text x="356" y="{y}" font-family="{FONT_SANS}" font-size="8" font-weight="700" fill="{INK}">{cname}</text>')
        # Francês
        out.append(f'<rect x="356" y="{y+5}" width="280" height="7" fill="#E3DCD0"/>')
        out.append(f'<rect x="356" y="{y+5}" width="{280*fr/100:.1f}" height="7" fill="{TERR}"/>')
        out.append(f'<text x="642" y="{y+11}" font-family="{FONT_MONO}" font-size="6.8" font-weight="700" fill="{TERR}">FR</text>')
        # Americano
        out.append(f'<rect x="356" y="{y+14}" width="280" height="7" fill="#E3DCD0"/>')
        out.append(f'<rect x="356" y="{y+14}" width="{280*us/100:.1f}" height="7" fill="{GOLD}"/>')
        out.append(f'<text x="642" y="{y+20}" font-family="{FONT_MONO}" font-size="6.8" font-weight="700" fill="{GOLD}">EUA</text>')
        y += 34

    out.append(f'<text x="356" y="185" font-family="{FONT_SANS}" font-size="7.1" fill="{INK2}">Todos os 12 usam carvalho francês; Crasto (15%) e Esporão somam carvalho americano.</text>')
    out.append('</svg>')
    save('p2-oak-comparison.svg', '\n'.join(out))


def gen_serving_decanting():
    """Escala Precisa de Temperatura + Guia Prático de Decantação."""
    w, h = 680, 184
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">']
    out.append(f'<rect width="{w}" height="{h}" fill="{CREAM}"/>')
    out.append(f'<line x1="0" y1="0" x2="{w}" y2="0" stroke="{TERR}" stroke-width="2.5"/>')
    out.append(f'<text x="16" y="20" font-family="{FONT_SANS}" font-size="9.2" font-weight="800" fill="{INK}" letter-spacing="0.8">TERMÔMETRO DE SERVIÇO · POR QUE 16–18 °C REVELA CADA RESERVA</text>')

    # Escala horizontal de temperatura de 8°C a 24°C
    sx, sy, sw, sh = 24, 42, 632, 26

    def tx(t):
        return sx + (t - 8.0) / 16.0 * sw

    zones = [
        (8, 12, '#3B7EA1', 'BRANCOS FRESCOS (9–11 °C)'),
        (12, 16, '#6D8C78', 'ADEGA FRESCA (12–15 °C)'),
        (16, 18.5, CRIM, 'IDEAL 16–18 °C'),
        (18.5, 24, '#C86D51', 'QUENTE DEMAIS (&gt;20 °C · ÁLCOOL DOMINA)'),
    ]
    for t0, t1, col, label in zones:
        x0, x1 = tx(t0), tx(t1)
        out.append(f'<rect x="{x0:.1f}" y="{sy}" width="{x1-x0:.1f}" height="{sh}" fill="{col}"/>')
        out.append(f'<text x="{(x0+x1)/2:.1f}" y="{sy+16}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.1" font-weight="800" fill="#FFFFFF">{label}</text>')

    # Moldura de destaque em 16–18,5 °C
    out.append(f'<rect x="{tx(16):.1f}" y="{sy-4}" width="{tx(18.5)-tx(16):.1f}" height="{sh+8}" fill="none" stroke="{CELLAR}" stroke-width="2.2"/>')

    # Marcas de temperatura
    for t in range(8, 25, 2):
        x = tx(t)
        out.append(f'<line x1="{x:.1f}" y1="{sy+sh}" x2="{x:.1f}" y2="{sy+sh+6}" stroke="{INK2}" stroke-width="1"/>')
        out.append(f'<text x="{x:.1f}" y="{sy+sh+17}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8" font-weight="700" fill="{INK}">{t}°C</text>')

    # Faixa inferior de 3 colunas com protocolo de decantação
    cards = [
        (24, 'RESERVA JOVEM (2–5 ANOS)', '45–90 min decantação', 'Aeração vigorosa em decantador amplo para domar taninos de montanha e abrir fruta escura e ervas.', TERR),
        (238, 'MATURIDADE PLENA (6–12 ANOS)', '30–45 min decantação', 'Decantação suave para revelar couro, cedro e grafite, verificando se já há borra fina natural.', GOLD),
        (452, 'ANTIGO / NÃO FILTRADO (12+ ANOS)', 'Em pé 24h · servir lento', 'Verter devagar sobre fonte de luz; parar ao surgir borra no ombro e servir em até 45 minutos.', CRIM),
    ]
    for cx, ctitle, ctime, cdesc, col in cards:
        out.append(f'<rect x="{cx}" y="100" width="204" height="72" fill="{PAPER}" stroke="{RULE}" stroke-width="0.9"/>')
        out.append(f'<rect x="{cx}" y="100" width="204" height="4" fill="{col}"/>')
        out.append(f'<text x="{cx+10}" y="118" font-family="{FONT_SANS}" font-size="7.4" font-weight="800" fill="{col}" letter-spacing="0.4">{ctitle}</text>')
        out.append(f'<text x="{cx+10}" y="131" font-family="{FONT_SERIF}" font-size="10.2" font-weight="700" fill="{INK}">{ctime}</text>')
        lines = textwrap.wrap(cdesc, width=42)[:3]
        ys = (146, 157, 167)
        for ln, ly in zip(lines, ys):
            out.append(f'<text x="{cx+10}" y="{ly}" font-family="{FONT_SANS}" font-size="7.1" fill="{INK2}">{ln}</text>')

    out.append('</svg>')
    save('p2-serving-decanting.svg', '\n'.join(out))


if __name__ == '__main__':
    gen_castas_matrix(
        'p2-douro-castas-bars.svg',
        'CASTAS NOBRES DO DOURO · PERFIL ESTRUTURAL (ESCALA 1–5)',
        'ARQUITETAS · PARTE 3',
        [
            ('Touriga Nacional', 'Rei · Bergamota', [5.0, 4.7, 4.2, 5.0]),
            ('Touriga Franca', 'Seda · Esteva', [4.2, 4.0, 3.8, 4.6]),
            ('Tinta Roriz', 'Nervo · Ameixa', [4.3, 4.2, 3.6, 3.7]),
            ('Tinta Barroca', 'Macia · Encosta', [3.6, 3.3, 3.2, 3.5]),
            ('Tinto Cão', 'Acidez · Picante', [4.4, 4.3, 4.9, 4.2]),
            ('Sousão', 'Tintureira · Tinta', [5.0, 4.6, 5.0, 3.8]),
        ],
        TERR
    )
    gen_castas_matrix(
        'p2-south-castas-bars.svg',
        'ALENTEJO, SETÚBAL E ALIADAS · PERFIL ESTRUTURAL (1–5)',
        'ARQUITETAS · PARTES 4 E 5',
        [
            ('Alicante Bouschet', 'Polpa Tinta', [5.0, 4.8, 4.3, 4.0]),
            ('Aragonez', 'Base Alentejo', [4.2, 4.1, 3.7, 3.8]),
            ('Trincadeira', 'Menta · Elegante', [3.9, 3.8, 4.5, 4.6]),
            ('Castelão', 'Areias Setúbal', [3.8, 4.0, 4.3, 4.1]),
            ('Cabernet Sauvignon', 'Cassis · Porte', [4.7, 4.9, 4.2, 4.3]),
            ('Syrah', 'Pimenta · Corpo', [4.6, 4.2, 4.0, 4.5]),
        ],
        GOLD
    )
    gen_merlot_science()
    gen_fermentation_temp()
    gen_oak_comparison()
    gen_serving_decanting()
    print('Todos os diagramas da Parte 2 foram gerados.')
