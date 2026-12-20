#!/usr/bin/env python3
"""
Biblioteca reutilizável V2 de gráficos SVG vetoriais (edição pt-BR) para as
12 monografias de vinhos (Partes 3 Douro, 4 Alentejo e 5 Península de Setúbal).
Mantém as proporções exatas de ch32_crasto.py:
  - Mapa localizador + perfil altitudinal: 680 x 264
  - Painel de corte / destaque técnico: 570 x 188
  - Perfil sensorial (5 barras + 3 camadas aromáticas): 570 x 154
  - Curva de evolução na adega: 570 x 158
"""
import os

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "assets", "diagrams-pt-br"))
os.makedirs(OUT, exist_ok=True)

THEMES = {
    'douro':    ('#7E1F2E', '#5E1420', '#B8606E', '#F5ECEE'),
    'alentejo': ('#8A651A', '#5E4410', '#BA984C', '#F6F0E0'),
    'setubal':  ('#1A6466', '#104446', '#569799', '#E6F1F1'),
}

GOLD = "#A97C2E"
GOLD_TINT = "#F8F2E4"
SLATE = "#1A1822"
INK = "#1C191C"
INK2 = "#4A4448"
INK3 = "#7A7276"
PAPER = "#FFFDF8"
CREAM = "#F4EFE4"
RULE = "#DAD1C3"
RIVER = "#35617D"
RIVER_SOFT = "#C6DAE7"
FOREST = "#265940"


def write_svg(name, content):
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"SVG written: {name}")


def _portugal_inset(region_key, pin_xy, region_label, accent, accent_deep):
    """Painel esquerdo 170x264 com mapa de Portugal, terroir ativo e marcador da propriedade."""
    px, py = pin_xy
    al_op = "0.78" if region_key == 'alentejo' else "0.26"
    st_op = "0.86" if region_key == 'setubal' else "0.34"
    dr_op = "0.84" if region_key == 'douro' else "0.28"
    return f"""
  <rect x="0" y="0" width="170" height="264" fill="{CREAM}"/>
  <rect x="0" y="0" width="170" height="3" fill="{accent}"/>
  <text x="12" y="21" font-family="Inter Tight, Inter, sans-serif" font-size="8.5" font-weight="800" letter-spacing="0.7" fill="{accent_deep}">PORTUGAL · {region_label}</text>
  <g transform="translate(34, 30) scale(1.03)">
    <text x="-8" y="110" font-family="Inter, sans-serif" font-size="7.0" font-style="italic" fill="{RIVER}" opacity="0.72" transform="rotate(-82 -8 110)">OCEANO ATLÂNTICO</text>
    <path d="M 38,6 L 58,4 L 78,12 L 96,10 L 106,20 L 100,44 L 90,56 L 94,76 L 86,98 L 92,118 L 86,144 L 92,166 L 80,192 L 82,208 L 62,212 L 32,214 L 22,206 L 26,188 L 32,168 L 28,150 L 18,142 L 26,128 L 16,122 L 24,104 L 20,86 L 28,62 L 32,36 Z"
          fill="{PAPER}" stroke="#8C7E70" stroke-width="1.35" stroke-linejoin="round"/>
    <path d="M 30,136 L 88,126 L 86,144 L 92,166 L 80,192 L 32,188 L 32,168 L 28,150 Z" fill="#8A651A" opacity="{al_op}"/>
    <text x="58" y="164" font-family="Inter Tight, sans-serif" font-size="7.4" font-weight="700" fill="{PAPER if region_key=='alentejo' else '#6B5218'}" text-anchor="middle">Alentejo</text>
    <path d="M 22,127 L 37,128 L 35,142 L 20,141 Z" fill="#1A6466" opacity="{st_op}"/>
    <text x="51" y="138" font-family="Inter Tight, sans-serif" font-size="6.7" font-weight="700" fill="#175456">Setúbal</text>
    <path d="M 48,30 L 97,27 L 94,45 L 48,46 Z" fill="#7E1F2E" opacity="{dr_op}"/>
    <path d="M 30,42 C 45,40 62,36 78,37 C 88,37 97,33 102,30" fill="none" stroke="{RIVER}" stroke-width="1.5"/>
    <circle cx="{px}" cy="{py}" r="4.0" fill="{GOLD}" stroke="{PAPER}" stroke-width="1.3"/>
    <circle cx="26" cy="43" r="2.1" fill="{INK}"/>
    <text x="22" y="45" font-family="Inter, sans-serif" font-size="7.1" font-weight="600" fill="{INK}" text-anchor="end">Porto</text>
    <circle cx="22" cy="126" r="2.1" fill="{INK}"/>
    <text x="18" y="128" font-family="Inter, sans-serif" font-size="7.1" font-weight="600" fill="{INK}" text-anchor="end">Lisboa</text>
    <text x="73" y="20" font-family="Inter Tight, sans-serif" font-size="7.8" font-weight="800" fill="#5E1420" text-anchor="middle">DOURO</text>
  </g>"""


def make_douro_locator(filename, estate_name, subzone, estate_x, estate_y, sub_highlight,
                       transect_title, transect_pts, transect_labels, climate_badge):
    """680x264 Mapa localizador do vale do Douro + perfil altitudinal."""
    accent, accent_deep, accent_soft, accent_tint = THEMES['douro']
    inset_pin = (70, 37) if sub_highlight == 'cima' else (88, 34)
    c_bc = "#EBE3D5"
    c_cc = accent_tint if sub_highlight == 'cima' else "#EFE8D9"
    c_ds = accent_tint if sub_highlight == 'superior' else "#EFE8D9"

    # Polígono do perfil e marcadores em (180, 174, 500, 90)
    poly_pts = " ".join(f"{x},{y}" for x, y in transect_pts)
    tx_marks = []
    for mx, my, mlbl, msub in transect_labels:
        tx_marks.append(f'<circle cx="{mx}" cy="{my}" r="3.6" fill="{accent}" stroke="{PAPER}" stroke-width="1.3"/>')
        tx_marks.append(f'<text x="{mx}" y="{my-11}" font-family="Inter Tight, sans-serif" font-size="7.6" font-weight="800" fill="{accent_deep}" text-anchor="middle">{mlbl}</text>')
        tx_marks.append(f'<text x="{mx}" y="{my-3}" font-family="Inter, sans-serif" font-size="6.8" fill="{INK2}" text-anchor="middle">{msub}</text>')

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 264" width="100%">
  <defs>
    <linearGradient id="rivG" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#305A75"/><stop offset="100%" stop-color="#4A7A99"/>
    </linearGradient>
    <clipPath id="mBox"><rect x="180" y="0" width="500" height="168"/></clipPath>
  </defs>
  {_portugal_inset('douro', inset_pin, 'DOURO DOC', accent, accent_deep)}
  <line x1="140" y1="60" x2="180" y2="38" stroke="{accent}" stroke-width="0.9" stroke-dasharray="3 2.5"/>
  <line x1="140" y1="84" x2="180" y2="140" stroke="{accent}" stroke-width="0.9" stroke-dasharray="3 2.5"/>

  <rect x="180" y="0" width="500" height="168" fill="#F6F1E7"/>
  <g clip-path="url(#mBox)">
    <rect x="180" y="0" width="118" height="168" fill="{c_bc}" opacity="0.62"/>
    <rect x="298" y="0" width="194" height="168" fill="{c_cc}" opacity="0.92"/>
    <rect x="492" y="0" width="188" height="168" fill="{c_ds}" opacity="0.92"/>
    <rect x="180" y="0" width="500" height="3" fill="{accent}"/>
    <line x1="298" y1="3" x2="298" y2="168" stroke="{accent_soft}" stroke-width="0.9" stroke-dasharray="4 3"/>
    <line x1="492" y1="3" x2="492" y2="168" stroke="{accent_soft}" stroke-width="0.9" stroke-dasharray="4 3"/>

    <!-- Afluentes: Corgo, Pinhão, Tua, Côa -->
    <path d="M 284,3 C 286,42 292,70 296,104" fill="none" stroke="{RIVER}" stroke-width="1.2" opacity="0.6"/>
    <path d="M 432,3 C 429,38 426,68 424,95" fill="none" stroke="{RIVER}" stroke-width="1.2" opacity="0.6"/>
    <path d="M 492,3 C 494,42 490,72 490,101" fill="none" stroke="{RIVER}" stroke-width="1.5" opacity="0.72"/>
    <path d="M 604,168 C 600,142 598,118 601,94" fill="none" stroke="{RIVER}" stroke-width="1.6" opacity="0.72"/>

    <!-- Rio Douro principal -->
    <path d="M 178,114 C 225,120 264,110 298,104 C 338,97 362,114 394,106 C 420,100 434,92 460,95 C 484,99 500,108 524,100 C 556,90 584,99 612,94 C 642,88 662,82 682,78"
          fill="none" stroke="{RIVER_SOFT}" stroke-width="10" stroke-linecap="round"/>
    <path d="M 178,114 C 225,120 264,110 298,104 C 338,97 362,114 394,106 C 420,100 434,92 460,95 C 484,99 500,108 524,100 C 556,90 584,99 612,94 C 642,88 662,82 682,78"
          fill="none" stroke="url(#rivG)" stroke-width="4.2" stroke-linecap="round"/>

    <text x="239" y="21" font-family="Inter Tight, sans-serif" font-size="8.2" font-weight="800" letter-spacing="0.7" fill="{INK2}" text-anchor="middle">BAIXO CORGO</text>
    <text x="239" y="31" font-family="Inter, sans-serif" font-size="6.9" fill="{INK3}" text-anchor="middle">~900 mm chuva</text>
    <text x="395" y="21" font-family="Inter Tight, sans-serif" font-size="8.4" font-weight="800" letter-spacing="0.7" fill="{accent_deep if sub_highlight=='cima' else INK2}" text-anchor="middle">CIMA CORGO</text>
    <text x="395" y="31" font-family="Inter, sans-serif" font-size="6.9" fill="{INK3}" text-anchor="middle">~650 mm · Xisto íngreme</text>
    <text x="586" y="21" font-family="Inter Tight, sans-serif" font-size="8.4" font-weight="800" letter-spacing="0.7" fill="{accent_deep if sub_highlight=='superior' else INK2}" text-anchor="middle">DOURO SUPERIOR</text>
    <text x="586" y="31" font-family="Inter, sans-serif" font-size="6.9" fill="{INK3}" text-anchor="middle">&lt;450 mm · Sol extremo</text>

    <!-- Cidades de referência -->
    <circle cx="296" cy="104" r="2.6" fill="{INK}"/><text x="292" y="121" font-family="Inter, sans-serif" font-size="7.1" font-weight="600" fill="{INK2}" text-anchor="middle">Régua</text>
    <circle cx="424" cy="95" r="2.6" fill="{INK}"/><text x="424" y="114" font-family="Inter, sans-serif" font-size="7.1" font-weight="600" fill="{INK2}" text-anchor="middle">Pinhão</text>
    <circle cx="490" cy="101" r="2.4" fill="{INK}"/><text x="490" y="118" font-family="Inter, sans-serif" font-size="6.8" fill="{INK3}" text-anchor="middle">Tua</text>
    <text x="612" y="156" font-family="Inter, sans-serif" font-size="6.8" font-style="italic" fill="{RIVER}">Rio Côa</text>
    <text x="668" y="120" font-family="Inter Tight, sans-serif" font-size="7.2" font-weight="700" fill="{INK3}" text-anchor="end">ESPANHA →</text>

    <!-- Marcador da propriedade -->
    <circle cx="{estate_x}" cy="{estate_y}" r="11" fill="{accent}" opacity="0.20"/>
    <circle cx="{estate_x}" cy="{estate_y}" r="5.5" fill="{accent}" stroke="{PAPER}" stroke-width="1.8"/>
    <rect x="{min(max(estate_x-78, 188), 516)}" y="{estate_y-37 if estate_y>72 else estate_y+12}" width="156" height="26" fill="{SLATE}"/>
    <text x="{min(max(estate_x-78, 188), 516)+78}" y="{(estate_y-25) if estate_y>72 else (estate_y+24)}" font-family="Inter Tight, sans-serif" font-size="8.0" font-weight="800" fill="{PAPER}" text-anchor="middle">{estate_name}</text>
    <text x="{min(max(estate_x-78, 188), 516)+78}" y="{(estate_y-16) if estate_y>72 else (estate_y+33)}" font-family="JetBrains Mono, monospace" font-size="6.4" fill="#E3C787" text-anchor="middle">{subzone}</text>

    <!-- Selo climático -->
    <rect x="188" y="143" width="212" height="17" fill="{PAPER}" opacity="0.92"/>
    <text x="194" y="154" font-family="JetBrains Mono, monospace" font-size="6.8" font-weight="700" fill="{accent_deep}">{climate_badge}</text>
  </g>

  <!-- PAINEL INFERIOR DIREITO: Perfil altitudinal e geológico -->
  <rect x="180" y="174" width="500" height="90" fill="{CREAM}"/>
  <rect x="180" y="174" width="500" height="2" fill="{accent}"/>
  <text x="190" y="188" font-family="Inter Tight, sans-serif" font-size="8.0" font-weight="800" letter-spacing="0.7" fill="{accent_deep}">{transect_title}</text>
  <polygon points="186,256 {poly_pts} 674,256" fill="#DDD2BF" stroke="{INK2}" stroke-width="1.2"/>
  {"".join(tx_marks)}
  <line x1="186" y1="256" x2="674" y2="256" stroke="{INK3}" stroke-width="0.9"/>
</svg>"""
    write_svg(filename, svg)


def make_alentejo_locator(filename, estate_name, subzone, estate_xy, transect_title, transect_pts, transect_labels, climate_badge):
    """680x264 Mapa localizador das 8 sub-regiões do Alentejo + perfil de colinas."""
    accent, accent_deep, accent_soft, accent_tint = THEMES['alentejo']
    ex, ey = estate_xy
    inset_pin = (62, 158)
    poly_pts = " ".join(f"{x},{y}" for x, y in transect_pts)
    tx_marks = []
    for mx, my, mlbl, msub in transect_labels:
        tx_marks.append(f'<circle cx="{mx}" cy="{my}" r="3.6" fill="{accent}" stroke="{PAPER}" stroke-width="1.3"/>')
        tx_marks.append(f'<text x="{mx}" y="{my-11}" font-family="Inter Tight, sans-serif" font-size="7.6" font-weight="800" fill="{accent_deep}" text-anchor="middle">{mlbl}</text>')
        tx_marks.append(f'<text x="{mx}" y="{my-3}" font-family="Inter, sans-serif" font-size="6.8" fill="{INK2}" text-anchor="middle">{msub}</text>')

    # 8 sub-regiões DOC em (180, 0, 500, 168)
    subs = [
        ('PORTALEGRE', 478, 30, 'Granito 500–700 m'),
        ('BORBA', 506, 67, 'Mármore Branco'),
        ('REDONDO', 442, 85, "Serra d'Ossa"),
        ('ÉVORA', 352, 82, 'Planície Granítica'),
        ('REGUENGOS', 488, 114, 'Sol do Alqueva'),
        ('VIDIGUEIRA', 376, 126, 'Escarpa Fresca'),
        ('GRANJA-AMARELEJA', 592, 126, 'Calor Extremo'),
        ('MOURA / BEJA', 462, 146, 'Xisto-Argila'),
    ]
    box_x = min(max(ex - 78, 190), 516)
    box_y = ey - 37 if ey > 68 else ey + 13
    sub_svg = []
    for sname, sx, sy, ssub in subs:
        # Avoid visual collision with the active estate pin or dark callout badge
        if (abs(sx - ex) < 18 and abs(sy - ey) < 18) or (box_x - 24 <= sx <= box_x + 180 and box_y - 10 <= sy <= box_y + 36):
            continue
        sub_svg.append(f'<circle cx="{sx}" cy="{sy}" r="2.2" fill="{INK3}"/>')
        sub_svg.append(f'<text x="{sx}" y="{sy-5}" font-family="Inter Tight, sans-serif" font-size="6.9" font-weight="700" fill="{INK2}" text-anchor="middle">{sname}</text>')
        sub_svg.append(f'<text x="{sx}" y="{sy+9}" font-family="Inter, sans-serif" font-size="6.1" fill="{INK3}" text-anchor="middle">{ssub}</text>')

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 264" width="100%">
  {_portugal_inset('alentejo', inset_pin, 'ALENTEJO DOC', accent, accent_deep)}
  <line x1="126" y1="168" x2="180" y2="54" stroke="{accent}" stroke-width="0.9" stroke-dasharray="3 2.5"/>
  <line x1="126" y1="210" x2="180" y2="152" stroke="{accent}" stroke-width="0.9" stroke-dasharray="3 2.5"/>

  <rect x="180" y="0" width="500" height="168" fill="#F5EFE2"/>
  <rect x="180" y="0" width="500" height="3" fill="{accent}"/>
  <!-- Planalto ondulado do Alentejo -->
  <path d="M 225,18 L 598,12 L 642,76 L 628,154 L 250,158 L 210,112 Z" fill="{accent_tint}" stroke="#C8B692" stroke-width="1.2"/>
  <!-- Rio Guadiana e Lago do Alqueva a leste -->
  <path d="M 572,18 C 562,62 548,96 544,158" fill="none" stroke="{RIVER_SOFT}" stroke-width="7"/>
  <path d="M 572,18 C 562,62 548,96 544,158" fill="none" stroke="{RIVER}" stroke-width="2.1"/>
  <text x="556" y="74" font-family="Inter, sans-serif" font-size="6.5" font-style="italic" fill="{RIVER}" transform="rotate(-78 556 74)">Guadiana / Alqueva</text>
  <text x="192" y="21" font-family="Inter Tight, sans-serif" font-size="8.4" font-weight="800" letter-spacing="0.8" fill="{accent_deep}">ALENTEJO · OITO SUB-REGIÕES DOC</text>
  <text x="668" y="21" font-family="Inter Tight, sans-serif" font-size="7.2" font-weight="700" fill="{INK3}" text-anchor="end">ESPANHA →</text>
  <text x="192" y="88" font-family="Inter, sans-serif" font-size="6.8" font-style="italic" fill="{RIVER}">← Atlântico (70 km)</text>

  {"".join(sub_svg)}

  <!-- Marcador da propriedade -->
  <circle cx="{ex}" cy="{ey}" r="11" fill="{accent}" opacity="0.24"/>
  <circle cx="{ex}" cy="{ey}" r="5.5" fill="{accent}" stroke="{PAPER}" stroke-width="1.8"/>
  <rect x="{box_x}" y="{box_y}" width="156" height="26" fill="{SLATE}"/>
  <text x="{box_x+78}" y="{box_y+12}" font-family="Inter Tight, sans-serif" font-size="8.0" font-weight="800" fill="{PAPER}" text-anchor="middle">{estate_name}</text>
  <text x="{box_x+78}" y="{box_y+21}" font-family="JetBrains Mono, monospace" font-size="6.4" fill="#E3C787" text-anchor="middle">{subzone}</text>

  <rect x="188" y="143" width="234" height="17" fill="{PAPER}" opacity="0.92"/>
  <text x="194" y="154" font-family="JetBrains Mono, monospace" font-size="6.8" font-weight="700" fill="{accent_deep}">{climate_badge}</text>

  <!-- Perfil altitudinal -->
  <rect x="180" y="174" width="500" height="90" fill="{CREAM}"/>
  <rect x="180" y="174" width="500" height="2" fill="{accent}"/>
  <text x="190" y="188" font-family="Inter Tight, sans-serif" font-size="8.0" font-weight="800" letter-spacing="0.7" fill="{accent_deep}">{transect_title}</text>
  <polygon points="186,256 {poly_pts} 674,256" fill="#DDD2BF" stroke="{INK2}" stroke-width="1.2"/>
  {"".join(tx_marks)}
  <line x1="186" y1="256" x2="674" y2="256" stroke="{INK3}" stroke-width="0.9"/>
</svg>"""
    write_svg(filename, svg)


def make_setubal_locator(filename, estate_name, subzone, estate_xy, transect_title, transect_pts, transect_labels, climate_badge):
    """680x264 Mapa localizador da Península de Setúbal + perfil calcário/areia."""
    accent, accent_deep, accent_soft, accent_tint = THEMES['setubal']
    ex, ey = estate_xy
    inset_pin = (29, 134)
    poly_pts = " ".join(f"{x},{y}" for x, y in transect_pts)
    tx_marks = []
    for mx, my, mlbl, msub in transect_labels:
        tx_marks.append(f'<circle cx="{mx}" cy="{my}" r="3.6" fill="{accent}" stroke="{PAPER}" stroke-width="1.3"/>')
        tx_marks.append(f'<text x="{mx}" y="{my-11}" font-family="Inter Tight, sans-serif" font-size="7.6" font-weight="800" fill="{accent_deep}" text-anchor="middle">{mlbl}</text>')
        tx_marks.append(f'<text x="{mx}" y="{my-3}" font-family="Inter, sans-serif" font-size="6.8" fill="{INK2}" text-anchor="middle">{msub}</text>')

    box_x = min(max(ex - 78, 190), 516)
    box_y = ey - 37 if ey > 68 else ey + 13
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 264" width="100%">
  {_portugal_inset('setubal', inset_pin, 'SETÚBAL', accent, accent_deep)}
  <line x1="72" y1="164" x2="180" y2="48" stroke="{accent}" stroke-width="0.9" stroke-dasharray="3 2.5"/>
  <line x1="72" y1="178" x2="180" y2="148" stroke="{accent}" stroke-width="0.9" stroke-dasharray="3 2.5"/>

  <!-- Fundo oceânico -->
  <rect x="180" y="0" width="500" height="168" fill="#DCE9EE"/>
  <rect x="180" y="0" width="500" height="3" fill="{accent}"/>
  <!-- Margem norte de Lisboa -->
  <path d="M 180,3 L 480,3 L 440,34 L 245,36 L 180,46 Z" fill="#EAE3D6" stroke="#B6AC9D" stroke-width="1"/>
  <text x="300" y="23" font-family="Inter Tight, sans-serif" font-size="7.6" font-weight="800" fill="{INK2}">LISBOA · ESTUÁRIO DO TEJO</text>
  <!-- Península de Setúbal -->
  <path d="M 272,56 L 668,26 L 668,156 L 458,156 L 436,118 L 258,118 Z" fill="{accent_tint}" stroke="{accent_soft}" stroke-width="1.4"/>
  <!-- Serra da Arrábida -->
  <path d="M 276,108 Q 332,88 408,104 Q 340,118 276,108 Z" fill="#C7B99E" stroke="#8F7F66" stroke-width="1"/>
  <text x="342" y="109" font-family="Inter Tight, sans-serif" font-size="7.0" font-weight="800" fill="#4A3F32" text-anchor="middle">SERRA DA ARRÁBIDA (501 m)</text>
  <!-- Planície Arenosa de Fernando Pó -->
  <ellipse cx="566" cy="84" rx="76" ry="38" fill="#EFE4C8" opacity="0.72" stroke="#C5B084" stroke-width="1" stroke-dasharray="3 2"/>
  <text x="566" y="75" font-family="Inter Tight, sans-serif" font-size="7.3" font-weight="800" fill="#6E521C" text-anchor="middle">FERNANDO PÓ</text>
  <text x="566" y="86" font-family="Inter, sans-serif" font-size="6.4" fill="{INK2}" text-anchor="middle">Areias do Plioceno</text>

  <text x="218" y="90" font-family="Inter, sans-serif" font-size="7.2" font-style="italic" fill="{RIVER}" text-anchor="middle">OCEANO</text>
  <text x="218" y="100" font-family="Inter, sans-serif" font-size="7.2" font-style="italic" fill="{RIVER}" text-anchor="middle">ATLÂNTICO</text>
  <text x="366" y="146" font-family="Inter, sans-serif" font-size="7.0" font-style="italic" fill="{RIVER}" text-anchor="middle">Estuário e Baía do Sado</text>

  <!-- Cidades -->
  <circle cx="348" cy="82" r="2.4" fill="{INK}"/><text x="348" y="75" font-family="Inter, sans-serif" font-size="6.9" font-weight="700" fill="{INK}" text-anchor="middle">Azeitão</text>
  <circle cx="446" cy="78" r="2.4" fill="{INK}"/><text x="446" y="71" font-family="Inter, sans-serif" font-size="6.9" font-weight="700" fill="{INK}" text-anchor="middle">Palmela</text>
  <circle cx="426" cy="116" r="2.4" fill="{INK}"/><text x="415" y="129" font-family="Inter, sans-serif" font-size="6.8" fill="{INK2}" text-anchor="middle">Setúbal</text>

  <!-- Marcador da propriedade -->
  <circle cx="{ex}" cy="{ey}" r="11" fill="{accent}" opacity="0.24"/>
  <circle cx="{ex}" cy="{ey}" r="5.5" fill="{accent}" stroke="{PAPER}" stroke-width="1.8"/>
  <rect x="{box_x}" y="{box_y}" width="156" height="26" fill="{SLATE}"/>
  <text x="{box_x+78}" y="{box_y+12}" font-family="Inter Tight, sans-serif" font-size="8.0" font-weight="800" fill="{PAPER}" text-anchor="middle">{estate_name}</text>
  <text x="{box_x+78}" y="{box_y+21}" font-family="JetBrains Mono, monospace" font-size="6.4" fill="#9FD6D7" text-anchor="middle">{subzone}</text>

  <rect x="188" y="143" width="234" height="17" fill="{PAPER}" opacity="0.92"/>
  <text x="194" y="154" font-family="JetBrains Mono, monospace" font-size="6.8" font-weight="700" fill="{accent_deep}">{climate_badge}</text>

  <!-- Perfil altitudinal -->
  <rect x="180" y="174" width="500" height="90" fill="{CREAM}"/>
  <rect x="180" y="174" width="500" height="2" fill="{accent}"/>
  <text x="190" y="188" font-family="Inter Tight, sans-serif" font-size="8.0" font-weight="800" letter-spacing="0.7" fill="{accent_deep}">{transect_title}</text>
  <polygon points="186,256 {poly_pts} 674,256" fill="#DDD2BF" stroke="{INK2}" stroke-width="1.2"/>
  {"".join(tx_marks)}
  <line x1="186" y1="256" x2="674" y2="256" stroke="{INK3}" stroke-width="0.9"/>
</svg>"""
    write_svg(filename, svg)


def make_blend_panel(filename, theme_key, title, subtitle, slices, badge_text, note_lines):
    """570x188 Composição do corte e função de cada casta."""
    accent, accent_deep, accent_soft, accent_tint = THEMES[theme_key]
    total = sum(s[1] for s in slices)
    bx = 14.0
    bw_tot = 542.0
    bar_svg = []
    leg_svg = []
    for i, (gname, pct, col, role) in enumerate(slices):
        w = bw_tot * (pct / total)
        bar_svg.append(f'<rect x="{bx:.1f}" y="46" width="{w:.1f}" height="26" fill="{col}" stroke="{CREAM}" stroke-width="1.2"/>')
        if w >= 52:
            bar_svg.append(f'<text x="{bx + w/2:.1f}" y="62.5" font-family="Inter Tight, sans-serif" font-size="8.3" font-weight="800" fill="{PAPER}" text-anchor="middle">{pct}%</text>')
        bx += w
        col_i = i % 2
        row_i = i // 2
        lx = 14 + col_i * 276
        ly = 86 + row_i * 23
        leg_svg.append(f'<rect x="{lx}" y="{ly}" width="11" height="11" fill="{col}"/>')
        leg_svg.append(f'<text x="{lx+16}" y="{ly+9}" font-family="Inter, sans-serif" font-size="8.2" font-weight="700" fill="{INK}">{gname} ({pct}%)</text>')
        leg_svg.append(f'<text x="{lx+264}" y="{ly+9}" font-family="Inter, sans-serif" font-size="7.3" fill="{INK2}" text-anchor="end">{role}</text>')

    notes = []
    for idx, line in enumerate(note_lines[:2]):
        notes.append(f'<text x="14" y="{144 + idx*11}" font-family="Inter, sans-serif" font-size="7.4" fill="{INK2}">{line}</text>')

    is_paradox = "PARADOX" in badge_text.upper() or "PARADOXO" in badge_text.upper() or "10%" in badge_text
    b_bg = "#F7EBD8" if is_paradox else "#E8F1EC"
    b_bar = "#A96118" if is_paradox else FOREST

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 570 188" width="100%">
  <rect x="0" y="0" width="570" height="188" fill="{CREAM}"/>
  <rect x="0" y="0" width="570" height="3" fill="{accent}"/>
  <text x="14" y="20" font-family="Inter Tight, sans-serif" font-size="9.0" font-weight="800" letter-spacing="0.8" fill="{accent_deep}">{title}</text>
  <text x="14" y="33" font-family="Inter, sans-serif" font-size="7.6" fill="{INK2}">{subtitle}</text>
  {"".join(bar_svg)}
  {"".join(leg_svg)}
  {"".join(notes)}
  <rect x="14" y="162" width="542" height="19" fill="{b_bg}"/>
  <rect x="14" y="162" width="4" height="19" fill="{b_bar}"/>
  <text x="285" y="174.5" font-family="Inter Tight, sans-serif" font-size="7.7" font-weight="800" letter-spacing="0.55" fill="{b_bar}" text-anchor="middle">{badge_text}</text>
</svg>"""
    write_svg(filename, svg)


def make_sensory_profile(filename, theme_key, metrics, primary_txt, secondary_txt, tertiary_txt,
                         sec_head="SECUNDÁRIOS · ESTÁGIO EM CARVALHO FRANCÊS", tert_head="TERCIÁRIOS · 8+ ANOS EM GARRAFA"):
    """570x154 Perfil sensorial (5 barras) + três camadas aromáticas."""
    accent, accent_deep, accent_soft, accent_tint = THEMES[theme_key]
    bars = []
    y0 = 30
    for i, (label, val, note) in enumerate(metrics):
        y = y0 + i * 25.5
        bars.append(f'<text x="0" y="{y}" font-family="Inter, sans-serif" font-size="8.4" font-weight="700" fill="{INK}">{label}</text>')
        bars.append(f'<text x="268" y="{y}" font-family="Inter, sans-serif" font-size="7.3" fill="{INK3}" text-anchor="end">{note}</text>')
        for k in range(10):
            bx = k * 27.1
            fill = accent if (k + 1) <= round(val) else "#E6DFD3"
            bars.append(f'<rect x="{bx:.1f}" y="{y+5}" width="24.2" height="6.2" fill="{fill}"/>')

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 570 154" width="100%">
  <line x1="0" y1="0.8" x2="268" y2="0.8" stroke="{accent}" stroke-width="1.6"/>
  <line x1="292" y1="0.8" x2="570" y2="0.8" stroke="{accent}" stroke-width="1.6"/>
  <text x="0" y="14" font-family="Inter Tight, sans-serif" font-size="8.8" font-weight="800" letter-spacing="0.9" fill="{accent_deep}">PERFIL SENSORIAL</text>
  {"".join(bars)}
  <text x="292" y="14" font-family="Inter Tight, sans-serif" font-size="8.8" font-weight="800" letter-spacing="0.85" fill="{accent_deep}">CAMADAS AROMÁTICAS · JOVEM A MADURO</text>

  <rect x="292" y="23" width="278" height="39" fill="{accent_tint}"/>
  <rect x="292" y="23" width="4" height="39" fill="{accent}"/>
  <text x="304" y="35.5" font-family="Inter Tight, sans-serif" font-size="7.5" font-weight="800" letter-spacing="0.55" fill="{accent_deep}">PRIMÁRIOS · VINHEDO E FRUTA</text>
  <text x="304" y="47" font-family="Inter, sans-serif" font-size="7.7" fill="{INK}">{primary_txt[0]}</text>
  <text x="304" y="56.5" font-family="Inter, sans-serif" font-size="7.7" fill="{INK}">{primary_txt[1]}</text>

  <rect x="292" y="68" width="278" height="39" fill="{GOLD_TINT}"/>
  <rect x="292" y="68" width="4" height="39" fill="{GOLD}"/>
  <text x="304" y="80.5" font-family="Inter Tight, sans-serif" font-size="7.5" font-weight="800" letter-spacing="0.55" fill="#755114">{sec_head}</text>
  <text x="304" y="92" font-family="Inter, sans-serif" font-size="7.7" fill="{INK}">{secondary_txt[0]}</text>
  <text x="304" y="101.5" font-family="Inter, sans-serif" font-size="7.7" fill="{INK}">{secondary_txt[1]}</text>

  <rect x="292" y="113" width="278" height="39" fill="#ECE9EF"/>
  <rect x="292" y="113" width="4" height="39" fill="{SLATE}"/>
  <text x="304" y="125.5" font-family="Inter Tight, sans-serif" font-size="7.5" font-weight="800" letter-spacing="0.55" fill="{SLATE}">{tert_head}</text>
  <text x="304" y="137" font-family="Inter, sans-serif" font-size="7.7" fill="{INK}">{tertiary_txt[0]}</text>
  <text x="304" y="146.5" font-family="Inter, sans-serif" font-size="7.7" fill="{INK}">{tertiary_txt[1]}</text>
</svg>"""
    write_svg(filename, svg)


def make_evolution_curve(filename, theme_key, max_yr, release_yr, peak_lo, peak_hi,
                         peak_note, decant_note, mature_note):
    """570x158 Curva de evolução na adega (Reservas 14–18 anos ou Ícones 30–40 anos)."""
    accent, accent_deep, accent_soft, accent_tint = THEMES[theme_key]
    def px(yr):
        return 30 + (yr / float(max_yr)) * 518

    mid_peak = (peak_lo + peak_hi) / 2.0
    pts = [
        (0, 128),
        (release_yr * 0.6, 122),
        (release_yr, 111),
        (release_yr + (peak_lo - release_yr) * 0.55, 86),
        (peak_lo, 60),
        (mid_peak, 49),
        (peak_hi, 55),
        (peak_hi + (max_yr - peak_hi) * 0.5, 65),
        (max_yr, 76),
    ]
    path_d = f"M {px(pts[0][0]):.1f},{pts[0][1]}"
    for i in range(1, len(pts)):
        x0, y0 = px(pts[i - 1][0]), pts[i - 1][1]
        x1, y1 = px(pts[i][0]), pts[i][1]
        mx = (x0 + x1) / 2.0
        path_d += f" C {mx:.1f},{y0} {mx:.1f},{y1} {x1:.1f},{y1}"
    area_d = path_d + f" L {px(max_yr):.1f},132 L {px(0):.1f},132 Z"

    step = 2 if max_yr <= 18 else 5
    ticks = []
    for yr in range(0, max_yr + 1, step):
        x = px(yr)
        lbl = "Safra" if yr == 0 else f"+{yr} anos"
        ticks.append(f'<line x1="{x:.1f}" y1="132" x2="{x:.1f}" y2="137" stroke="{INK3}" stroke-width="1"/>')
        ticks.append(f'<text x="{x:.1f}" y="148" font-family="JetBrains Mono, monospace" font-size="7.0" fill="{INK2}" text-anchor="middle">{lbl}</text>')

    rel_str = f"{int(release_yr)}" if release_yr == int(release_yr) else f"{release_yr:.1f}".replace(".", ",")
    grad_id = f"cg_{filename.replace('-', '_').replace('.', '_')}"
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 570 158" width="100%">
  <defs>
    <linearGradient id="{grad_id}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.03"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="570" height="158" fill="{CREAM}"/>
  <rect x="0" y="0" width="570" height="2.6" fill="{accent}"/>
  <text x="14" y="17" font-family="Inter Tight, sans-serif" font-size="8.5" font-weight="800" letter-spacing="0.75" fill="{accent_deep}">CURVA DE EVOLUÇÃO NA ADEGA E DECANTAÇÃO (ANOS APÓS A SAFRA)</text>

  <rect x="{px(0):.1f}" y="25" width="{px(release_yr)-px(0):.1f}" height="107" fill="#E8E1D5" opacity="0.72"/>
  <rect x="{px(release_yr):.1f}" y="25" width="{px(peak_lo)-px(release_yr):.1f}" height="107" fill="#F2E7E5" opacity="0.62"/>
  <rect x="{px(peak_lo):.1f}" y="25" width="{px(peak_hi)-px(peak_lo):.1f}" height="107" fill="{accent_tint}" opacity="0.96"/>
  <rect x="{px(peak_hi):.1f}" y="25" width="{px(max_yr)-px(peak_hi):.1f}" height="107" fill="{GOLD_TINT}" opacity="0.78"/>

  <text x="{px(release_yr/2):.1f}" y="36" font-family="Inter Tight, sans-serif" font-size="6.7" font-weight="800" fill="{INK3}" text-anchor="middle">ADEGA</text>
  <text x="{px((release_yr+peak_lo)/2):.1f}" y="36" font-family="Inter Tight, sans-serif" font-size="6.6" font-weight="800" fill="{accent}" text-anchor="middle">JUVENTUDE</text>
  <text x="{px(mid_peak):.1f}" y="36" font-family="Inter Tight, sans-serif" font-size="7.3" font-weight="800" fill="{accent_deep}" text-anchor="middle">★ JANELA DE AUGE E HARMONIA</text>
  <text x="{px((peak_hi+max_yr)/2):.1f}" y="36" font-family="Inter Tight, sans-serif" font-size="6.8" font-weight="800" fill="#755114" text-anchor="middle">MATURIDADE</text>

  <line x1="30" y1="132" x2="548" y2="132" stroke="{INK2}" stroke-width="1"/>
  {"".join(ticks)}

  <path d="{area_d}" fill="url(#{grad_id})"/>
  <path d="{path_d}" fill="none" stroke="{accent}" stroke-width="2.6" stroke-linecap="round"/>

  <circle cx="{px(release_yr):.1f}" cy="111" r="3.4" fill="{SLATE}" stroke="{PAPER}" stroke-width="1.3"/>
  <text x="{px(release_yr)+6:.1f}" y="117" font-family="Inter, sans-serif" font-size="6.8" font-weight="700" fill="{SLATE}">Lançamento (~{rel_str} anos)</text>

  <circle cx="{px((release_yr+peak_lo)/2):.1f}" cy="84" r="3.1" fill="{accent}" stroke="{PAPER}" stroke-width="1.2"/>
  <text x="{px((release_yr+peak_lo)/2):.1f}" y="100" font-family="Inter, sans-serif" font-size="6.8" font-weight="600" fill="{accent_deep}" text-anchor="middle">{decant_note}</text>

  <circle cx="{px(mid_peak):.1f}" cy="49.5" r="4.1" fill="{GOLD}" stroke="{accent_deep}" stroke-width="1.6"/>
  <text x="{px(mid_peak):.1f}" y="68" font-family="Inter, sans-serif" font-size="7.1" font-weight="700" fill="{accent_deep}" text-anchor="middle">{peak_note}</text>

  <circle cx="{px((peak_hi+max_yr)/2):.1f}" cy="65" r="3.1" fill="#755114" stroke="{PAPER}" stroke-width="1.2"/>
  <text x="{px((peak_hi+max_yr)/2):.1f}" y="84" font-family="Inter, sans-serif" font-size="6.8" font-weight="600" fill="#755114" text-anchor="middle">{mature_note}</text>
</svg>"""
    write_svg(filename, svg)
