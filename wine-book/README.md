# *Reserva*: A Portrait of Portugal in Twelve Great Red Wines

A bespoke, richly illustrated, DK-style digital PDF gift book exploring Portuguese wine history, native grapes, winemaking craft, and twelve benchmark red wines from the Douro, Alentejo, and Península de Setúbal — written for an informed dinner-table wine lover living in the Netherlands.

## Repository Structure

```text
wine-book/
├── README.md                  # Project overview and build instructions
├── PLAN.md                    # Complete editorial plan, chapter map, and page budget (~156 pp)
├── DESIGN.md                  # Detailed visual, typographic, grid, cutaway, and PDF specification
├── research/                  # Fact-checked research dossiers and producer technical specs
│   ├── 01-portugal-wine-overview.md
│   ├── 02-grapes-and-winemaking.md
│   ├── 03-douro-wines.md
│   ├── 04-alentejo-setubal-wines.md
│   └── 05-similar-wines-and-nl-market.md
├── assets/
│   ├── images/                # Curated openly licensed photography (credited in colophon)
│   ├── illustrations/         # Bespoke DK-style cutaway artwork
│   └── diagrams/              # Generated vector SVG maps, charts, and technical schematics
├── src/
│   ├── book.json              # Ordered manifest of parts and page files
│   ├── build.cjs              # HTML/CSS → Chromium PDF builder + automated layout verifier
│   ├── fonts/                 # Self-hosted SIL OFL font subsets
│   ├── styles/                # Design tokens, base typography, DK components, page templates
│   ├── pages/                 # Modular facing-spread HTML files
│   ├── diagrams/              # Reproducible Python SVG diagram generators
│   └── scripts/               # PDF metadata/TwoPageRight setter and image prepress helpers
└── dist/
    └── sample-chapter-quinta-do-crasto.pdf   # Built sample chapter preview PDF (8 pages)
```

## Quick Build (Sample Chapter)

```bash
cd src
npm install
npm run diagrams     # Regenerate vector SVG maps and sensory charts
npm run build        # Build dist/sample-chapter-quinta-do-crasto.pdf + layout audit
npm run preview      # Export PNG pages & paired two-page spreads for visual inspection
```
