#!/usr/bin/env python3
"""Gera SVGs vetoriais da Parte 1 (Portugal: Nação Atlântico-Mediterrânea do Vinho) em pt-BR.
Destaque Parte 1: Azul Azulejo #1D4B7A. Estilo gráfico editorial V2, sem margem externa morta.
"""
import os

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "assets", "diagrams-pt-br"))
os.makedirs(OUT, exist_ok=True)

COBALT = "#1D4B7A"
COBALT_DEEP = "#133559"
COBALT_TINT = "#EAF0F6"
DOURO = "#7E1F2E"
ALENTEJO = "#8A651A"
SETUBAL = "#1A6466"
GOLD = "#A97C2E"
SLATE = "#1A1822"
INK = "#1C191C"
INK2 = "#4A4448"
INK3 = "#7A7276"
PAPER = "#FFFDF8"
CREAM = "#F4EFE4"
RULE = "#DAD1C3"


def write_svg(name, content):
    p = os.path.join(OUT, name)
    with open(p, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"SVG gerado: {name}")


def make_history_timeline():
    """Linha do Tempo de 4.000 Anos do Vinho Português (Cap. 1.1)."""
    events = [
        ("2000 a.C.", "Fenícios", "Vinhas: Tejo e Sado", True),
        ("Séc. II a.C.", "Lusitânia Romana", "Talhas no Alentejo", False),
        ("1143–1400", "Mosteiros", "Cister e Cartuxa", True),
        ("1386", "Tratado de Windsor", "Comércio inglês", False),
        ("1500", "Frota de Cabral", "Pêra-Manca embarca", True),
        ("1703", "Tratado de Methuen", "Expansão do Porto", False),
        ("1756", "Carta Pombalina", "1ª DOC demarcada", True),
        ("1868", "Filoxera", "Cortes pós-praga", False),
        ("1952", "Barca Velha", "Nasce o Douro seco", True),
        ("1986", "Adesão à UE", "Onda de quintas", False),
        ("2008", "Pódio Mundial", "Crasto 3º no mundo", True),
    ]
    nodes = []
    n = len(events)
    for i, (yr, title, sub, up) in enumerate(events):
        x = 34 + i * (612 / (n - 1))
        col = DOURO if yr in ("1756", "1952", "2008") else COBALT
        y_line = 74
        if up:
            nodes.append(f'<line x1="{x:.1f}" y1="{y_line}" x2="{x:.1f}" y2="46" stroke="{col}" stroke-width="1.2"/>')
            nodes.append(f'<text x="{x:.1f}" y="22" font-family="JetBrains Mono, monospace" font-size="7.2" font-weight="700" fill="{col}" text-anchor="middle">{yr}</text>')
            nodes.append(f'<text x="{x:.1f}" y="33" font-family="Inter Tight, sans-serif" font-size="7.6" font-weight="800" fill="{INK}" text-anchor="middle">{title}</text>')
            nodes.append(f'<text x="{x:.1f}" y="42.5" font-family="Inter, sans-serif" font-size="6.4" fill="{INK2}" text-anchor="middle">{sub}</text>')
        else:
            nodes.append(f'<line x1="{x:.1f}" y1="{y_line}" x2="{x:.1f}" y2="100" stroke="{col}" stroke-width="1.2"/>')
            nodes.append(f'<text x="{x:.1f}" y="112" font-family="JetBrains Mono, monospace" font-size="7.2" font-weight="700" fill="{col}" text-anchor="middle">{yr}</text>')
            nodes.append(f'<text x="{x:.1f}" y="123" font-family="Inter Tight, sans-serif" font-size="7.6" font-weight="800" fill="{INK}" text-anchor="middle">{title}</text>')
            nodes.append(f'<text x="{x:.1f}" y="132.5" font-family="Inter, sans-serif" font-size="6.4" fill="{INK2}" text-anchor="middle">{sub}</text>')
        r = 5.0 if yr in ("1756", "1952", "2008") else 3.8
        fill = GOLD if yr in ("1756", "1952", "2008") else PAPER
        nodes.append(f'<circle cx="{x:.1f}" cy="{y_line}" r="{r}" fill="{fill}" stroke="{col}" stroke-width="1.8"/>')

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 144" width="100%">
  <rect x="0" y="0" width="680" height="144" fill="{CREAM}"/>
  <rect x="0" y="0" width="680" height="2.6" fill="{COBALT}"/>
  <line x1="22" y1="74" x2="658" y2="74" stroke="{COBALT}" stroke-width="2.4"/>
  {"".join(nodes)}
</svg>
"""
    write_svg("p1-history-timeline.svg", svg)


def make_portugal_atlas():
    """Atlas Completo das 14 Regiões e 31 DOCs de Portugal (Cap. 1.2)."""
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 440" width="100%">
  <rect x="0" y="0" width="560" height="440" fill="{COBALT_TINT}"/>
  <rect x="0" y="0" width="560" height="3" fill="{COBALT}"/>

  <!-- Rótulo de fundo Oceano Atlântico e Espanha -->
  <text x="36" y="245" font-family="Literata, serif" font-size="12" font-style="italic" letter-spacing="3.5" fill="{COBALT}" opacity="0.34" transform="rotate(-84 36 245)">OCEANO ATLÂNTICO</text>
  <text x="548" y="248" text-anchor="end" font-family="Inter Tight, sans-serif" font-size="10.5" font-weight="700" letter-spacing="3" fill="{INK3}" opacity="0.38">ESPANHA</text>

  <!-- Silhueta de Portugal Continental -->
  <g transform="translate(155, 22) scale(1.75)">
    <!-- Base do território -->
    <path d="M 38,6 L 58,4 L 78,12 L 98,10 L 108,22 L 102,46 L 91,58 L 95,79 L 87,101 L 94,122 L 87,148 L 93,172 L 81,197 L 83,215 L 62,218 L 31,220 L 21,212 L 25,194 L 31,174 L 27,155 L 17,146 L 25,131 L 15,124 L 23,106 L 19,88 L 28,63 L 32,36 Z"
          fill="{PAPER}" stroke="#6B625A" stroke-width="1.0" stroke-linejoin="round"/>

    <!-- 1. Minho / Vinho Verde -->
    <path d="M 38,6 L 58,4 L 62,28 L 32,36 L 35,18 Z" fill="#89B29A" opacity="0.48"/>
    <!-- 2. Trás-os-Montes -->
    <path d="M 58,4 L 78,12 L 98,10 L 108,22 L 104,34 L 62,28 Z" fill="#C4B69B" opacity="0.45"/>
    <!-- 3. DOURO (DESTAQUE — 5 VINHOS) -->
    <path d="M 46,30 L 104,28 L 101,48 L 47,48 Z" fill="{DOURO}" opacity="0.86"/>
    <!-- 4. Távora-Varosa -->
    <path d="M 52,48 L 76,48 L 74,58 L 51,58 Z" fill="#B79D78" opacity="0.45"/>
    <!-- 5. Dão -->
    <path d="M 45,58 L 76,58 L 75,80 L 44,78 Z" fill="#9E5668" opacity="0.42"/>
    <!-- 6. Bairrada -->
    <path d="M 27,63 L 45,60 L 44,82 L 23,82 Z" fill="#5D7E9C" opacity="0.45"/>
    <!-- 7. Beira Interior -->
    <path d="M 76,50 L 94,56 L 94,95 L 74,95 L 75,70 Z" fill="#948778" opacity="0.42"/>
    <!-- 8. Lisboa -->
    <path d="M 21,95 L 36,96 L 32,126 L 15,124 Z" fill="#5B8FA8" opacity="0.46"/>
    <!-- 9. Tejo -->
    <path d="M 36,96 L 62,98 L 56,128 L 32,126 Z" fill="#C2AE7E" opacity="0.45"/>
    <!-- 10. PENÍNSULA DE SETÚBAL (DESTAQUE — 2 VINHOS) -->
    <path d="M 20,127 L 42,128 L 39,144 L 18,144 Z" fill="{SETUBAL}" opacity="0.88"/>
    <!-- 11. ALENTEJO (DESTAQUE — 5 VINHOS) -->
    <path d="M 38,125 L 92,118 L 87,148 L 93,172 L 81,197 L 28,192 L 31,174 L 27,155 L 39,144 Z" fill="{ALENTEJO}" opacity="0.72"/>
    <!-- 12. Algarve -->
    <path d="M 25,194 L 81,197 L 83,215 L 62,218 L 31,220 L 21,212 Z" fill="#D5A664" opacity="0.45"/>

    <!-- Principais rios: Douro, Tejo, Sado -->
    <path d="M 29,43 C 46,41 65,37 82,38 C 92,38 99,34 105,30" fill="none" stroke="#2D688E" stroke-width="1.4"/>
    <path d="M 19,128 C 36,124 55,112 72,102 C 82,97 89,95 94,93" fill="none" stroke="#2D688E" stroke-width="1.3"/>
    <path d="M 25,139 C 34,146 39,158 42,172" fill="none" stroke="#2D688E" stroke-width="0.9"/>

    <!-- Cidades -->
    <circle cx="29" cy="43" r="2.2" fill="{INK}"/>
    <circle cx="19" cy="127" r="2.5" fill="{INK}"/>
    <circle cx="62" cy="153" r="1.9" fill="{PAPER}" stroke="{INK}" stroke-width="0.7"/>
  </g>

  <!-- Chamadas: Esquerda (Lado Atlântico) -->
  <line x1="212" y1="54" x2="146" y2="46" stroke="{INK2}" stroke-width="0.8"/>
  <text x="142" y="45" font-family="Inter Tight, sans-serif" font-size="8.6" font-weight="800" fill="{INK}" text-anchor="end">1. MINHO (Vinho Verde)</text>
  <text x="142" y="55" font-family="Inter, sans-serif" font-size="6.8" fill="{INK2}" text-anchor="end">Granito frio e úmido · Alvarinho</text>

  <text x="196" y="100" font-family="Inter Tight, sans-serif" font-size="8.2" font-weight="800" fill="{INK}" text-anchor="end">Porto</text>

  <line x1="205" y1="150" x2="146" y2="142" stroke="{INK2}" stroke-width="0.8"/>
  <text x="142" y="141" font-family="Inter Tight, sans-serif" font-size="8.6" font-weight="800" fill="{INK}" text-anchor="end">6. BAIRRADA ★ Pt. 6</text>
  <text x="142" y="151" font-family="Inter, sans-serif" font-size="7.1" fill="{INK2}" text-anchor="end">Argilo-calcário · Baga</text>

  <line x1="196" y1="212" x2="146" y2="204" stroke="{INK2}" stroke-width="0.8"/>
  <text x="142" y="203" font-family="Inter Tight, sans-serif" font-size="8.6" font-weight="800" fill="{INK}" text-anchor="end">8. LISBOA ★ Pt. 6</text>
  <text x="142" y="213" font-family="Inter, sans-serif" font-size="7.1" fill="{INK2}" text-anchor="end">Colinas atlânticas ventosas</text>

  <text x="180" y="246" font-family="Inter Tight, sans-serif" font-size="8.2" font-weight="800" fill="{INK}" text-anchor="end">Lisboa</text>

  <!-- Região Central 3: Península de Setúbal -->
  <line x1="194" y1="262" x2="152" y2="282" stroke="{SETUBAL}" stroke-width="1.3"/>
  <rect x="12" y="268" width="142" height="44" fill="{SETUBAL}"/>
  <text x="20" y="281" font-family="Inter Tight, sans-serif" font-size="8.6" font-weight="800" fill="{PAPER}">10. PENÍNSULA DE SETÚBAL</text>
  <text x="20" y="292" font-family="Inter, sans-serif" font-size="7.0" fill="#D5ECEC">★ 2 Vinhos · Parte 5 · Calcário</text>
  <text x="20" y="302" font-family="Inter, sans-serif" font-size="7.0" fill="#D5ECEC">atlântico e areias do Plioceno</text>

  <!-- Quadros das Ilhas (Madeira e Açores) -->
  <rect x="12" y="330" width="142" height="46" fill="{PAPER}" stroke="{RULE}" stroke-width="1"/>
  <text x="20" y="343" font-family="Inter Tight, sans-serif" font-size="8" font-weight="800" fill="{COBALT_DEEP}">13. MADEIRA (Ilha Atlântica)</text>
  <text x="20" y="354" font-family="Inter, sans-serif" font-size="7" fill="{INK2}">Terraços vulcânicos de basalto;</text>
  <text x="20" y="364" font-family="Inter, sans-serif" font-size="7" fill="{INK2}">fortificados eternos ao calor.</text>

  <rect x="12" y="382" width="142" height="46" fill="{PAPER}" stroke="{RULE}" stroke-width="1"/>
  <text x="20" y="395" font-family="Inter Tight, sans-serif" font-size="8" font-weight="800" fill="{COBALT_DEEP}">14. AÇORES (Meio-Atlântico)</text>
  <text x="20" y="406" font-family="Inter, sans-serif" font-size="7" fill="{INK2}">Currais de lava (UNESCO) no Pico;</text>
  <text x="20" y="416" font-family="Inter, sans-serif" font-size="7" fill="{INK2}">brancos oceânicos cortantes.</text>

  <!-- Chamadas: Direita (Interior) -->
  <line x1="322" y1="50" x2="386" y2="38" stroke="{INK2}" stroke-width="0.8"/>
  <text x="392" y="38" font-family="Inter Tight, sans-serif" font-size="8.4" font-weight="800" fill="{INK}">2. TRÁS-OS-MONTES</text>
  <text x="392" y="48" font-family="Inter, sans-serif" font-size="7.1" fill="{INK2}">Planalto continental remoto</text>

  <!-- Região Central 1: DOURO -->
  <line x1="330" y1="86" x2="386" y2="86" stroke="{DOURO}" stroke-width="1.4"/>
  <rect x="386" y="64" width="162" height="48" fill="{DOURO}"/>
  <text x="395" y="78" font-family="Inter Tight, sans-serif" font-size="9" font-weight="800" fill="{PAPER}">3. DOURO E PORTO DOC</text>
  <text x="395" y="90" font-family="Inter, sans-serif" font-size="7.2" fill="#F2DCE0">★ 5 Vinhos na Parte 3 · Carta 1756</text>
  <text x="395" y="101" font-family="Inter, sans-serif" font-size="7.2" fill="#F2DCE0">Socalcos de xisto · Vinhas velhas</text>

  <line x1="274" y1="142" x2="386" y2="136" stroke="{INK2}" stroke-width="0.8"/>
  <text x="392" y="136" font-family="Inter Tight, sans-serif" font-size="8.2" font-weight="800" fill="{INK}">5. DÃO E 4. TÁVORA-VAROSA ★ Pt. 6</text>
  <text x="392" y="146" font-family="Inter, sans-serif" font-size="7.0" fill="{INK2}">Granito entre pinhais; tintos sedosos</text>

  <line x1="312" y1="176" x2="386" y2="174" stroke="{INK2}" stroke-width="0.8"/>
  <text x="392" y="174" font-family="Inter Tight, sans-serif" font-size="8.6" font-weight="800" fill="{INK}">7. BEIRA INTERIOR ★ Pt. 6</text>
  <text x="392" y="184" font-family="Inter, sans-serif" font-size="7.1" fill="{INK2}">Vinhas graníticas a 500–750 m</text>

  <line x1="242" y1="214" x2="386" y2="212" stroke="{INK2}" stroke-width="0.8"/>
  <text x="392" y="212" font-family="Inter Tight, sans-serif" font-size="8.6" font-weight="800" fill="{INK}">9. TEJO</text>
  <text x="392" y="222" font-family="Inter, sans-serif" font-size="7.1" fill="{INK2}">Aluviões e calcário do rio Tejo</text>

  <!-- Região Central 2: ALENTEJO -->
  <line x1="298" y1="292" x2="386" y2="292" stroke="{ALENTEJO}" stroke-width="1.4"/>
  <rect x="386" y="266" width="162" height="54" fill="{ALENTEJO}"/>
  <text x="395" y="280" font-family="Inter Tight, sans-serif" font-size="9" font-weight="800" fill="{PAPER}">11. ALENTEJO DOC / IG</text>
  <text x="395" y="292" font-family="Inter, sans-serif" font-size="7.1" fill="#F8EED8">★ 5 Vinhos (Parte 4) · 8 Sub-regiões</text>
  <text x="395" y="303" font-family="Inter, sans-serif" font-size="7.1" fill="#F8EED8">Montado de sobreiros · Granito,</text>
  <text x="395" y="313" font-family="Inter, sans-serif" font-size="7.1" fill="#F8EED8">xisto, mármore e talhas romanas</text>

  <line x1="286" y1="386" x2="386" y2="386" stroke="{INK2}" stroke-width="0.8"/>
  <text x="392" y="386" font-family="Inter Tight, sans-serif" font-size="8.6" font-weight="800" fill="{INK}">12. ALGARVE</text>
  <text x="392" y="396" font-family="Inter, sans-serif" font-size="7.1" fill="{INK2}">Colinas costeiras ensolaradas</text>

  <!-- Rodapé da legenda -->
  <rect x="386" y="410" width="162" height="20" fill="{SLATE}"/>
  <text x="467" y="423" font-family="JetBrains Mono, monospace" font-size="6.9" font-weight="700" fill="#E5C787" text-anchor="middle">14 REGIÕES IG · 31 DOCs · 250+ CASTAS</text>
</svg>
"""
    write_svg("p1-portugal-14-regions.svg", svg)


def make_rain_shadow():
    """Transecto Meteorológico de Sombra de Chuva do Atlântico ao Douro Superior (Cap. 1.2)."""
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 176" width="100%">
  <defs>
    <linearGradient id="skyGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#D6E4F0"/>
      <stop offset="40%" stop-color="#E7EEF4"/>
      <stop offset="100%" stop-color="#FAF3E6"/>
    </linearGradient>
    <linearGradient id="mtnGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#7D736B"/>
      <stop offset="100%" stop-color="#C8B9A6"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="680" height="176" fill="url(#skyGrad)"/>
  <rect x="0" y="0" width="680" height="2.6" fill="{COBALT}"/>

  <text x="14" y="18" font-family="Inter Tight, sans-serif" font-size="9" font-weight="800" letter-spacing="0.9" fill="{COBALT_DEEP}">EFEITO SOMBRA DE CHUVA · COMO A SERRA DO MARÃO MOLDA O DOURO</text>

  <!-- Oceano e perfil topográfico -->
  <rect x="0" y="138" width="96" height="38" fill="#32658A"/>
  <path d="M 94,138 L 152,126 L 210,72 L 245,42 L 278,66 L 315,122 L 385,112 L 478,108 L 575,98 L 680,88 L 680,176 L 94,176 Z"
        fill="url(#mtnGrad)" stroke="#5A514A" stroke-width="1.2"/>

  <!-- Nuvens atlânticas úmidas e chuva na encosta oeste -->
  <g fill="#FFFFFF" opacity="0.88">
    <ellipse cx="75" cy="56" rx="34" ry="12"/><ellipse cx="96" cy="50" rx="28" ry="11"/>
    <ellipse cx="168" cy="48" rx="36" ry="13"/><ellipse cx="195" cy="42" rx="28" ry="11"/>
  </g>
  <g stroke="#3A6B8F" stroke-width="1.1" stroke-dasharray="3 3" opacity="0.78">
    <line x1="145" y1="62" x2="138" y2="118"/><line x1="162" y1="62" x2="155" y2="112"/>
    <line x1="179" y1="62" x2="173" y2="98"/><line x1="196" y1="58" x2="191" y2="85"/>
  </g>
  <!-- Seta do vento -->
  <path d="M 24,84 Q 90,82 140,74" fill="none" stroke="{COBALT_DEEP}" stroke-width="1.8" stroke-dasharray="4 2"/>
  <polygon points="144,73 135,70 137,78" fill="{COBALT_DEEP}"/>
  <text x="18" y="99" font-family="Inter Tight, sans-serif" font-size="7.5" font-weight="800" fill="{COBALT_DEEP}">Ventos úmidos</text>
  <text x="18" y="109" font-family="Inter, sans-serif" font-size="7" fill="{COBALT_DEEP}">do Atlântico</text>

  <!-- Sol quente sobre o Douro Superior -->
  <circle cx="622" cy="46" r="14" fill="#E3B353" opacity="0.9"/>
  <circle cx="622" cy="46" r="20" fill="#E3B353" opacity="0.22"/>
  <text x="622" y="76" font-family="Inter Tight, sans-serif" font-size="7.2" font-weight="800" fill="{ALENTEJO}" text-anchor="middle">Quente e seco</text>

  <!-- Divisórias verticais de sub-regiões -->
  <line x1="305" y1="120" x2="305" y2="176" stroke="{PAPER}" stroke-width="1" stroke-dasharray="3 2"/>
  <line x1="412" y1="112" x2="412" y2="176" stroke="{PAPER}" stroke-width="1" stroke-dasharray="3 2"/>
  <line x1="538" y1="102" x2="538" y2="176" stroke="{PAPER}" stroke-width="1" stroke-dasharray="3 2"/>

  <!-- Rótulos -->
  <text x="46" y="160" font-family="Inter Tight, sans-serif" font-size="8" font-weight="800" fill="{PAPER}" text-anchor="middle">ATLÂNTICO</text>
  <text x="148" y="152" font-family="Inter Tight, sans-serif" font-size="8" font-weight="800" fill="{PAPER}" text-anchor="middle">MINHO / PORTO</text>
  <text x="148" y="164" font-family="JetBrains Mono, monospace" font-size="7.0" fill="{PAPER}" text-anchor="middle">1.200–1.800 mm/ano</text>

  <text x="245" y="34" font-family="Inter Tight, sans-serif" font-size="8" font-weight="800" fill="{INK}" text-anchor="middle">Serra do Marão (1.415 m)</text>
  <text x="245" y="156" font-family="Inter, sans-serif" font-size="6.9" font-weight="700" fill="{PAPER}" text-anchor="middle">BARREIRA GRANÍTICA</text>

  <text x="358" y="148" font-family="Inter Tight, sans-serif" font-size="7.8" font-weight="800" fill="{PAPER}" text-anchor="middle">BAIXO CORGO</text>
  <text x="358" y="160" font-family="JetBrains Mono, monospace" font-size="7" fill="{PAPER}" text-anchor="middle">~900 mm/ano</text>

  <text x="475" y="148" font-family="Inter Tight, sans-serif" font-size="8" font-weight="800" fill="#FFE6B3" text-anchor="middle">CIMA CORGO ★</text>
  <text x="475" y="160" font-family="JetBrains Mono, monospace" font-size="7" fill="#FFE6B3" text-anchor="middle">~630 mm/ano · Crasto</text>

  <text x="608" y="148" font-family="Inter Tight, sans-serif" font-size="8" font-weight="800" fill="#FFE6B3" text-anchor="middle">DOURO SUPERIOR ★</text>
  <text x="608" y="160" font-family="JetBrains Mono, monospace" font-size="6.8" fill="#FFE6B3" text-anchor="middle">&lt;450 mm/ano · Barca Velha</text>
</svg>
"""
    write_svg("p1-rain-shadow.svg", svg)


def make_market_charts():
    """Gráficos de Produção Anual e Destinos de Exportação IVV/OIV (Cap. 1.3)."""
    vols = [
        ("2021/22", 7.36, COBALT),
        ("2022/23", 6.80, COBALT),
        ("2023/24", 7.50, COBALT_DEEP),
        ("2024/25", 6.90, COBALT),
        ("2025/26*", 5.90, DOURO),
    ]
    bars_l = []
    for i, (yr, v, col) in enumerate(vols):
        x = 26 + i * 54
        h = (v / 8.0) * 96
        y = 132 - h
        v_pt = f"{v:.1f}M".replace(".", ",")
        bars_l.append(f'<rect x="{x}" y="{y:.1f}" width="34" height="{h:.1f}" fill="{col}"/>')
        bars_l.append(f'<text x="{x+17}" y="{y-4:.1f}" font-family="JetBrains Mono, monospace" font-size="7.6" font-weight="700" fill="{col}" text-anchor="middle">{v_pt}</text>')
        bars_l.append(f'<text x="{x+17}" y="145" font-family="Inter Tight, sans-serif" font-size="7.4" font-weight="700" fill="{INK2}" text-anchor="middle">{yr}</text>')

    markets = [
        ("União Europeia (FR, DE, NL, BE, SE)", 45, COBALT),
        ("Brasil e Países Lusófonos", 16, ALENTEJO),
        ("Estados Unidos e Canadá", 15, DOURO),
        ("Reino Unido", 11, SETUBAL),
        ("Angola e Resto do Mundo", 13, "#6B5E6B"),
    ]
    bars_r = []
    for i, (lbl, pct, col) in enumerate(markets):
        y = 42 + i * 21
        w = pct * 5.2
        bars_r.append(f'<text x="336" y="{y}" font-family="Inter, sans-serif" font-size="7.7" font-weight="600" fill="{INK}">{lbl}</text>')
        bars_r.append(f'<rect x="336" y="{y+3.5}" width="260" height="7.5" fill="#E6DFD2"/>')
        bars_r.append(f'<rect x="336" y="{y+3.5}" width="{w:.1f}" height="7.5" fill="{col}"/>')
        bars_r.append(f'<text x="604" y="{y+10}" font-family="JetBrains Mono, monospace" font-size="7.6" font-weight="700" fill="{col}">{pct}%</text>')

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 166" width="100%">
  <rect x="0" y="0" width="640" height="166" fill="{CREAM}"/>
  <rect x="0" y="0" width="640" height="2.6" fill="{COBALT}"/>

  <!-- Painel esquerdo: Volume -->
  <text x="16" y="19" font-family="Inter Tight, sans-serif" font-size="8.6" font-weight="800" letter-spacing="0.8" fill="{COBALT_DEEP}">PRODUÇÃO ANUAL (MILHÕES DE hL · IVV/OIV)</text>
  <line x1="16" y1="132" x2="300" y2="132" stroke="{INK2}" stroke-width="1"/>
  {"".join(bars_l)}
  <text x="16" y="158" font-family="Inter, sans-serif" font-size="6.8" fill="{INK3}">*2025/26 provisório (−14% por seca e calor). 1M hL ≈ 133M garrafas.</text>

  <line x1="318" y1="14" x2="318" y2="156" stroke="{RULE}" stroke-width="1"/>

  <!-- Painel direito: Exportações -->
  <text x="336" y="19" font-family="Inter Tight, sans-serif" font-size="8.0" font-weight="800" letter-spacing="0.5" fill="{COBALT_DEEP}">DESTINOS DE EXPORTAÇÃO (~3,0M hL · ~€930M/ANO)</text>
  {"".join(bars_r)}
  <text x="336" y="158" font-family="Inter, sans-serif" font-size="6.8" fill="{INK3}">Exportações: ~45% da produção; Países Baixos são polo-chave na UE.</text>
</svg>
"""
    write_svg("p1-market-charts.svg", svg)


def make_legal_pyramid():
    """Pirâmide Legal de Qualidade e Estágio dos Vinhos Portugueses (Cap. 1.4)."""
    tiers = [
        ("GARRAFEIRA", "30 meses (≥12 em garrafa) · +0,5% álc. · Ícones de guarda", SLATE, "#E5C787", 170, 340),
        ("GRANDE RESERVA", "+1,0% álc. mín. · Prova excepcional · Parcelas de topo", DOURO, "#FFFFFF", 130, 420),
        ("RESERVA", "+0,5% álc. mín. · Distinção em prova · 12–18 meses em carvalho", COBALT_DEEP, "#FFFFFF", 90, 500),
        ("DOC / DOP (31 Denominações)", "Origem estrita, castas nativas, teto de colheita e selo de garantia", COBALT, "#FFFFFF", 50, 580),
        ("IG / VINHO REGIONAL (14 Regiões) E VINHO", "Identidade regional ampla; cortes criativos (ex.: Bacalhôa, Grous, Ermelinda)", "#6A7C8E", "#FFFFFF", 10, 660),
    ]
    blocks = []
    for i, (title, desc, bg, fg, x, w) in enumerate(tiers):
        y = 14 + i * 32
        blocks.append(f'<rect x="{x}" y="{y}" width="{w}" height="28" fill="{bg}"/>')
        blocks.append(f'<text x="340" y="{y+12.5}" font-family="Inter Tight, sans-serif" font-size="8.6" font-weight="800" letter-spacing="0.9" fill="{fg}" text-anchor="middle">{title}</text>')
        blocks.append(f'<text x="340" y="{y+23}" font-family="Inter, sans-serif" font-size="7.1" fill="#F2ECE1" text-anchor="middle">{desc}</text>')

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 180" width="100%">
  <rect x="0" y="0" width="680" height="180" fill="{PAPER}"/>
  {"".join(blocks)}
</svg>
"""
    write_svg("p1-legal-pyramid.svg", svg)


def make_three_terroirs():
    """Gráfico Comparativo entre Douro, Alentejo e Setúbal (Cap. 1.5)."""
    metrics = [
        ("Pico de Calor no Verão", 92, 96, 70),
        ("Retenção de Acidez Natural", 88, 74, 84),
        ("Arquitetura de Taninos", 94, 86, 82),
        ("Brisa Marítima / Oceânica", 22, 32, 95),
        ("Declive e Socalcos", 98, 28, 36),
        ("Potencial de Guarda", 96, 90, 86),
    ]
    rows = []
    for i, (lbl, d, a, s) in enumerate(metrics):
        y = 38 + i * 24
        rows.append(f'<text x="14" y="{y+6}" font-family="Inter, sans-serif" font-size="8" font-weight="700" fill="{INK}">{lbl}</text>')
        for idx, (val, col) in enumerate([(d, DOURO), (a, ALENTEJO), (s, SETUBAL)]):
            by = y - 3 + idx * 5.2
            rows.append(f'<rect x="192" y="{by:.1f}" width="445" height="3.8" fill="#E8E1D4"/>')
            rows.append(f'<rect x="192" y="{by:.1f}" width="{val*4.45:.1f}" height="3.8" fill="{col}"/>')

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 186" width="100%">
  <rect x="0" y="0" width="660" height="186" fill="{CREAM}"/>
  <rect x="0" y="0" width="660" height="2.6" fill="{COBALT}"/>
  <text x="14" y="19" font-family="Inter Tight, sans-serif" font-size="8.8" font-weight="800" letter-spacing="0.85" fill="{COBALT_DEEP}">TRÊS TERROIRS EM COMPARAÇÃO · CLIMA, RELEVO E ESTRUTURA</text>
  <!-- Legenda -->
  <rect x="405" y="10" width="9" height="9" fill="{DOURO}"/><text x="418" y="18" font-family="Inter Tight, sans-serif" font-size="7.6" font-weight="700" fill="{INK}">Douro (5)</text>
  <rect x="478" y="10" width="9" height="9" fill="{ALENTEJO}"/><text x="491" y="18" font-family="Inter Tight, sans-serif" font-size="7.6" font-weight="700" fill="{INK}">Alentejo (5)</text>
  <rect x="562" y="10" width="9" height="9" fill="{SETUBAL}"/><text x="575" y="18" font-family="Inter Tight, sans-serif" font-size="7.6" font-weight="700" fill="{INK}">Setúbal (2)</text>
  {"".join(rows)}
</svg>
"""
    write_svg("p1-three-terroirs.svg", svg)


if __name__ == "__main__":
    make_history_timeline()
    make_portugal_atlas()
    make_rain_shadow()
    make_market_charts()
    make_legal_pyramid()
    make_three_terroirs()
