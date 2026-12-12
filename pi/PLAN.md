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

> The chapter-by-chapter specification is in **section 9**. This is the overview: 82 content spreads.

| Part | Title | Colour | Spreads |
|---|---|---|---|
| — | Front matter: cover, title, contents, how this book works, introduction | navy | 3 |
| 1 | Meet π | crimson | 5 |
| 2 | The Ancient Hunt (2000 BCE – 500 CE) | ochre | 6 |
| 3 | East and West (200 – 1630) | jade | 7 |
| 4 | The Infinite Revolution (1650 – 1800) | royal blue | 6 |
| 5 | Circle-Squarers and Human Computers (1800 – 1920) | plum | 5 |
| 6 | The Digit Hunters (1945 – today) | circuit green | 7 |
| 7 | The Mathematics of π | vermilion | 18 |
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

Each entry gives the story, the pictures and diagrams, the maths boxes with their levels, the other boxes, and the research sections the facts come from (`research/01` history, `02` pictures, `03` maths and physics, `04` culture, nature and activities). "(built)" marks spreads already in the PDF.

### Part 1 · Meet π (crimson)

*Opener art:* a photograph-style grid of everyday circles (wheel, coin, clock, pizza, Moon), drawn as clean vector silhouettes, each labelled with its measured C ÷ d.

**1.1 Circles all around us.** (built) Why circles matter: the 5,150-year-old Ljubljana wheel (the oldest known), compasses, the Pantheon's oculus, Stonehenge (a ring, not a true circle), the London Eye. Then a twist: *round is not the same as circular*. The 20p and 50p are curves of constant width, and by Barbier's theorem their edge is exactly π × width, like a circle's; manhole covers and the Reuleaux triangle.
- *Visuals:* photos (Pantheon, Stonehenge, compasses); the Reuleaux triangle construction (drawn); the 50p's edge computed (width to be checked with the Royal Mint).
- *Maths* [GCSE] constructing a Reuleaux triangle; [Beyond] Barbier's theorem.
- *Boxes:* Try it: roll a book on three 50p coins. Myth or fact: "only circles roll smoothly".

**1.2 What is π?** (built) The definition C ÷ d, and the experiment of measuring cans, plates, wheels. Why we can never measure π exactly, only better and better.
- *Visuals:* "the measuring table": 8 household objects with measured C, d and C ÷ d (realistic errors), plotted as C against d with the line of slope π; a wheel rolled one turn (its track is π diameters long).
- *Maths* [KS3] C = πd = 2πr; [GCSE] gradient of the line of best fit; percentage error.
- *Boxes:* Try it: the can-and-string experiment (full version in Part 10). π fact: a wheel rolls just over 3 diameters per turn.

**1.3 One number for every circle.** (built) All circles are scaled copies of each other (similarity), so the ratio cannot change. Euclid proved the area version (*Elements* XII.2) with the method of exhaustion.
- *Visuals:* nested circles and their hexagons scaling from a centre; "zoom" diagram showing C and d both doubling.
- *Maths* [GCSE] similar shapes: lengths scale by k, areas by k²; [A level] why "C ∝ d" and "A ∝ r²" have the *same* constant (Archimedes' triangle, link to 2.5).
- *Boxes:* Myth or fact: "π is the same in every universe" (link to 7.17).

**1.4 How big is a circle?** (built) A = πr², shown two ways: pizza slices rearranged into a near-rectangle (r by πr), and onion rings unrolled into a triangle (Archimedes, Proposition 1).
- *Visuals:* 8, 16, 32-slice rearrangements in a row (computed); rings-to-triangle diagram; area of a 12-inch pizza vs two 8-inch pizzas.
- *Maths* [KS3] A = πr²; [GCSE] sectors and arcs; [A level] the limit argument; area as ∫ 2πr dr.
- *Boxes:* Try it: counting squares inside a circle on graph paper (Gauss circle, link 7.11). Puzzle: the 18-inch pizza vs two 12-inch pizzas.

**1.5 A number that never ends.** (built) Kinds of numbers: whole, fraction (rational), irrational (√2 proof sketch), transcendental. π's decimals never end and never repeat; famous approximations 3, 22/7, 3.14, 355/113.
- *Visuals:* the "number family" nested-sets diagram; a number line zooming in five times on π; the first 100 decimals as coloured squares.
- *Maths* [KS3] recurring decimals are fractions; [GCSE] proof that √2 is irrational; [A level/Beyond] statement of π's irrationality (proof in 7.14) and transcendence (5.2).
- *Boxes:* π fact: we know more than 300 trillion decimals. Myth: "π = 22/7".

### Part 2 · The Ancient Hunt, 2000 BCE – 500 CE (ochre)

*Opener art:* the Rhind Mathematical Papyrus (free 750 px scan, used at modest size on a papyrus-tinted page), with a translation of Problem 50 set beside it.

**2.1 Clay and papyrus.** (built) The first values of π: Old Babylonian scribes used π = 3 (area = C²/12, "0;5"); the Susa tablet TMS 3 (Louvre Sb 13089) gives 3⅛ via a hexagon; Ahmes' Rhind Papyrus (copied c. 1550 BCE from a text of c. 1850 BCE; British Museum EA 10057–8) squares a circle as (8/9 d)², giving 256/81 ≈ 3.1605. Problem 48's octagon is a modern reconstruction (flagged).
- *Visuals:* Rhind papyrus scan; the 9 × 9 square with the octagon (drawn); a hexagon-in-circle drawing for the Susa ratio 24/25 (no free photo of the tablet); YBC 7289 photo (CC0) to show what a tablet looks like.
- *Maths* [KS3] (8/9 × 9)² = 64 vs π × 4.5²; [GCSE] percentage errors; [GCSE] sexagesimal 0;57,36 = 24/25.
- *Boxes:* Who was Ahmes. Try it: Egyptian method for a circle of diameter 9. Sources: 01 §2.

**2.2 "Thirty cubits round".** (built) π = 3 in practice: Babylon, early China (*Nine Chapters*) and 1 Kings 7:23 / 2 Chronicles 4:2 (the molten sea). Maimonides (c. 1168): the true ratio "cannot be known precisely". The qav/qaveh 111/106 "code" is first documented only in 1962 (Munk).
- *Visuals:* reconstruction drawing of the bronze basin with inner and outer diameters; quotation panel (KJV).
- *Maths* [KS3] what diameter is consistent with C = 30 at π = 3.14159 (9.55 cubits); [GCSE] thickness argument.
- *Boxes:* Myth or fact: "The Bible says π = 3" (half true: round numbers, not a definition). Myth: the gematria secret code. Sources: 01 §3.

**2.3 The Greeks and the method of exhaustion.** (built) Antiphon and Bryson squeezing the circle with polygons; Hippocrates of Chios squares his lunes (c. 440 BCE), the first curved area found exactly; Anaxagoras squaring the circle in prison (Plutarch); Euclid XII.2.
- *Visuals:* the lunes of Hippocrates (drawn, with equal shaded areas); polygons doubling inside a circle; Byrne's colour Euclid page.
- *Maths* [GCSE] the lune proof with Pythagoras; [A level] exhaustion as an early limit. Sources: 01 §5.1–5.3.

**2.4 Archimedes of Syracuse.** (built) The man: Syracuse, levers and the Archimedes screw, war machines, the bath story (legend, label it), the Roman siege of 212 BCE; "Do not disturb my circles" is a later invention (oldest form: Valerius Maximus); the Archimedes Palimpsest (Walters Art Museum, CC BY scans).
- *Visuals:* Fetti portrait; Palimpsest page; drawing of an Archimedes screw; map of Syracuse.
- *Boxes:* Myth or fact: his last words; Eureka. Sources: 01 §5.4–5.7.

**2.5 Trapping π: the 96-sided polygon.** (built)

**2.6 The sphere, the cylinder and the lost tomb.** (built) *On the Sphere and Cylinder*: sphere = ⅔ of its cylinder in both volume and surface; the tomb with sphere and cylinder found overgrown by Cicero in 75 BCE (*Tusculan Disputations*); then Heron and Ptolemy (377/120 = 3;8,30 = 3.14167).
- *Visuals:* sphere in cylinder (drawn, 3-D); Benjamin West's or Barbotti's "Cicero discovering the tomb of Archimedes" (PD); the 3 : 2 ratios as stacked bars.
- *Maths* [GCSE] V and A of sphere vs cylinder, ratio 2 : 3; [A level] the hat-box idea (full treatment in 7.3). Sources: 01 §5.5, 5.8–5.9.

### Part 3 · East and West, 200 – 1630 (jade)

*Opener art:* the Ulugh Beg madrasa / observatory in Samarkand (photo, CC).

**3.1 Liu Hui cuts and cuts again.** China's early 3, Liu Xin 3.1547, Zhang Heng √10 and 92/29 (the popular "730/232" is doubtful), Wang Fan 142/45; Liu Hui (263 CE) doubles from a hexagon to 192 and 3,072 sides using areas, with his clever inequality that brackets π from the inside only.
- *Visuals:* Liu Hui's area diagram (drawn; no portrait exists); table of Chinese values; a page of the *Nine Chapters* if a free scan exists.
- *Maths* [GCSE] Pythagoras step for doubling; [A level] Liu Hui's inequality. Sources: 01 §6.1–6.5; 03 §G4.

**3.2 Zu Chongzhi and 355/113.** 3.1415926 < π < 3.1415927 (c. 480), the "close ratio" 355/113 and the "rough ratio" 22/7; the lost book *Zhui Shu*; the record lasted about 900 years until al-Kashi; 355/113 was rediscovered in Europe (Otho 1573, Anthonisz/Metius).
- *Visuals:* statue/memorial photo (manifest); a number-line zoom showing 355/113 against π; the lunar crater and asteroid named after him.
- *Maths* [GCSE] fractions and errors; [A level] why 355/113 is so good (forward to 7.12). Sources: 01 §6.6, 8.2.

**3.3 India: altars, astronomers and Aryabhata.** Śulba Sūtras' altar geometry; Āryabhaṭa (499 CE) gives 62832/20000 = 3.1416 and calls it "approximate" (āsanna); Brahmagupta's √10.
- *Visuals:* the IUCAA Aryabhata statue (photo, CC); altar diagram from the Śulba Sūtras (drawn).
- *Maths* [KS3] 62832/20000 as a decimal; [GCSE] why √10 is too big. Sources: 01 §4.1–4.3.

**3.4 Mādhava and the first infinite series.** Mādhava of Saṅgamagrāma (c. 1340–1425) in Kerala finds π/4 = 1 − ⅓ + ⅕ − …, two and a half centuries before Gregory and Leibniz, plus "end corrections" that make it practical; his value 2,827,433,388,233 / 9 × 10¹¹ (10 decimals by truncation); Nīlakaṇṭha (1501) and the *Yuktibhāṣā* proofs.
- *Visuals:* Kerala map; convergence chart with and without Mādhava's correction (computed); a palm-leaf manuscript photo if free.
- *Maths* [A level] partial sums; [Further] the correction term. Sources: 01 §4.4–4.6; 03 §A1.

**3.5 al-Kāshī's sixteen decimals.** Baghdad to Samarkand: al-Khwārizmī's three values, al-Bīrūnī's remark that π is irrational, Jamshīd al-Kāshī's *Treatise on the Circumference* (1424): a 3 × 2²⁸-gon (805,306,368 sides) and 16 decimals, in sexagesimal and decimal; Ulugh Beg's observatory.
- *Visuals:* Samarkand photos; the sexagesimal and decimal forms side by side; "how big is that polygon" graphic (if the circle were the Earth, each side would be about 5 cm; computed).
- *Maths* [GCSE] place value in base 60. Sources: 01 §7.

**3.6 Viète's infinite formula.** François Viète (1593): the 393,216-gon and the first infinite product in mathematics, 2/π = √½ · √(½ + ½√½) · …; van Roomen's 2³⁰-gon (16 decimals).
- *Visuals:* the nested square roots as a "tower"; Viète portrait (PD).
- *Maths* [A level] derivation from repeated half-angle doubling; convergence table. Sources: 01 §8.3–8.4; 03 §G5.

**3.7 Ludolph van Ceulen's gravestone.** The Leiden fencing master who spent his life on polygons: 20 decimals (1596, *Van den Circkel*), then 35; his widow published the rest; the original stone was lost around 1800 and a 975 kg replica was unveiled in the Pieterskerk on 5 July 2000; "Ludolph's number" in German; Snell's improvement, Grienberger's 39 decimals (1630) and Huygens' 60-gon trick, the last great polygon records. (A Dutch chapter for an Escher lover: Leiden is 20 minutes from The Hague.)
- *Visuals:* Pieterskerk replica stone (CC BY-SA); 1596 title page with his portrait (Rijksmuseum, CC0); map: Leiden – The Hague.
- *Maths* [GCSE] how many sides for 35 decimals (2⁶² sides); [A level] Snell/Huygens acceleration in brief. Sources: 01 §8.5–8.8; 04 §5.

### Part 4 · The Infinite Revolution, 1650 – 1800 (royal blue)

*Opener art:* Euler's 1753 Handmann portrait (PD) on blue, with his formulas in white.

**4.1 Wallis and Brouncker.** John Wallis's *Arithmetica Infinitorum* (1656): π/2 = (2·2·4·4·6·6…)/(1·3·3·5·5·7…); Lord Brouncker's continued fraction; Wallis's feud with Thomas Hobbes the circle-squarer.
- *Visuals:* Wallis portrait (check NPG claim; use a PD engraving); the product's partial values zig-zagging to π/2 (computed).
- *Maths* [A level] partial products; [Further] derivation from ∫ sinⁿx dx. Sources: 01 §9; 03 §A4.

**4.2 Calculus arrives: Gregory, Leibniz and Newton.** Gregory's arctan series (1671), Leibniz's series (1674, printed 1682), Newton's 1665–66 calculation of π to 15 places from a circle segment. Newton's famous "ashamed to tell you to how many figures" was about logarithms, not π (correct it).
- *Visuals:* portraits (Kneller's Newton, PD); Newton's construction (drawn); timeline Mādhava → Gregory → Leibniz.
- *Maths* [A level] binomial series for √(1 − x²); [Further] arctan series by integrating 1/(1 + x²). Sources: 01 §9.1–9.6; 03 §A1.

**4.3 Machin's hundred digits, and a name: π.** John Machin's formula π/4 = 4 arctan ⅕ − arctan 1/239 (1706), the workhorse for 250 years; William Jones prints π for the ratio on pp. 243 and 263 of *Synopsis Palmariorum Matheseos* (1706); Oughtred's and Barrow's earlier π/δ; de Lagny's 127 decimals (112 right); Takebe's 41 decimals in Japan (1722).
- *Visuals:* the 1706 page with the first π (scan); Hogarth's portrait of William Jones (not "The Jones Family", which shows a different family).
- *Maths* [Further] Machin's formula via (5 + i)⁴ / (239 + i); why it converges fast. Sources: 01 §9.7–9.13; 03 §A2.

**4.4 Euler, the master.** Leonhard Euler adopts π (1736–1748) and makes it standard; his notation (e, i, f(x), Σ); dozens of π formulas; his 1779 digit formulas that were noticed only in 2023; blind for his last 17 years yet still productive.
- *Visuals:* Handmann portrait; *Introductio* title page; gallery of Euler's π formulas.
- *Maths* [A level] Euler's arctan formula π/4 = arctan ½ + arctan ⅓. Sources: 01 §9.10; 03 §A3.

**4.5 The Basel problem.** 1 + ¼ + ⅑ + 1/16 + … = π²/6 (1734/35): the problem that defeated the Bernoullis; Euler's daring sine-product argument and why it was later made rigorous.
- *Visuals:* squares of area 1/n² stacked into a staircase that approaches π²/6; partial sums chart.
- *Maths* [Further] the heuristic; [Beyond] a rigorous proof sketch. Sources: 01 §9.11; 03 §A5–A6.

**4.6 Lambert: π is not a fraction.** Johann Lambert's continued fraction for tan x, read 1767, printed 1768 (in the volume labelled 1761); Legendre adds π² irrational (1794); al-Bīrūnī and Maimonides had suspected it centuries before; Vega's 126/136 digits (1789/94).
- *Visuals:* Lambert portrait; the continued fraction "tower".
- *Maths* [Beyond] idea of Lambert's proof (full modern proof in 7.14). Sources: 01 §9.15–9.17.

### Part 5 · Circle-Squarers and Human Computers, 1800 – 1920 (plum)

*Opener art:* the 1897 Indiana House Bill 246 text (PD) set against the Indiana Statehouse (photo).

**5.1 Squaring the circle.** The 2,000-year quest to draw, with ruler and compasses only, a square equal to a circle: Anaxagoras, Aristophanes' *Birds* (414 BCE), Hobbes v. Wallis, the Paris Academy's 1775 refusal to read any more attempts, De Morgan's *Budget of Paradoxes*.
- *Visuals:* the classic construction rules (ruler, compasses) shown step by step; Kochański's and Ramanujan's near-misses (drawn, with their errors).
- *Maths* [GCSE] constructions; [A level] Kochański's approximation error. Sources: 01 §10; 03 §G10–G11.

**5.2 Lindemann ends the quest.** Hermite proves e transcendental (1873); Lindemann proves π transcendental (1882), so squaring the circle is impossible; what "constructible numbers" are.
- *Visuals:* Lindemann photo (small); "the constructible world" diagram (lengths built from square roots).
- *Maths* [A level] constructible lengths; [Beyond] why transcendence blocks the construction. Sources: 01 §9.21–9.22; 03 §G10.

**5.3 Human computers.** Zacharias Dase (200 decimals in two months, 1844), Rutherford and Clausen; William Shanks, whose slip in spring 1853 at the 530th place of arctan(1/5) spoiled π from the 528th decimal, then 707 decimals (1873); Ferguson's desk calculator finds the error (1944–46); the Salle π in Paris's Palais de la Découverte showed Shanks's digits (1937), corrected 1949.
- *Visuals:* a page of hand calculation (recreated); the 707 digits with the wrong ones in red (computed); Palais de la Découverte (photo if free).
- *Maths* [GCSE] how one wrong digit spreads; [A level] Machin-type formulas by hand. Sources: 01 §9.18–9.20.

**5.4 The Indiana Pi Bill.** House Bill 246 (1897): Edwin Goodwin's "new mathematical truth", passed 67–0 on 5 February, saved by Professor C. A. Waldo, postponed indefinitely on 12 February; the bill never says "pi" and implies several values (3.2 and others).
- *Visuals:* the bill's text (PD), the Statehouse, a "values implied" panel.
- *Maths* [KS3] which π does each sentence imply? Sources: 01 §10.6.

**5.5 Ramanujan.** From Kumbakonam to Cambridge: the 1913 letter to Hardy, the 1914 paper with 17 series for 1/π, the 1103/9801 series (8 digits per term), his approximations, his death in 1920 at 32; Gosper's 17 million digits (1985) with his series.
- *Visuals:* Ramanujan passport photo (PD); Trinity College photo; the 1914 paper page (PD).
- *Maths* [A level] terms and digits per term; [Beyond] what a modular equation is, in words. Sources: 01 §11; 03 §A12, G11.

### Part 6 · The Digit Hunters, 1945 – today (circuit green)

*Opener art:* ENIAC, US Army photograph (PD), full bleed.

**6.1 ENIAC, 1949.** 2,037 decimals in 70 hours over a Labour Day weekend; Reitwiesner, Metropolis and von Neumann; Machin's formula on punched cards.
- *Visuals:* ENIAC photos; a punched card (drawn); "70 hours then, less than a millisecond now" comparison.
- *Maths* [GCSE] standard form for operations per second. Sources: 01 §12.

**6.2 The million-digit race.** NORC 1954, Genuys 1958, Shanks & Wrench 1961 (100,265, IBM 7090), Guilloud & Bouyer 1973 (1 million, CDC 7600), Kanada's records into the billions.
- *Visuals:* a log-scale chart of the record from 1949 to 2025 (computed from the research table): a straight line that shows exponential growth; machine photos.
- *Maths* [GCSE/A level] logarithmic scales, doubling time. Sources: 01 §12.

**6.3 The Chudnovsky brothers.** Their 1988 formula (14 digits per term), the homemade supercomputer in a New York flat, a billion digits in 1989.
- *Visuals:* the Chudnovsky series typeset large; digits-per-term chart against Machin and Ramanujan. (No free photo: drawn illustration.)
- *Maths* [A level] why more digits per term matters. Sources: 01 §12–13; 03 §A12.

**6.4 Faster and faster.** The arithmetic–geometric mean (Gauss–Legendre, Salamin–Brent 1976): each step doubles the correct digits; the Borweins' quartic algorithm; FFT multiplication.
- *Visuals:* AGM table (computed: 1, 4, 19, 41, 84… correct digits); multiplication "by FFT" sketched as waves.
- *Maths* [A level] arithmetic and geometric means; [Beyond] quadratic convergence. Sources: 01 §13; 03 §A11.

**6.5 One digit at a time.** The BBP formula (1995), found by computer search (PSLQ): compute the millionth hexadecimal digit of π without the ones before it (26C65E52…); Euler's 1779 formulas that could do something similar; how BBP checks record calculations.
- *Visuals:* the hex digits strip; "jump to position n" diagram.
- *Maths* [Further] the BBP sum; [Beyond] the digit-extraction trick. Sources: 01 §13; 03 §A13.

**6.6 Trillions.** Bellard on a desktop PC (2009, 2.7 trillion), Kondo and Yee with y-cruncher, Iwao and Google (31.4T in 2019, 100T in 2022), StorageReview, Linus Media Group and KIOXIA (300T, 2025), the current record 314 trillion decimals (StorageReview, finished November 2025, Guinness-certified). How it is done: storage, error checking, verification.
- *Visuals:* "if printed" graphics (stack height, page count, computed); record chart extended to today.
- *Maths* [GCSE] standard form; storage bytes per digit. Sources: 01 §12.

**6.7 How many digits do we need?** NASA JPL uses 15 decimals; Voyager 1 is one light-day away since 18 November 2026, and 15 decimals give its circle to 1.24 cm; 37 decimals give the observable universe's circumference to the width of a hydrogen atom.
- *Visuals:* Voyager image (NASA, PD); a circle-of-the-universe graphic with a hydrogen atom "error bar".
- *Maths* [KS3/GCSE] error = 2r × error in π, standard form. Sources: 03 §P11.

### Part 7 · The Mathematics of π (vermilion)

*Opener art:* the π walk of 10,000 decimals (done).

**7.1 Radians: measuring angles with π.** Why mathematicians measure angles by arc length; 1 radian ≈ 57.30°, half a turn = π, a full turn = 2π. James Thomson's 1873 name, Roger Cotes's earlier idea.
- *Visuals:* a radian wedge (arc = radius) wrapped round a circle 6.28 times; degrees vs radians dial; why sin x ≈ x for small x (graph).
- *Maths* [A level] arc s = rθ, sector ½r²θ; small-angle approximations; [A level] why d/dx sin x = cos x only in radians.
- *Boxes:* Try it: wrap a string of one radius around a plate. Sources: 03 §G12–G13.

**7.2 From circles to waves.** Sine and cosine as the shadow of a point going round a circle; every repeating wave (sound, tides, a Ferris wheel, alternating current) has a 2π in it.
- *Visuals:* a circle "unrolling" into a sine curve; Ferris-wheel height graph; superposed waves.
- *Maths* [GCSE] trig graphs; [A level] period 2π/ω, sin² + cos² = 1, derivative of sin; [Further] simple harmonic motion.
- *Boxes:* Try it: graph the height of a bicycle valve as the wheel turns.

**7.3 Spheres, cones and doughnuts.** Archimedes' "hat-box" theorem (a sphere and its cylinder have the same area slice by slice), the 2 : 3 volume ratio, Pappus's theorem for the torus.
- *Visuals:* sphere in cylinder with matching bands; a formula gallery card for sphere, cone, cylinder, torus; orange-peel photograph-style drawing.
- *Maths* [GCSE] V = 4⁄3πr³, A = 4πr², cone ⅓πr²h; [A level] volumes of revolution by integration (Further); [Further] torus by Pappus, V = 2π²Rr².
- *Boxes:* Try it: peel an orange and fill circles with the peel (4 circles). Sources: 03 §G6.

**7.4 The ellipse problem.** Area πab is easy; the perimeter has no simple formula. Ramanujan's two approximations and their astonishing accuracy; planetary orbits are ellipses.
- *Visuals:* gardener's ellipse (two pins and string); error table for Ramanujan I and II; Earth's and Halley's orbits to scale.
- *Maths* [GCSE] area by stretching a circle; [A level] parametric ellipse; [Beyond] elliptic integral, why "no elementary formula".
- *Boxes:* Try it: draw an ellipse with pins and string. Sources: 03 §G7.

**7.5 Calculus meets the circle.** π from areas and lengths: ∫√(1 − x²) dx = π/4, ∫ dx/(1 + x²) = π/4, arc length; Riemann rectangles approaching the quarter circle.
- *Visuals:* quarter circle with rectangles (n = 4, 16, 64, computed areas); the arctan curve levelling off at π/2.
- *Maths* [A level] integration by substitution x = sin θ; [Further] inverse trig integrals, arc length.
- *Boxes:* Who was: Isaac Newton (short; full story 4.2).

**7.6 The great series race.** Every method in Parts 3–6 side by side: digits gained per step for Leibniz, Nilakantha, Machin, Euler, Ramanujan, Chudnovsky and the AGM (which doubles the digits each time).
- *Visuals:* the "race" chart (correct digits vs number of terms, log scale), computed; a summary card per formula with its page reference.
- *Maths* [A level] convergence and error terms; [Further] why Machin converges fast (powers of 1/5 and 1/239). Sources: 03 §A1–A3, A11–A12.

**7.7 The bell curve.** π in the normal distribution: heights, exam marks, measurement errors. The Gaussian integral ∫e^(−x²)dx = √π, by the famous polar-coordinates trick.
- *Visuals:* a Galton board (drawn, with a simulated 1,000-ball histogram); a bell curve with 1/√(2π) at its peak; the 2-D "hill" whose volume gives π.
- *Maths* [A level] the normal distribution N(μ, σ²); [Beyond] the polar-coordinates proof, step by step. Sources: 03 §A7, N9.

**7.8 π in factorials.** Stirling's formula n! ≈ √(2πn)(n/e)ⁿ: why π appears in counting, and the link to Wallis's product.
- *Visuals:* table of n!, Stirling's value and % error (computed); a staircase of ln n! against the integral.
- *Maths* [A level] factorials, logs; [Beyond] the Wallis link, sketch. Sources: 03 §A8.

**7.9 The most beautiful equation.** e^(iπ) + 1 = 0: complex numbers as points, multiplication as rotation, Euler's formula, the roots of unity as a regular polygon.
- *Visuals:* the complex plane with e^(iθ) going round the unit circle; (1 + iπ/n)ⁿ spiralling to −1 for n = 1, 2, 4, …, 64 (computed); roots of unity as polygons.
- *Maths* [Further] Euler's formula from Maclaurin series, roots of unity, de Moivre. Sources: 03 §A9.

**7.10 Building waves from circles.** Fourier: any repeating signal is a sum of circles going round at different speeds; the square wave's series gives 1 − 1⁄3 + 1⁄5 − … = π/4.
- *Visuals:* square wave built from 1, 3, 10, 50 terms; "epicycles" drawing; musical note spectrum.
- *Maths* [Further] Fourier coefficients (sketch); [Beyond] Parseval gives π²/8 and the Basel sum. Sources: 03 §A10.

**7.11 π among the whole numbers.** Two random numbers share no factor with probability 6/π²; counting grid points inside a circle (Gauss circle problem); the Leibniz series hidden in sums of two squares.
- *Visuals:* the 40 × 40 coprime grid with its rays; lattice points in a circle of radius 10, 20, 40 (counts computed).
- *Maths* [A level] Euler product heuristic; [Beyond] Möbius inclusion–exclusion. Sources: 03 §N6, G8.

**7.12 Why 355/113 is so good.** Continued fractions [3; 7, 15, 1, 292, …]: the "best" fractions for π, why the big 292 makes 355/113 so accurate, and how irrational π is (irrationality measure).
- *Visuals:* staircase of convergents on a number line with errors; continued-fraction "tower".
- *Maths* [GCSE] fractions and errors; [A level] Euclid's algorithm; [Beyond] best approximation theorem. Sources: 03 §N3–N4.

**7.13 Is π normal?** Do all digits turn up equally often? Digit counts in a million decimals (χ² = 5.51), runs (six 9s at decimal 762, seven 3s at 710,100), the 63% chance your birthday is in the first million digits. The Feynman-point story is apocryphal (Hofstadter 1985).
- *Visuals:* digit-count bar chart (axis 99,000–101,000, clearly labelled); a strip of decimals 750–775 with the six 9s highlighted; "find your birthday" chart.
- *Maths* [GCSE] frequency and probability; [A level] chi-square idea; [Beyond] definitions of normality, what is unknown. Sources: 03 §N5, N2.

**7.14 Deep dive: π is irrational.** Ivan Niven's one-page proof (1947), laid out across a whole spread in numbered steps with margin notes.
- *Visuals:* graph of the Niven polynomial f(x) = xⁿ(π − x)ⁿ/n! shrinking as n grows.
- *Maths* [Further/Beyond] the full proof. Sources: 03 §N1.

**7.15 π by chance.** Buffon's needle (1777) with Barbier's no-calculus "noodle" proof, Monte Carlo darts, why each extra decimal costs 100× more throws, and Lazzarini's too-good-to-be-true 1901 result.
- *Visuals:* simulated floorboards with 100 needles (crossings in colour); darts in a quarter circle; the error-vs-throws chart.
- *Maths* [KS3] probability; [A level] the integral derivation; binomial standard error. Sources: 03 §N7–N8.

**7.16 π where you least expect it.** The Mandelbrot set's neck counts 3, 31, 314, 3141…; colliding blocks clack 31, 314, 3141 times; Wallis's product inside the hydrogen atom.
- *Visuals:* Mandelbrot set rendered for the book with the neck zoom; the blocks and their phase-space circle; the clack table.
- *Maths* [A level] the blocks via momentum and energy (inscribed angle theorem); [Beyond] the arctan in the Mandelbrot escape count. Sources: 03 §S1–S3.

**7.17 Is π always 3.14159…?** (sample spread, built) Circles on a sphere, the hyperbolic plane (Escher's *Circle Limit*), taxicab π = 4, the p-norm family with π the smallest.

**7.18 Fake proofs and the τ debate.** The "π = 4" staircase and "π = 2" semicircle paradoxes and why they fail; τ = 2π and its supporters (Palais 2001, Hartl 2010).
- *Visuals:* the staircase sequence converging to a circle; half-circles shrinking to a diameter; a τ vs π scorecard.
- *Maths* [A level] limits of lengths vs limits of curves. Sources: 03 §S4, S6.
### Part 8 · π in the Physical World (ocean)

*Opener art:* NASA's Blue Marble or Cassini's Saturn (PD), full bleed.

**8.1 Pendulums and clocks.** T = 2π√(L/g): Galileo, Huygens' pendulum clock (1656), Big Ben, Foucault (1851); the exact period for big swings uses the AGM.
- *Visuals:* Foucault pendulum at the Panthéon (photo); period-vs-length chart (computed); a 1 m "seconds pendulum".
- *Maths* [A level Physics] SHM; [Beyond] the AGM period. Try it: measure g (or π) with a pendulum. Sources: 03 §P1.

**8.2 Going round: orbits.** ω = 2πf; Kepler's third law T² = 4π²a³/(GM) for a circular orbit; the ISS's 92-minute lap; why satellites stay up.
- *Visuals:* NASA ISS photo; orbit diagram; planets' T² vs a³ straight line (computed).
- *Maths* [A level] circular motion; derivation of Kepler III. Sources: 03 §P2–P3.

**8.3 Waves, sound and the mains.** k = 2π/λ and ω = 2πf; the UK's 50 Hz mains (ω = 100π); musical notes and their frequencies.
- *Visuals:* oscilloscope-style traces (computed); a piano keyboard with frequencies.
- *Maths* [A level] sinusoidal models. Sources: 03 §P4.

**8.4 The 4π of space.** Why 4π appears in inverse-square laws: light, sound, gravity and Coulomb's law (1/4πε₀) spread over the surface of a sphere; Gauss's law; μ₀ = 4π × 10⁻⁷ until 2019, now measured.
- *Visuals:* light spreading through growing spheres (drawn); "brightness at 1, 2, 3 m" squares.
- *Maths* [GCSE] inverse square; [A level Physics] field strength; [Beyond] Gauss's law. Sources: 03 §P5.

**8.5 Quantum π.** ħ = h/2π, Heisenberg's Δx·Δp ≥ ħ/2, the hydrogen atom, and Wallis's product inside it (cross-reference 7.16).
- *Visuals:* hydrogen orbitals rendered for the book (computed densities).
- *Maths* [A level Physics] photon energy; [Beyond] where the 2π comes from. Sources: 03 §P6, S3.

**8.6 Einstein's 8π.** The field equations G = 8πG/c⁴ T; black holes (horizon area 4πr²); gravitational waves; the first image of a black hole (EHT 2019, CC BY 4.0).
- *Visuals:* EHT image of M87*; space-time "trampoline" grid (drawn).
- *Maths* [Beyond] the equation explained in words; [A level] Schwarzschild radius 2GM/c². Sources: 03 §P7.

**8.7 Heat and light.** The Stefan–Boltzmann constant σ = 2π⁵k⁴/(15c²h³): how hot the Sun's surface is, worked out from its brightness; black-body curves.
- *Visuals:* NASA SDO image of the Sun; black-body curves for 3,000 K, 5,800 K, 10,000 K (computed).
- *Maths* [A level Physics] P = σAT⁴ with A = 4πR². Sources: 03 §P8.

**8.8 Engineering with π.** Wheels and gears (bicycle "gear inches"), the speedometer, pipes, cans and tanks (the circle holds most), Stokes' drag 6πηrv (falling-ball viscometer, mist droplets), domes.
- *Visuals:* bicycle drivetrain diagram; falling-ball experiment drawing.
- *Maths* [GCSE] gear ratios and distance per turn; [A level] terminal velocity. Sources: 03 §P9.

**8.9 Eratosthenes measures the Earth.** c. 240 BCE: shadows at Syene and Alexandria differ by 1/50 of a circle, so the Earth's circumference is 50 × 5,000 stadia; how accurate it was depends on the stadion.
- *Visuals:* sun-rays-and-wells diagram (drawn); map of Egypt.
- *Maths* [GCSE] angles in parallel lines and arc length. Try it: twin with another school to repeat the experiment. Sources: 03 §P10.

**8.10 Why nature loves circles.** Bubbles and droplets (surface tension, minimal surfaces), raindrops (spheres and "burger buns", never teardrops), planets and stars (the Sun's diameters differ by about 10 km in 1.4 million), ripples, tree rings, eyes.
- *Visuals:* photos: bubbles, ripples, tree rings, iris, Saturn, the Sun; raindrop shapes by size (drawn from USGS).
- *Maths* [GCSE] surface area to volume. Sources: 04 §1.1–1.2.

**8.11 Rivers and the bell curve.** Do rivers meander by π? (A 1996 model said yes; 258 real rivers average about 1.94.) The bell curve in biology (heights, measurement errors).
- *Visuals:* NASA Landsat meanders photo; sinuosity measured on it; height histogram with a normal curve.
- *Boxes:* Myth or fact: "rivers are π" (myth for real rivers). Sources: 04 §1.3–1.4.

**8.12 Myths and false sightings.** The Great Pyramid's "π" (a side effect of its slope, which also "encodes" √φ), sunflowers (golden angle), "π in your DNA", π-shaped coincidences, and how to test a claim.
- *Visuals:* Great Pyramid photo with its seked triangle; sunflower photo with golden-angle overlay.
- *Maths* [GCSE] the pyramid ratio from the seked. Sources: 04 §1.5.

### Part 9 · π and People (magenta)

*Opener art:* photo of Pi Day pies (CC) or Ken Lum's *Pi* in Vienna (CC0).

**9.1 Pi Day.** Larry Shaw and the Exploratorium (1988), the brass Pi Shrine, US House Resolution 224 (2009), UNESCO's International Day of Mathematics (since 2020; themes 2020–2027), Einstein born 14 March 1879, Hawking died 14 March 2018, MIT's 6:28 pm decisions, Princeton's look-alike contest; in Britain 14 March is 14/3, so 22 July (22/7) has a claim too.
- *Visuals:* world map of celebrations; IDM themes timeline; Exploratorium photo (check licence).
- *Boxes:* π fact: 3/14/15 9:26:53. Sources: 04 §2.

**9.2 Memory champions.** Records over time (Lu Chao 67,890; Rajveer Meena 70,000, the Guinness record; Sharma's 70,030 on the Pi World Ranking List; Haraguchi's unverified 100,000), techniques (memory palace, major system), the Bristol 10-year-old (Guinness, 2025).
- *Visuals:* records chart; a memory-palace drawing.
- *Boxes:* Try it: learn the first 20 decimals with a story. Sources: 04 §3.1–3.2.

**9.3 Poems that count.** Piems where word lengths are digits: "How I want a drink…" (traditionally Jeans; flagged), English, French, German and Spanish verses, and a Dutch one that needs "ij" to count as one letter; Mike Keith's *Cadaeic Cadenza* and *Not A Wake*; the piku.
- *Visuals:* each piem with digits printed under the words.
- *Boxes:* Try it: write a piku (3-1-4 syllables). Sources: 04 §3.3–3.4.

**9.4 π on screen and on the page.** Star Trek's "Wolf in the Fold" (1967), *Torn Curtain*, Sagan's *Contact* (1985), Aronofsky's *π* (1998), *Life of Pi* (2001/2012), The Simpsons' Apu and the 40,000th decimal (it really is 1).
- *Visuals:* drawn "film strip" icons (no stills: copyright); the 40,000th decimal shown from our computation.
- Sources: 04 §4.

**9.5 π in music and art.** Kate Bush's "π" (115 decimals, with a deliberate jump), π turned into melodies, *Erickson v. Blake* (2012: "Pi is a non-copyrightable fact"), Ken Lum's *Pi* in Vienna (478 decimals), the Salle π in Paris.
- *Visuals:* the first 50 decimals as a melody on a stave (computed); Vienna photo (CC0).
- *Boxes:* Try it: play π on a keyboard. Sources: 04 §4–5.

**9.6 Geeky π.** Knuth's TeX converging to π (3.141592653), METAFONT to e; Google's 14,159,265 shares and $3.14159 bn Nortel bid (but the IPO was e); Doom's wrong π; the Raspberry Pi (named after Python: myth box).
- *Visuals:* a "version number" staircase for TeX; Raspberry Pi board photo (CC).
- Sources: 04 §4.

**9.7 π in public places.** Van Ceulen's stone in Leiden, the Pi Shrine, Ken Lum's *Pi* in Vienna, the Salle π (museum reopening 2027), a Boston bench, 1,000 decimals written in the sky over San Francisco (2012).
- *Visuals:* Leiden and Vienna photos; world map.
- Sources: 04 §5.

### Part 10 · The Pi Day Toolkit (mustard)

*Opener art:* computed Buffon's-needle artwork (1,000 simulated needles on floorboards).

Each activity: title, level and curriculum link, time, materials, steps, expected result with realistic accuracy (computed), extension. From research 04 §7 (21 activities) and 03 (numbers).

**10.1 Measure it** (circle hunt with C-against-d graph; trundle wheel and playground circle; weighing a cardboard circle).
**10.2 Cut and count** (cut-and-rearrange πr²; counting squares; Archimedes in a spreadsheet).
**10.3 π by chance** (Buffon's needle with cocktail sticks; Monte Carlo with rice and with code; coprime pairs with dice).
**10.4 π in motion** (pendulum π; coin-rolling paradox; the 50p puzzle: constant width, edge = π × width).
**10.5 π as art** (paper chain, π skyline, π walk, π music).
**10.6 Words and memory** (Pilish and piku contest; memorisation contest; find your birthday in π, with a printed table).
**10.7 A Pi Day plan** (a full timetable for a school Pi Day; the treasure hunt with padlock codes; the pie-π bake-off with measuring).
**10.8 π in code** (ten-line programs in Python and Scratch, and spreadsheet formulas: Leibniz, Monte Carlo, Machin, a spigot; the series race for A-level).
**10.9 Puzzles** (20 puzzles of mixed difficulty: rope round the Earth, coin rotation, e^π vs π^e, pizza deal, lunes, arbelos…), with **answers** on the following pages.

### Reference (slate)

- **Timeline of π** (2 spreads): every value and record from 2000 BCE to 2025, with the "value through time" infographic (research 01 §16).
- **A gallery of π formulas** (1 spread), each with its page.
- **Who's who** (1 spread): 50 people in circular portraits or monograms.
- **Glossary** (1 page).
- **The first 10,000 decimals** (2 pages), with the Feynman point and your-birthday search tips.
- **Sources and further reading** (2 pages), from research files 01–04.
- **Picture credits** (1 page, generated from `images.json`).
- **Index** (2 pages, generated).
- **Answers** to puzzles (in Part 10).

## 10. What the research changed

The four research files (about 400 KB, every claim tagged and sourced) overturned a number of claims that popular π books repeat. The book follows the research:

| Popular claim | What the book says instead |
|---|---|
| Newton was "ashamed to tell to how many figures" he computed π | The sentence (1676) is about logarithms |
| Shanks's famous error was in 1873 | He made it in spring 1853; 1873 extended the flawed work |
| Lambert proved π irrational in 1761 | Read in 1767, printed in 1768 (volume labelled 1761) |
| Indiana passed a law that π = 3.2 (or 3) | The bill never says "pi", passed only the House (67–0) and was shelved |
| The Bible hides 3.1415 in a spelling (qav/qaveh) | Not documented before 1962 |
| "Do not disturb my circles" | A later rewording; the oldest source has different words |
| Feynman wanted to recite π to the six 9s | No source; it was Hofstadter's own ambition (1985) |
| Euclid proved C ÷ d is constant | Euclid proved the *area* constant; Archimedes linked the two |
| Rivers meander by π | A 1996 model, not real rivers (average about 1.94) |
| Raspberry Pi is named after π | Named after Python |
| Hogarth's "Jones Family" shows the man who named π | A different Jones family |
| JPL: 15 decimals give "1.5 inches" error | 0.96 cm for their example (Voyager 1, one light-day away since 18 November 2026: 1.24 cm) |
| The record is 300 trillion digits | 314 trillion, finished November 2025, Guinness-certified; none newer in 2026 |

## 11. Decisions for you

1. **Title.** Working title *π: The Endless Number*. Keep it, or choose another?
2. **Length.** About 210 pages as specified. It could be trimmed to about 160 by merging some Part 7 and Part 8 spreads.
3. **Personal touches.** No dedication, as agreed. The colophon says "made in 2026 as a personal gift".

## 12. Schedule

| Phase | Content | Pages |
|---|---|---|
| 0 ✔ | Pipeline, design system, sample spreads | 13 |
| 1 ✔ | Front matter, Part 1, Part 2 | 37 |
| 2 ✔ | Parts 3–4 | 30 |
| 3 ✔ | Parts 5–6 | 28 |
| 4 ✔ | Part 7 | 38 |
| 5 ✔ | Part 8 | 26 |
| 6 ✔ | Parts 9–10 | 38 |
| 7 ✔ | Reference section, index, picture credits, back cover | 17 |
| 8 | Final layout polish (remaining empty bands) and proofread | – |

Status, December 2026: the whole book is built, 210 pages. Verification scripts for Part 10 are in `research/checks/`.

A new PDF is built and pushed at the end of each phase.
