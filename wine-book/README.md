# *Reserva*: A Portrait of Portugal in Twelve Great Red Wines

A bespoke, richly illustrated, Dorling Kindersley (DK)-style **132-page digital PDF gift book** exploring Portuguese wine history, native grapes (*castas*), winemaking craft, and twelve benchmark red wines from the **Douro**, **Alentejo**, and **Península de Setúbal** — plus eight curated zero-Merlot discoveries and a practical Netherlands buying & cellaring guide.

## Final Book Snapshot

| Metric | Value |
|---|---|
| **Final PDF** | [`dist/reserva-portuguese-wines.pdf`](dist/reserva-portuguese-wines.pdf) (29.35 MB · 928 universal `/GoTo` internal links · 43 bookmarks · 41 embedded `/Type0` TrueType CIDFonts) |
| **Page Count & Mode** | **132 pages** — Solo Cover (p. 1) + 65 facing spreads (pp. 2–131) + Solo Back Cover (p. 132), configured with `/PageLayout /TwoPageRight` and full interactive PDF `/Outlines` bookmarks |
| **Structure** | Front Matter (pp. 1–7) · Part 1 Portugal (pp. 8–19) · Part 2 The Craft (pp. 20–33) · Part 3 The Douro (pp. 34–65) · Part 4 The Alentejo (pp. 66–97) · Part 5 Península de Setúbal (pp. 98–111) · Part 6 Beyond the Twelve (pp. 112–121) · Part 7 Reference & Back Cover (pp. 122–132) |
| **Twelve Core Monographs** | 6 pages (3 facing spreads) each: *Quinta dos Aciprestes Reserva*, *Quinta do Crasto Reserva Vinhas Velhas*, *Duas Quintas Reserva*, *CARM Grande Reserva*, *Barca Velha*, *Esporão Reserva*, *Quinta do Carmo*, *Marquês de Borba Reserva*, *Herdade dos Grous Reserva*, *Pêra-Manca Tinto*, *Quinta da Bacalhôa*, and *Dona Ermelinda Grande Reserva* |
| **Visual Assets** | Bespoke DK cutaways & editorial plates (`assets/illustrations/`) · 16 verified Wikimedia Commons regional photographs (`assets/images/`, all credited on p. 131) · **62** programmatically generated vector SVG maps, timelines, curves & matrices (`assets/diagrams/`) |
| **Automated Layout Audit** | **PASSED — 0 overflows, 0 overlaps, 0 blank-band warnings (>16 mm), 0 broken images, 0 unresolved cross-references** (84% average fill across 118 audited interior pages) |

## Repository Structure

```text
wine-book/
├── README.md                  # Book overview, metrics, and reproducible build instructions
├── PLAN.md                    # Editorial plan, chapter map, and research narrative
├── DESIGN.md                  # Visual, typographic, grid, cutaway, and PDF design system
├── CHROMIUM_PDF_GUIDE.md      # Chromium/Skia PDF idiosyncrasies (links & variable fonts) & fixes
├── research/                  # Fact-checked research dossiers and producer technical sheets
│   ├── 01-portugal-wine-overview.md
│   ├── 02-grapes-and-winemaking.md
│   ├── 03-douro-wines.md
│   ├── 04-alentejo-setubal-wines.md
│   └── 05-similar-wines-and-nl-market.md
├── assets/
│   ├── images/                # 16 openly licensed regional photographs + credits.json
│   ├── illustrations/         # Bespoke DK open-canvas cutaways & editorial plates
│   └── diagrams/              # 62 vector SVG maps, transects, charts & analytical matrices
├── src/
│   ├── book.json              # Complete 8-part, 132-page manifest
│   ├── build.cjs              # HTML/CSS → Chromium PDF builder + automated layout auditor
│   ├── fonts/static/          # 42 static WOFF2 weights for clean /Type0 CIDFont embedding
│   ├── styles/                # Design tokens, typography, DK components & page templates
│   ├── pages/                 # Modular facing-spread HTML files (00-front through 07-reference)
│   ├── diagrams/              # Reproducible Python SVG generators (parts 1–7)
│   └── scripts/               # Static font instancer, prepress optimizer & PDF GoTo/metadata tool
└── dist/
    └── reserva-portuguese-wines.pdf   # Final complete 132-page digital gift PDF
```

## Reproducible Build

```bash
cd src
npm install
npm run diagrams     # Regenerate all 62 vector SVG maps, timelines & analytical charts
npm run build        # Audit all 132 pages, optimize prepress images & build dist/reserva-portuguese-wines.pdf
npm run preview      # Export signature PNG pages & paired two-page spreads for visual inspection
```
