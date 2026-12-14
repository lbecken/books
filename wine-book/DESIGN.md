# Design, Typography & Layout Specification
## *Reserva: A Portrait of Portugal in Twelve Great Red Wines*

This document defines the complete visual identity, grid geometry, typographic hierarchy, color architecture, cutaway illustration standards, vector infographic system, and automated HTML-to-PDF production pipeline.

---

## 1. Visual Philosophy: "DK Visual Atlas Meets Fine-Wine Monograph"

Classic Dorling Kindersley (DK) reference books excel at **layered visual clarity**: every spread lets the eye roam effortlessly between hero photography, annotated cutaways, crisp fact boxes, and modular prose without ever becoming a wall of text. Traditional fine-wine monographs excel at **atmosphere, warmth, and tactile elegance**: warm parchment tones, sculptural serif headlines, rich burgundy and slate accents, and restrained whitespace.

This book fuses both traditions:
- **Never sterile white:** Pages sit on warm limestone-parchment (`#FBF8F2`), evoking Alentejo limewash, Douro paper labels, and aged cellar notebooks — easier on backlit laptop/tablet screens than stark `#FFFFFF`.
- **Structured visual hierarchy:** Every page obeys a disciplined 12-column grid with consistent baselines, razor-sharp hairlines (`0.25–0.35 mm`), generous photography, and zero colliding elements.
- **Photography + Cutaway Synergy:** Real landscape/cellar photographs establish *place and emotion*, while bespoke architectural cutaway illustrations + crisp overlaid HTML/SVG callout pins reveal *what cannot be photographed* (70-year-old roots gripping fractured schist metres underground; oak stave micro-oxygenation; cap extraction inside a fermentation tank).
- **Digital-PDF-First Ergonomics:** Built specifically for screen viewing (laptop, desktop monitor, iPad/tablet), compiled with `/TwoPageRight` facing-spread default, clickable PDF outline bookmarks, crisp vector SVG charts/maps (infinite zoom!), and live internal cross-reference links.

---

## 2. Page Geometry & Grid Architecture

| Parameter | Value | Rationale |
|---|---|---|
| **Trim Size** | **A4 Portrait — `210 mm × 297 mm`** | Optimal balance for both two-page spread view on landscape laptops/tablets (`420 × 297 mm` double spread) and comfortable single-page vertical reading. |
| **Top Margin (`--mt`)** | `14 mm` | Clean breathing room above running heads/kickers. |
| **Bottom Margin (`--mb`)** | `19 mm` | Houses the page folio, running chapter/part title, and subtle terroir/wine footer bar without crowding body copy. |
| **Inner Margin (`--mi`, spine)** | `16 mm` | Visually separates left (verso) and right (recto) pages cleanly in facing-spread PDF view. |
| **Outer Margin (`--mo`, thumb)** | `14 mm` | Leaves space for the outer edge color-coded Part Thumb Tab (`8 mm` wide bleed tab). |
| **Live Content Area** | `180 mm × 264 mm` | Strict bounding box verified programmatically on every build — zero text or box overflow allowed unless explicitly flagged `.may-bleed`. |
| **Column System** | **12-column CSS Grid**, gutter `--gut: 4.5 mm` | Effortlessly supports 2-column (`6+6`), asymmetric editorial (`5+7`, `7+5`, `4+8`, `8+4`), 3-column (`4+4+4`), and 4-column micro-card (`3+3+3+3`) spreads. |
| **Spread Pairing** | Even = Left (`verso`), Odd = Right (`recto`) | Cover sits solo on p. 1 (`/TwoPageRight`); every chapter spread pairs `2n` (left) + `2n+1` (right). |

### Running Page Chrome (Consistent Across All Content Spreads)
1. **Top Hairline Accent Rule (Optional on Openers):** `0.7 mm` bar in `--accent` grounding key section starts.
2. **Outer Edge Part Thumb Tab (`.thumb`):** Fixed vertical position stepping down smoothly from Part 1 to Part 7 along the outer page edge (`1`–`7`, or `R` for Reference), filled in the part's `--accent` color with crisp white numeral — instant visual navigation while scrolling a 156-page PDF.
3. **Footer Bar (`.folio`):** Thin top rule (`0.25 mm`, `--rule`), bold tabular page number on the outer corner, part & chapter running label on the inner side, and subtle right-aligned terroir coordinate / classification tag (e.g., `DOC DOURO · CIMA CORGO · 41°10'N 7°38'W`).

---

## 3. Color System

### Base Neutrals (Shared Globally)
| Token | Hex | Swatch Role |
|---|---|---|
| `--paper` | `#FBF8F2` | Primary warm parchment page ground |
| `--cream` | `#F2ECE1` | Soft tinted cards, photo mounts, subtle bands |
| `--cream-2` | `#E8DFD0` | Secondary surface for comparison headers & badges |
| `--ink` | `#1E191B` | Primary text (warm charcoal-espresso, softer & richer than pure `#000`) |
| `--ink-2` | `#4E464A` | Secondary copy, captions, table text |
| `--ink-3` | `#7E7579` | Muted metadata, units, coordinates, credits |
| `--rule` | `#D9CFC0` | Hairline dividers and table rules |
| `--cellar` | `#1C1A24` | Deep cellar charcoal-navy for dark hero panels, covers, and analytical callouts |
| `--gold` | `#B5893D` | Subtle antique brass/gold accent for awards, seals, and *Reserva* highlights |

### Seven Part Accent Palettes
Each part establishes a distinct, wine-rooted chromatic identity. From each `--accent`, CSS `color-mix()` automatically derives `--accent-deep` (80% accent + 20% black for legible colored text on parchment), `--tint` (8% accent over paper for airy sidebars), and `--tint-2` (16% accent over paper for callout headers).

| Part | Theme | `--accent` Hex | Character |
|---|---|---|---|
| **Front** | Cover, Contents & Key | `#1C1A24` | Deep Cellar Navy-Charcoal |
| **Part 1** | Portugal: The Wine Nation | `#1D4B7A` | *Azulejo* Ceramic Cobalt |
| **Part 2** | The Craft: Grapes, Soil, Oak & Time | `#9E4A24` | Schist Terracotta & Barrel Toast |
| **Part 3** | **The Douro (5 Wines)** | **`#7E1F2E`** | **Douro Ruby Garnet** *(featured in Sample Chapter)* |
| **Part 4** | The Alentejo (5 Wines) | `#8A651A` | Alentejo Olive-Gold & Cork Bark |
| **Part 5** | Península de Setúbal (2 Wines) | `#1A6466` | Atlantic Pine & Arrábida Teal |
| **Part 6** | Beyond the Twelve & NL Guide | `#5B2E52` | Mature Vintage Plum |
| **Part 7** | Reference & Cellar Appendix | `#323B48` | Archive Slate |

### Semantic Status Badges
- **Zero Merlot Badge (`.badge-nomerlot`):** Forest olive `#2E5D45` on soft sage tint — subtle, tasteful stamp on wine dossiers!
- **Merlot Paradox Badge (`.badge-paradox`):** Warm amber `#9A6318` (used on *Quinta da Bacalhôa* to cue the ~10% Merlot feature!).
- **White Sibling Callout (`.box-branco`):** Crisp pale straw-gold `#F8F3E1` with antique gold border `#C49B3E` so *Branco* callouts feel unmistakably distinct from red-wine panels!
- **Unfiltered / Cellar Alert (`.box-cellar`):** Deep `--cellar` (`#1C1A24`) card with warm ivory text and brass/garnet highlights for technical specs, lab readouts, and decanting alerts.

---

## 4. Typography System

All fonts are **SIL Open Font License (OFL)** and self-hosted as local `.woff2` subsets inside `src/fonts/` for deterministic, offline Chromium PDF rendering with full Portuguese diacritics (`á, à, â, ã, ç, é, ê, í, ó, ô, õ, ú`).

| Role | Font Family | Weights & Styles | Size / Leading | Usage |
|---|---|---|---|---|
| **Display & Monograph Titles** | **Fraunces** or **Cormorant Garamond** / **Literata** | Bold / SemiBold (700–800) + Italic | H1: `24–28 pt / 1.06` · H2: `13.5–15 pt / 1.15` · Cover: `42–54 pt` | Chapter titles, pull quotes, drop caps, vintage numerals, estate crests |
| **Editorial Body Prose** | **Literata** (variable optical size serif) | Regular (400), Medium (500), Italic, Bold (700) | `9.2 pt / 13.4 pt` (`1.45` leading) | Narrative history, terroir stories, sensory prose — crisp legibility at A4 screen scale |
| **DK UI, Captions & Labels** | **Inter** | Regular (400), Medium (500), SemiBold (600), Bold (700) | Captions: `7.4 pt / 10.2 pt` · Callout body: `8.2 pt / 11.8 pt` · Kicker: `7.2 pt` uppercase `+0.10em` | Cutaway callout pins, captions, pronunciation guides, food pairings, fact boxes |
| **Compact Tables & Badges** | **Inter Tight** | SemiBold (600), Bold (700), ExtraBold (800) | `6.8–8.0 pt` tabular figures | Analytical spec grids, vintage tables, map annotations, thumb tabs |
| **Technical & Data Values** | **JetBrains Mono** | Regular (400), Medium (500), Bold (700) | `7.2–8.2 pt` | GPS coordinates, pH/TA/RS lab values, ABV, bottle numbers, pronunciation IPA/phonetics |

### Portuguese Pronunciation Convention
Every key Portuguese term appears in *italics* followed on first occurrence by a subtle inline phonetic pill or mono bracket, e.g. *Vinhas Velhas* `[VEEN-yash VEL-yash]`, *xisto* `[SHEESH-too]`, *socalcos* `[soo-KAHL-koosh]`, *esteva* `[eesh-TEH-vah]`.

---

## 5. Signature Wine Profile Architecture (The 6-Page / 3-Spread Master Template)

Every single one of the **12 core wines** follows this exact 3-spread rhythm so the reader learns the visual grammar once and immediately navigates any bottle effortlessly — while each estate gets bespoke photography, cutaways, maps, and narrative angles:

```text
┌──────────────────────────────┬──────────────────────────────┐
│  SPREAD 1 · LEFT (VERSO)     │  SPREAD 1 · RIGHT (RECTO)    │
│  THE PLACE                   │  THE STORY                   │
│  • Hero estate/region photo  │  • Part/Chapter kicker       │
│  • Pronunciation strip       │  • Sculptural H1 Wine Title  │
│  • Custom SVG Locator +      │  • Bold Standfirst           │
│    Elevation Transect Map    │  • 2-col narrative history   │
│  • Dark "Wine Dossier"       │    (Origin, Family, Legacy)  │
│    At-a-Glance Spec Card     │  • Vertical Estate Timeline  │
│    (incl. Zero-Merlot badge) │  • Signature Heritage Box    │
└──────────────────────────────┴──────────────────────────────┘

┌──────────────────────────────┬──────────────────────────────┐
│  SPREAD 2 · LEFT (VERSO)     │  SPREAD 2 · RIGHT (RECTO)    │
│  THE VINEYARD & TERROIR      │  THE CELLAR & OAK CRAFT      │
│  • Bespoke DK Cutaway #1     │  • Bespoke DK Cutaway #2     │
│    (Geology / Roots / Slope) │    (Fermentation + Barrique  │
│    with crisp numbered pins  │    aging cross-section)      │
│  • Annotated Callout Legend  │  • Step-by-Step Process Strip│
│  • Grape / Field-Blend SVG   │    (Crate → Sort → Ferment → │
│    Infographic               │     Press → Oak → Bottle)    │
│  • Extreme-Climate Proof Box │  • Technical Cellar Sidebar  │
│    (e.g., 2022 46.5 °C test) │    (e.g., "Why Unfiltered?") │
└──────────────────────────────┴──────────────────────────────┘

┌──────────────────────────────┬──────────────────────────────┐
│  SPREAD 3 · LEFT (VERSO)     │  SPREAD 3 · RIGHT (RECTO)    │
│  IN THE GLASS                │  AT THE TABLE & CELLAR       │
│  • Dark Analytical Lab Strip │  • Food Pairing Matrix       │
│    (ABV · TA · pH · RS)      │    (Portuguese Classics +    │
│  • Sensory Architecture SVG  │     Dutch/European Dinners + │
│    (Structure Bars + Primary/│     Pairing Chemistry)       │
│    Secondary/Tertiary Layers)│  • "Sibling in White" Box    │
│  • Cellar Evolution Curve    │    (Branco callout card!)    │
│    (SVG: Years 0 → 16+)      │  • Notable Vintages & Scores │
│  • Serving & Decanting Card  │  • Buying in the Netherlands │
│    (16–18 °C NL fridge rule) │    + Cross-Reference Links   │
└──────────────────────────────┴──────────────────────────────┘
```

---

## 6. Photography, Cutaway Illustration & SVG Diagram Standards

### Three Complementary Visual Layers
1. **Curated Photography (`assets/images/`):**
   - Strictly public domain, CC0, Unsplash, or Creative Commons (CC BY / CC BY-SA) photography — **every photograph credited by photographer, source, and license** on the credits page.
   - Cropped with deliberate `object-position` framing, subtle `0.25 mm` border hairlines, and crisp two-part captions (**Bold lead-in phrase.** Supporting factual explanation.).
2. **Bespoke DK Cutaway Illustrations (`assets/illustrations/`):**
   - High-resolution editorial scientific illustrations rendered on matching warm parchment (`#FBF8F2`) with fine ink linework and restrained watercolor/gouache washes (evoking vintage botanical/geological plates crossed with modern DK cutaways).
   - **Critical Typography Rule:** All labels, numbers, and leader lines are overlaid cleanly in **vector HTML/SVG** using our exact book fonts (`Inter` / `Inter Tight`), NEVER baked into raster AI imagery — guaranteeing razor-sharp 100% legible text at any PDF zoom level!
3. **Precision Vector Infographics (`assets/diagrams/*.svg`):**
   - Generated reproducibly by Python scripts (`src/diagrams/*.py`) using the exact CSS color tokens (`#7E1F2E`, `#B5893D`, `#1C1A24`, `#FBF8F2`).
   - Includes: Portugal & sub-region locator maps, river-to-summit elevation transects, field-blend grape mosaics, tasting structure meters, aroma-layer diagrams, oak-origin ratio bars, and multi-decade cellar evolution curves.

---

## 7. Automated Build & Visual QA Pipeline

Adapted and refined from the proven HTML → Chromium PDF architecture in `lbecken/books`:

1. **Source Assembly (`src/build.cjs`):**
   - Reads `src/book.json` (ordered parts & page HTML modules).
   - Inlines vector `<include src="@dg/..." />` SVGs and resolves `@img/` and `@ill/` asset paths.
   - Automatically numbers pages, classifies `.left` (verso) and `.right` (recto), stamps part thumb tabs, running folios, and resolves `<a class="ref" href="#id">` cross-references (`see p. N`).
2. **Automated Pre-Flight Layout Audit (Zero-Defect Gate):**
   - Runs headless Chromium via Playwright (`google-chrome`) to measure every single `<article class="page">` before PDF generation.
   - Flags: missing/broken images, horizontal/vertical element overflow outside `.live` (`180 × 264 mm`), overlapping elements, and unintended blank vertical gaps (`>26 mm`).
3. **Digital PDF Export & Viewer Packaging:**
   - Prints vector-crisp A4 PDF (`printBackground: true`, `preferCSSPageSize: true`, `outline: true`, `tagged: true` for accessibility and clickable bookmarks).
   - Post-processes PDF metadata (`src/scripts/pdfmeta.py` via `pikepdf` / fallback) to set `/Title`, `/Author`, `/Subject`, `/Lang (en-GB)`, `/PageLayout /TwoPageRight`, `/PageMode /UseOutlines`, and `DisplayDocTitle`.
4. **Visual Spread Proofing:**
   - Exports high-resolution PNG screenshots of every page and stitched two-page facing spreads (`spread-002-003.png`, `spread-004-005.png`, `spread-006-007.png`) for direct visual inspection before committing.
