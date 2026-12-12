# π: The Endless Number: book plan

*A richly illustrated, DK-style book about π, made as a digital PDF for a maths teacher in England who loves Pi Day.*

Working title: **π: The Endless Number**, subtitle *The story of the world's most famous number*.
Other candidates: *Around the Circle*; *3.14159… and Counting*; *The Circle's Secret*.

---

## 1. Vision

- **One number, four thousand years.** The story runs from a Babylonian clay tablet to trillion-digit supercomputers, and from GCSE geometry to Einstein's equations.
- **DK-style, with real mathematics.** Every double page is a self-contained visual story: a big picture, a short standfirst, captioned images, and boxes. Unlike most popular π books, the mathematics is actually done, step by step, in layered "maths boxes".
- **Made for her.** The book is useful in her classroom: level badges follow the English curriculum, every page prints on A4, and a whole part is a Pi Day toolkit of experiments, code and puzzles with answers.
- **Trustworthy.** Every number is computed by a program and every fact is sourced (see `research/`). Myths are labelled as myths.

## 2. Audience and reading levels

The main text is for anyone curious, aged about 12 and up. The maths boxes carry badges:

| Badge | Stage | Typical content |
|---|---|---|
| ● KS3 | ages 11–14 | circumference and area, estimation, simple algebra |
| ■ GCSE | ages 14–16 | Pythagoras, trigonometry, arcs and sectors, sphere and cone volumes |
| ▲ A level | ages 16–18 | radians, small-angle approximations, calculus, sequences and series |
| ◆ Further | A-level Further Maths | complex numbers, Maclaurin series, polar coordinates, further calculus |
| ★ Beyond | university | proofs and ideas explained for the curious (irrationality, Basel problem, curvature) |

## 3. Format

- **A4 portrait** (210 × 297 mm), digital PDF that opens in two-page view (cover on its own, then facing pages).
- Each page also works alone, so a single page can be printed for class.
- About **210 pages**: 10 parts, ~82 content spreads, plus part openers, front matter and reference section.
- British English; dates BCE/CE; "decimals" means digits after the point.
- Every picture is public domain or openly licensed and credited, because the repository is public. No personal details appear anywhere.

## 4. Structure

> The chapter-by-chapter specification is in **section 9**. This is the overview.

| Part | Title | Colour | Spreads |
|---|---|---|---|
| — | Front matter: cover, title, contents, how this book works, introduction | navy | 3 |
| 1 | Meet π | crimson | 5 |
| 2 | The Ancient Hunt (2000 BCE – 500 CE) | ochre | 6 |
| 3 | East and West (200 – 1630) | jade | 7 |
| 4 | The Infinite Revolution (1650 – 1800) | royal blue | 8 |
| 5 | Circle-Squarers and Human Computers (1800 – 1920) | plum | 5 |
| 6 | The Digit Hunters (1945 – today) | circuit green | 6 |
| 7 | The Mathematics of π | vermilion | 17 |
| 8 | π in the Physical World | ocean | 12 |
| 9 | π and People | magenta | 7 |
| 10 | The Pi Day Toolkit | mustard | 9 |
| R | Reference: timeline, formulas, who's who, glossary, 10,000 digits, sources, picture credits, index | slate | 8 |

Each part opens with a **part-opener spread**: a full-colour left page (giant part number, title, introduction, "in this part" list with page numbers) and a full-page picture or artwork on the right.

## 5. Anatomy of a spread

Every content spread is designed individually on a 12-column grid, but uses the same parts:

1. **Kicker**: small coloured label (era, person or theme).
2. **Headline** (Literata ExtraBold, ~31 pt) and **standfirst** (2–3 sentences, the whole story in brief).
3. **Hero visual**: a photograph, artefact or a large computed diagram, with captions or callouts.
4. **Body blocks**: 3–5 short sections with sans-serif subheads, 80–150 words each.
5. **Boxes**, chosen as the topic needs:
   - **THE MATHS**: navy header, graph-paper background, level badges, step-by-step working.
   - **TRY IT**: an activity or experiment you can do in class or at home.
   - **WHO WAS…?**: a circular portrait (every portrait in the book is a circle) with dates, place and one paragraph.
   - **MYTH OR FACT?**: a claim, a stamped verdict (Myth / Fact / Half true) and the evidence.
   - **π FACT**: a one-line surprise on a colour panel.
   - **Big number**, **quotation**, **data table**, **timeline strip**.
6. **Folio**: page number, part name, coloured thumb tab on the outer edge (position = part number).
7. **The endless ribbon**: 150 decimals of π along the foot of every page, continuing through the book (~31,000 decimals in all), with the starting decimal number in colour.

Rules: one idea per spread; every image captioned; every maths box can be skipped; spreads start on left-hand pages; nothing may overflow (the build checks it).

## 6. Design system

- **Type**: Literata (headings and text, variable optical size; has a beautiful Greek π), Inter / Inter Tight (captions, labels, boxes), JetBrains Mono (digits, code, tables), KaTeX (equations). All SIL Open Font License.
- **Colour**: warm paper `#FFFDF9`, ink `#1C2130`, navy `#18233D` for maths boxes and the cover; one accent colour per part (see the table in section 4). The cover art uses all ten part colours.
- **Pictures**: historical portraits and artefacts from Wikimedia Commons and museum open-access collections; science and nature photographs from NASA and Commons; everything else is **original artwork computed for the book**: geometric diagrams, graphs, digit art (π walk, chord diagram), simulations (Buffon's needle, Monte Carlo darts, colliding blocks), the hyperbolic tiling.
- **Diagrams** are drawn by Python scripts into SVG, sized in millimetres and coloured with the part's accent, so they are sharp at any zoom and consistent everywhere.

## 7. Production pipeline (in `src/`)

| Step | Tool | Output |
|---|---|---|
| Digits of π | `scripts/digits.py`: mpmath and Machin's formula, cross-checked | `data/pi-digits.txt` (30,000 decimals) |
| Pictures | `scripts/fetch_images.py` from `assets/images/images.json` (file, licence, credit) | `assets/images/` |
| Diagrams | `diagrams/*.py` (numbers printed for checking) | `assets/diagrams/*.svg` |
| Pages | hand-designed HTML in `pages/<part>/`, with `\( \)` maths | |
| Build | `build.cjs`: KaTeX, page numbers, folios, ribbon, contents, cross-references, layout checks | `build/book.html` |
| PDF | Chromium (Playwright), then pikepdf for metadata and two-page view | `dist/pi.pdf` |
| Review | `node build.cjs --png=4-9` renders pages and spreads as images | `build/png/` |

Commands: `npm install`, `npm run digits`, `npm run diagrams`, `npm run images`, `npm run build`.

## 8. Quality control

- **Facts**: each spread's facts come from `research/` files with sources; disputed claims are flagged as such in the text.
- **Numbers**: no number is typed by hand if it can be computed; each diagram script prints its numbers, and the digits are verified two ways.
- **Maths**: every derivation is checked symbolically or numerically.
- **Layout**: the build reports overflowing text, overlapping blocks, content outside the margins and missing images; every spread is reviewed as a rendered image.
- **Pictures**: licence and credit recorded for each; credits page generated from `images.json`.

## 9. Chapter specifications

*(Being finalised from the research reports in `research/`.)*

## 10. Schedule

| Phase | Content | Pages |
|---|---|---|
| 0 ✔ | Pipeline, design system, sample spreads | 9 |
| 1 | Front matter, Part 1, Part 2 | ~35 |
| 2 | Parts 3–4 | ~35 |
| 3 | Parts 5–6 | ~25 |
| 4 | Part 7 | ~38 |
| 5 | Part 8 | ~26 |
| 6 | Parts 9–10 | ~36 |
| 7 | Reference section, index, picture credits, final proofread | ~16 |

A new PDF is built and pushed at the end of each phase.
