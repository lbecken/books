# Design, Typography & Layout Specification (V2 Professional Template)
## *Reserva: A Portrait of Portugal in Twelve Great Red Wines*

This document defines the upgraded **V2 Professional Publication Template** — refining the visual identity, grid discipline, anti-blank-space engineering, cutaway standards, and automated QA pipeline after studying `pi-book` (`lbecken/books`).

---

## 1. Visual Philosophy: Sharp-Edged DK Atlas Meets Fine-Wine Monograph

Sample v1 established the right warmth and content depth, but left noticeable bottom voids on closing pages and framed cutaways inside bordered web-like cards. **Template V2** resolves both systematically:

- **Sharp, architectural print geometry:** Photographs, tinted callout bands, tables, and cutaways use crisp `0 mm` corners and open edges rather than rounded card borders. Only circular portrait/estate medallions (`.who`), numbered cutaway pins (`.pin`), timeline nodes, and compact semantic badges carry curved geometry.
- **Zero wasted blank space (hard automated gate):** Every content page is engineered to fill **85–97%** of its `180 × 262 mm` live area naturally, anchored at `bottom: 0` by a purposeful horizontal takeaway strip (`.fact`, `.timeline`, `.serving-bar`, `.next-strip`, or `.fig-fill` mosaic), then micro-balanced by bounded vertical justification (`justify()` in `src/build.cjs`, capped at `8 mm` per slot). The build fails any check if a full-width horizontal blank band exceeds **15 mm** or bottom dead space exceeds **11 mm**.
- **Open-canvas cutaways cropped to exact artwork bounds:** Bespoke watercolor cutaways are tight-cropped to remove excess paper padding and blended seamlessly onto warm limestone paper (`#FFFDF8`) with `mix-blend-mode: multiply`. Pairing cutaways asymmetrically beside stacked callout legends (`7+5` on Page 4) or vertical process rails (`8+4` on Page 5) eliminates empty left/right margins and enlarges artwork by ~35%.
- **Continuous collectible signature:** Every page carries a whisper-thin `5.1 pt` monospace **Castas & Terroir Ribbon** (`.ribbon`) running along the bottom foot (`bottom: 5.1 mm`), stepping continuously through Portugal's indigenous grape varieties and DOC coordinates.

---

## 2. Page Geometry & Grid Architecture

| Parameter | Value | Rationale |
|---|---|---|
| **Trim Size** | **A4 Portrait — `210 mm × 297 mm`** | Ideal for two-page spread view on landscape laptops/tablets (`420 × 297 mm`) and crisp single-page reading. |
| **Top Margin (`--mt`)** | `14 mm` | Clean breathing room above section kickers and full-bleed tops. |
| **Bottom Margin (`--mb`)** | `21 mm` | Houses both the running `.folio` (`bottom: 9.6 mm`) and the continuous `.ribbon` Castas ticker (`bottom: 5.1 mm`). |
| **Inner Margin (`--mi`, spine)** | `16 mm` | Crisp spine separation across facing spreads (`verso` left / `recto` right). |
| **Outer Margin (`--mo`, thumb)** | `14 mm` | Accommodates the stepped outer-edge color-coded Part Thumb Tab (`6.2 × 17 mm`). |
| **Live Content Area** | `180 mm × 262 mm` | Verified programmatically on every build — zero overflow, zero overlap, zero empty band `> 15 mm`. |
| **Column System** | **12-column CSS Grid**, gutter `--gut: 4.5 mm` | Supports asymmetric `7+5`, `8+4`, `6+6`, `4+4+4`, and 4-column `.stats-strip` layouts. |

---

## 3. Color System

### Base Neutrals
| Token | Hex | Role |
|---|---|---|
| `--paper` | `#FFFDF8` | Warm limestone parchment ground |
| `--cream` | `#F4EFE4` | Soft editorial boxes, vintage tables, locator bands |
| `--cream-2` | `#EAE1D2` | Secondary comparison highlights |
| `--ink` | `#1C191C` | Warm deep espresso-charcoal body ink |
| `--ink-2` | `#4A4448` | Captions, metadata, secondary narrative |
| `--ink-3` | `#7A7276` | Subtle labels, coordinates, foot ribbon |
| `--rule` | `#DAD1C3` | Razor-thin editorial hairlines (`0.25–0.35 mm`) |
| `--cellar` | `#1A1822` | Deep cellar slate-charcoal for `.box.lab` headers, lab strips & covers |
| `--gold` | `#A97C2E` | Antique brass accent for *Branco* callouts, awards, and *Reserva* pins |
| `--forest` | `#265940` | Crisp pine-green for `0% MERLOT` and `FACT` badges |

### Seven Part Accent Palettes
Each part defines one `--accent`, from which CSS `color-mix()` derives `--accent-deep` (82% accent + 18% black), `--tint` (8% accent over paper), and `--tint-2` (16% accent over paper):

| Part | Theme | `--accent` | Identity |
|---|---|---|---|
| **Front** | Cover, Dedication, Contents & Visual Key | `#1A1822` | Deep Cellar Charcoal |
| **Part 1** | Portugal: A Wine Nation Apart | `#1D4B7A` | *Azulejo* Ceramic Cobalt |
| **Part 2** | The Craft Behind the Bottle | `#9E4A24` | Schist Terracotta |
| **Part 3** | **The Douro (5 Wines)** | **`#7E1F2E`** | **Douro Ruby Garnet** *(Sample Chapter)* |
| **Part 4** | The Alentejo (5 Wines) | `#8A651A` | Alentejo Olive-Gold |
| **Part 5** | Península de Setúbal (2 Wines) | `#1A6466` | Atlantic Pine-Teal |
| **Part 6** | If You Love These Twelve… (+ NL Guide) | `#5B2E52` | Mature Vintage Plum |
| **Part 7** | Reference & Appendices | `#323B48` | Archive Slate |

---

## 4. Typography System (All SIL OFL, Self-Hosted)

| Role | Family | Spec | Usage |
|---|---|---|---|
| **Display & Titles** | **Fraunces** | Bold 740–800 (`opsz 72–144`), H1 `29.5 pt / 1.02`, H2 `13.8–21 pt`, Drop Cap `31 pt` | Chapter titles, spread headlines, pull quotes, big `.stat` numerals |
| **Editorial Prose** | **Literata** | Regular 400 + Bold 700 + Italic, `9.2 pt / 13.1 pt`, `oldstyle-nums`, `hyphens: auto` | Two-column history, terroir essays, standfirsts (`11 pt`) |
| **Captions & Boxes** | **Inter** | 400 / 600 / 700, captions `7.2 pt / 9.8 pt`, box copy `7.6–8.1 pt` | Cutaway legends, captions, pairings, tables |
| **Kickers & UI** | **Inter Tight** | 700–800, kicker `7.1 pt` uppercase `+0.15em` with `7 mm × 1.05 mm` leading accent bar | Kickers, subheads (`h3`), thumb tabs, table headers, badges |
| **Lab & Phonetics** | **JetBrains Mono** | 400 / 500 / 700, `5.1–7.4 pt` | Pronunciation `[KEEN-tah doo KRAHSH-too]`, lab chemistry, GPS, castas ribbon |

---

## 5. Recurring Editorial Component Grammar

Inspired directly by `pi-book`'s tactile DK modularity, adapted for wine:
1. **The Cellar Lab (`.box.lab`):** Deep `#1A1822` full-width header bar with shaped badges (`● DOC`, `■ OAK`, `▲ CHEM`, `★ 0% MERLOT`) over faint `4 mm × 4 mm` vintner's notebook grid paper and a solid bottom rule.
2. **Myth or Fact? (`.box.myth`):** Dashed hairline box with a tilted (`-4deg`) rubber-stamped verdict (`MYTH`, `FACT`, `PARADOX`).
3. **Try This Pour (`.box.try`):** Tinted box with `1.4 mm` solid accent left bar and wine-glass emblem for practical table tests.
4. **Who Is Behind the Bottle? (`.who`):** Circular double-ring estate/winemaker medallion (`box-shadow` in `--paper` + `--accent`) with generation/role header.
5. **Sibling in White (`.box.branco`):** Warm straw-gold callout with antique brass top bar and monospace spec strip for each estate's white wine.
6. **Cellar Fact Strip (`.fact`):** Solid `--accent` (or `--cellar`) full-width bottom-anchor strip with giant serif monogram (`R` / `§`) and crisp white takeaway.
7. **Big Numbers (`.stat` / `.stats-strip`):** Monumental `22–27 pt` display metrics anchoring visual pauses without filler.
8. **Horizontal Timeline (`.timeline`):** Full-width top-ruled milestone bar with straddling circular nodes anchoring historical pages.

---

## 6. Signature Wine Profile Architecture (6 Pages / 3 Facing Spreads)

```text
┌──────────────────────────────┬──────────────────────────────┐
│  SPREAD 1 · LEFT (PAGE 2n)   │  SPREAD 1 · RIGHT (PAGE 2n+1)│
│  PLACE & IDENTITY            │  HERITAGE & DOSSIER          │
│  • Kicker + 30pt H1 + Phon.  │  • Wine Dossier (.box.lab)   │
│  • Standfirst                │  • 2-Col Narrative + Drop Cap│
│  • Borderless Hero Photo     │  • Who Medallion + Pull Quote│
│  • Edge-to-Edge SVG Map &    │    beside Stone Plate        │
│    Elevation Transect        │  • Myth/Fact + Estate Ladder │
│  • 4-Col Big Stats + Fact    │  • 6-Stop Horizontal Timeline│
└──────────────────────────────┴──────────────────────────────┘

┌──────────────────────────────┬──────────────────────────────┐
│  SPREAD 2 · LEFT             │  SPREAD 2 · RIGHT            │
│  VINEYARD & GEOLOGY          │  CELLAR & OAK CRAFT          │
│  • Kicker + H1 + Standfirst  │  • Kicker + H2 + Standfirst  │
│  • Asymmetric 7+5 Open       │  • Asymmetric 8+4 Open       │
│    Cutaway + Vertical Legend │    Cutaway + 5-Step Rail     │
│  • Terroir Photo + Climate   │  • 3x2 Pin Legend Bar        │
│    Proof Big Stat (46.5 °C)  │  • Cellar Chemistry (.lab) + │
│  • Full-Width Field-Blend    │    Myth/Fact + Yield Note    │
│    Mosaic SVG (bottom: 0)    │  • Solid Garnet Fact Strip   │
└──────────────────────────────┴──────────────────────────────┘

┌──────────────────────────────┬──────────────────────────────┐
│  SPREAD 3 · LEFT             │  SPREAD 3 · RIGHT            │
│  IN THE GLASS                │  AT THE TABLE & NL GUIDE     │
│  • Single-line H1 + Lab Bar  │  • Borderless Table Hero     │
│  • Open-Canvas Palate &      │  • 3-Col Gastronomy Matrix   │
│    Aromatic Layers SVG       │    (PT · EU · Chemistry)     │
│  • 16-Year Evolution SVG     │  • Sibling in White (.branco)│
│  • Why Zero Merlot Table +   │  • 6-Vintage Table + NL Shop │
│    Try This Pour (.box.try)  │    Guide & € Stat            │
│  • Dark 3-Col Serving Bar    │  • 3-Col Explore Next Strip  │
└──────────────────────────────┴──────────────────────────────┘
```

---

## 7. Automated Build & Zero-Blank-Space Verification (`src/build.cjs`)

1. **Assembly:** Expands `<include src="@dg/...">` inline SVGs and `@img/` / `@ill/` paths, numbers verso/recto pages, injects interactive folio links, clickable stepped thumb tabs, full-card `.next-card` anchors, auto-linked inline references, and sequential **Castas & Terroir Ribbons**.
2. **Bounded Vertical Justification (`justifyFn`):** Distributes spare vertical slack evenly across flow gaps (capped at `8.5 mm` per slot) identically before both PDF print and PNG preview export.
3. **Strict Pre-Flight Gate:** Audits every page in headless Chromium for:
   - Broken images
   - Live-area overflows (`> 0.75 mm`)
   - Bottom-anchor overlaps (`> 2 px`)
   - **Full-width horizontal empty bands `> 16 mm`**
   - **Bottom dead space `> 12 mm`**
   - Prints exact vertical coverage percentage per page.
4. **PDF Post-Processing & Spreads (`src/scripts/pdfmeta.py`):** Exports A4 PDF (`outline: false`, `tagged: true`, `printBackground: true`), rewrites all Chromium named-destination links into universal explicit `/GoTo` `/XYZ 0 top null` actions, installs a clean collapsible Part → Chapter bookmark tree, normalizes font descriptor `/CapHeight` signs, stamps `/TwoPageRight` facing-spread layout, and stitches paired facing spreads (`spread-002-003.png`, etc.) for visual sign-off.

---

## 8. Chromium / Skia PDF Idiosyncrasies (Must Preserve in Future Books)

Two critical Chromium PDF export quirks are handled automatically by this template — see **[`CHROMIUM_PDF_GUIDE.md`](CHROMIUM_PDF_GUIDE.md)** for full root-cause diagnostics, code patterns, and verification checklists:

1. **Internal Links Broken in macOS Preview & Google Drive:** Chromium exports `<a href="#id">` as deprecated PDF 1.1 `/Dest /name` → `/Catalog /Dests` entries with `/XYZ ... 0` (`zoom=0`). `src/scripts/pdfmeta.py` rewrites every internal `/Link` annotation and `/Outlines` bookmark in-place to standard ISO 32000-1 explicit `/A << /Type /Action /S /GoTo /D [PageObj /XYZ 0 top null] >>` actions and strips `/Catalog /Dests`.
2. **Variable Fonts Export as Broken `/Type3` Glyph Fonts:** Chromium/Skia cannot embed OpenType Variable Fonts (`fvar`/`gvar`) as `/Type0` CIDFonts, falling back to hundreds of `/Type3` fonts with missing `/Ascent`/`/Descent` and inverted `/FontBBox` — causing downward-shifted text selection highlighting and ~20% file bloat. Always instantiate **static WOFF2 weights** (`src/scripts/build_static_fonts.py`, syncing `OS/2.fsSelection` with `head.macStyle`) and normalize Skia's negative `/CapHeight` in `pdfmeta.py`.
