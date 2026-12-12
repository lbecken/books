# π book: research file 04. Culture, nature, curiosities and the classroom

Prepared 12 December 2026 for a DK-style illustrated book about π (British English). The book is a gift for a maths teacher in England who runs a Pi Day every year, so section 7 (activities) and section 8 (puzzles) are written to be usable as they stand.

## How to read this file

Each fact carries a status tag:

- **[V]** verified: I opened a source that states it (or it is a fixed text I checked myself, such as a Bible verse or a court ruling quoted by a reliable source).
- **[C]** computed: I calculated it myself in Python (π to 1,000,000 decimal places with mpmath). Scripts are listed in the appendix.
- **[P]** partly verified: the sources disagree, or I saw only a secondary source. The book should hedge ("reportedly", "about") or the editor should check the original.
- **[U]** unverified: do not print as fact without further checking.
- **[MYTH]** the popular claim is false or has no support.
- **[STD]** standard textbook science or maths. Safe, but no single source was opened for this file.

"Decimal place n" means the n-th digit after the decimal point (π = 3.14159…, so the 1st decimal is 1 and the 5th is 9).

---

## 0. Summary for the editor

### The 12 best finds for spreads (surprising, visual, verified)

1. **Van Ceulen's π gravestone, Leiden.** The original stone showing π to 35 decimal places was lost (around 1800). On 5 July 2000 the Prince of Orange (now King Willem-Alexander) unveiled a 975 kg replica in the Pieterskerk, carved by Cornelia Bakkum. About 800 people attended. A free CC BY-SA photo exists. [V]
2. **The 50p coin is "secretly" a circle for π.** The 20p and 50p are curves of constant width. By Barbier's theorem (1860), every such curve has perimeter π × width, exactly like a circle. A 50p (width 27.3 mm) therefore has an edge about 85.8 mm long. [C; theorem STD; coin width: check with the Royal Mint]
3. **Apu's 40,000th digit.** In *The Simpsons* "Marge in Chains" (1993), Apu says he can recite π to 40,000 places and "the last digit is one". The writers checked with NASA's David H. Bailey. I confirmed it: the 40,000th decimal of π is 1. [V + C]
4. **Kate Bush sings 115 decimals of π.** On "π" (*Aerial*, 2005) she sings decimals 1–78, jumps over 22 digits, then sings decimals 101–137. The much-repeated "wrong digit at the 54th place" was withdrawn by the blogger who first claimed it. [P]
5. **Google's maths jokes with money.** The 2004 IPO aimed to raise $2,718,281,828 (that is *e*, not π). In 2005 Google sold exactly 14,159,265 extra shares (π's first eight decimals). In the 2011 Nortel patent auction it bid $1,902,160,540 (Brun's constant), $2,614,972,128 (Meissel–Mertens constant) and $3.14159 billion, and lost. [V]
6. **Knuth's software is slowly turning into π.** TeX's version number is 3.141592653 and METAFONT's is 2.71828182 (January 2021). Knuth's "last will and testament" is that they become exactly π and *e*, "completely error-free by definition". His next bug check is due at the end of 2028. [V]
7. **A judge ruled on Pi Day that π cannot be copyrighted.** *Erickson v. Blake*, District of Oregon, 14 March 2012: "Pi is a non-copyrightable fact, and the transcription of pi to music is a non-copyrightable idea." [V, quoted via a law blog]
8. **Rivers do not meander by π.** A 1996 computer model in *Science* gave an average sinuosity near 3.14 for idealised rivers. A 2015 measurement of 258 real rivers found an average of about 1.94. [V for the paper; P for the 1.94 figure]
9. **Raindrops are not teardrops.** Small drops are spheres, larger ones are shaped like hamburger buns, and drops with a radius above about 4–4.5 mm break apart (USGS). [V]
10. **The Sun is one of the roundest natural objects ever measured.** Its equatorial and polar diameters differ by only about 10 km out of 1.4 million (Kuhn et al., *Science*, 2012). Scaled to a 1 m beach ball, the difference would be about 7 micrometres, thinner than a hair. [V + C]
11. **Every birthday is somewhere in π (as day and month).** All 366 DDMM dates appear in the first 61,000 decimals. 23 July ("2307") turns up first, at decimal 63. About 63% of full DDMMYY birthdays of pupils born 2008–2015 appear in the first million decimals. Einstein's (140379) is at decimal 227,481. [C]
12. **Pi Day's origin and its UNESCO upgrade.** Physicist Larry Shaw started Pi Day at San Francisco's Exploratorium in 1988, with a brass "Pi Shrine" plate engraved with spiralling digits. In 2019 UNESCO made 14 March the International Day of Mathematics. The 2027 theme is "Mathematics, AI and our Future". [V]

Strong runners-up: the Feynman point (six 9s from decimal 762, plus the myth attached to it); Doom's wrong π (John Carmack typed 3.141592657); Torn Curtain's escape network called "π"; the Pilish novel *Not A Wake* (10,000 digits); a 10-year-old from Bristol who recalled 280 decimals in one minute (Guinness, February 2025); the Dutch piem that only works if "ij" counts as one letter.

### Common claims that turned out to be false or unsupported

- **"Rivers meander with an average sinuosity of π."** It comes from an idealised simulation. Real rivers average about 2 or less. [MYTH as a statement about real rivers]
- **"Raindrops are teardrop-shaped."** [MYTH]
- **"The sunflower spiral is π."** It is the golden ratio and the golden angle (about 137.5°). [MYTH]
- **"The Great Pyramid encodes π."** The ratio 44/7 follows automatically from the slope the builders chose (a *seked* of 5½ palms). That same slope also "encodes" √φ. [MYTH as deliberate design; unproven either way]
- **"The Bible says π = 3."** 1 Kings 7:23 gives round-number measurements of a bronze basin. It does not define a constant. [MYTH as stated]
- **"Indiana passed a law that π = 3."** The 1897 bill implied 3.2, passed only the lower house, and was then shelved by the Senate. It never said 3. [MYTH]
- **"π contains your phone number, every sequence, all of Shakespeare."** This would follow only if π is a *normal* number, which nobody has proved. [Unproven, not false]
- **"Feynman wanted to memorise π up to the six 9s."** There is no source. The earliest version is Douglas Hofstadter writing about his own ambition (1985). [MYTH as attribution]
- **"Archimedes said 'Do not disturb my circles'."** The Latin phrase is a modern rewording. The only ancient source (Valerius Maximus) has different words, and the line is not historically attested. [MYTH as quotation]
- **"Kate Bush sings a wrong digit at the 54th decimal place."** Withdrawn by the person who started it. Her real "error" is a deliberate jump over 22 digits. [P]
- **"Raspberry Pi is named after π."** "Pi" comes from Python, the language the board was meant to boot into. [MYTH]
- **"Google's IPO raised π billion."** The IPO target was *e* billion. The π joke was the 2005 share count and the 2011 Nortel bid. [MYTH as usually told]
- **"Sir James Jeans wrote 'How I want a drink…'."** This is the traditional attribution, with a printed source from 1931, but I found no text by Jeans himself. [P]
- **"Suresh Kumar Sharma is the Guinness record holder."** Guinness lists Rajveer Meena (70,000). Sharma's 70,030 heads the independent Pi World Ranking List. [MYTH as stated]
- **"There is a π monument in Seattle."** I could not identify one. The only trace is an unlabelled 2015 photo of a "π sculpture in Seattle". [U]

---

## 1. π in nature (honestly)

### 1.1 The honest framing for the book

π is not a thing that "lives" in nature. Circles, spheres and waves do, and π comes with them because it is the ratio of any circle's circumference to its diameter. π also turns up where no circle is visible: probability (Buffon's needle, random coprime pairs), the bell curve, pendulums, and the main equations of physics (see 1.6). A good tone for the spreads: "Nature loves round shapes for good physical reasons, and wherever there is roundness, π comes along."

### 1.2 Why so many things are round

| Phenomenon | Why round | Key numbers and caveats | Status |
|---|---|---|---|
| **Soap bubbles** | Surface tension pulls the film to the smallest possible area. For a fixed volume of air, the sphere has the least surface area of any shape (the isoperimetric property; in 2D, the circle encloses the most area for a given perimeter). The bubble settles where the pressure inside balances surface tension plus outside air pressure. | Bubbles touching each other meet in flat or curved walls at 120° (Plateau's laws), which is a good contrast picture. | [V] the principle (Cornell "Why bubbles are round", sethna.lassp.cornell.edu; UIUC "Ask the Van"). Plateau's laws [STD] |
| **Raindrops** | Surface tension makes small drops spherical. Air resistance flattens larger drops underneath. | USGS: drops with radius < 1 mm are spherical. Larger drops become "hamburger bun" shaped. Above a radius of about 4.5 mm they distort into a parachute shape and break up (another USGS passage says about 4 mm). The teardrop is a "popular fantasy" (Alistair Fraser, quoted by USGS). Note: some press reports wrongly say diameter instead of radius. | [V] USGS Water Science School, "Raindrops are different shapes" |
| **Planets and stars** | Gravity pulls every part towards the centre. A big enough body flows, over time, into the shape where the surface is everywhere "level": a sphere (hydrostatic equilibrium). Spin bulges the equator. | IAU 2006 Resolution B5: a planet must have "sufficient mass for its self-gravity to overcome rigid body forces so that it assumes a hydrostatic equilibrium (nearly round) shape". Earth: equatorial radius 6,378.1 km, polar 6,356.8 km, so about 21 km difference (flattening ≈ 1/298). Saturn, the flattest planet, has a flattening of about 0.098 (equatorial 60,268 km, polar 54,364 km). Small asteroids and moons such as Phobos are lumpy because their gravity is too weak. | IAU definition [STD, wording from memory, check the IAU resolution]; Earth and Saturn figures [STD, check NASA Planetary Fact Sheet]; ratios [C] |
| **The Sun** | Same physics as a planet. It spins slowly, so it is extremely round. | Kuhn, Bush, Emilio & Scholl, "The Precise Solar Shape and Its Variability", *Science* (2012), using NASA's Solar Dynamics Observatory: the equatorial diameter is only about 10 km larger than the polar one (equatorial radius about 5 km larger), out of about 1.4 million km. The shape hardly changed over the solar cycle, which surprised the team. Scaled to a 1 m beach ball, the difference would be about 7 µm. | [V] Univ. Hawai'i press release 2012; Physics Today; Smithsonian. Beach-ball scaling [C] |
| **Ripples on a pond** | On still water, waves travel at the same speed in every direction, so the disturbance from a point spreads out as a circle. | Wind, currents or depth changes distort the circles, which makes a nice "spot the imperfect circle" picture. | [STD] |
| **Tree rings** | The cambium, a thin growing layer under the bark, adds new wood all the way round each year, so the rings are roughly concentric circles. | They are seldom perfect. Trees on slopes or in wind grow eccentric rings ("reaction wood"). | [STD]; the eccentricity point [P] |
| **Eyes** | The eyeball is a pressurised, roughly spherical ball. The human iris and pupil are circular. | Pupil shapes vary a lot: Banks, Sprague, Schmoll, Parnell & Love, "Why do animal eyes have pupils of different shapes?", *Science Advances* 1(7), e1500391 (7 August 2015), studied 214 land species. Grazing prey (goats, sheep, horses) tend to have horizontal pupils. Ambush predators active by day and night (such as domestic cats) tend to have vertical slits. Excellent visual: "not every eye is a circle". | [V] UC Berkeley news release 2015; DOI 10.1126/sciadv.1500391 |
| **Cells and eggs** | A cell or droplet that is not squeezed or held in shape rounds up under membrane and surface tension. Animal cells round up when they divide ("mitotic rounding"). Many egg cells, fish eggs and frogspawn are near-spherical. | Plenty of cells are not round (neurons, red blood cells, which are biconcave discs). | [STD]/[P] |

### 1.3 Meandering rivers: is "rivers are π" true?

**The source.** Hans-Henrik Stølum, "River Meandering as a Self-Organization Process", *Science* 271 (5256): 1710–1713 (1996), DOI 10.1126/science.271.5256.1710. [V citation]

- Stølum combined computer simulations of freely meandering rivers with some field data. Meanders grow and become more sinuous, but bends eventually cut through and leave oxbow lakes, which straightens the river again. The system "self-organises" into a critical state with fractal geometry. [V abstract]
- In the simulations the sinuosity first rises, then drops after cut-offs, then oscillates. Hooke's 2002 review (*Transactions of the Institute of British Geographers*) summarises that for an unconstrained river this critical sinuosity is 3.14, which is π. A popular account gives the range as 2.7 to 3.5. [V for Hooke's summary; P for the range]
- **Sinuosity** = actual channel length ÷ straight-line distance (from source to mouth, or along the valley). Conventional classes: below 1.05 almost straight; 1.05–1.25 winding; 1.25–1.50 twisty; 1.50 and above meandering. [V Wikipedia "Sinuosity"]

**What real data shows.**

- Mathematician James Grime (Numberphile) wrote "A meandering tale: the truth about pi and rivers" in Alex Bellos's *Guardian* column (14 March 2015). Crowdsourced measurements of 258 rivers gave an average sinuosity of about 1.94. Secondary sources note the sample was too small to disprove a model about all the world's rivers. [P: the Guardian page could not be opened; the figures come from an Autodesk water blog (2023) and Wikipedia, which says later studies found "an average value less than 2"]
- **Verdict:** "Rivers meander by π" is a myth if it means real rivers. It describes an idealised river on a flat, uniform plain with nothing in its way. Real rivers are held back by valley walls, rock, slope and people. Suggested caption: "In a computer model of a perfectly free river, the wiggliness settles near 3.14. Real rivers are hemmed in by hills and rock, and most score under 2."

### 1.4 The bell curve in biology

- The normal ("bell") curve has the formula f(x) = (1 / (σ√(2π))) · e^(−(x−μ)²/(2σ²)). π appears because the area under e^(−x²) is √π. The standard proof squares the integral and switches to polar coordinates, so a circle is hidden inside the bell. [STD]
- Many biological measurements are roughly bell-shaped: adult heights within one sex, measurement errors, some birth-weight data. They are only approximately normal: many traits are skewed. [STD]
- Galton's board (the "quincunx": balls bouncing through pins into bins) builds a bell shape in front of the class. It appears in Francis Galton's *Natural Inheritance* (1889). [STD, check the date if printed]
- Good caption: "π is hiding in your class's heights."

### 1.5 Myth-busting

**a) The sunflower: golden ratio, not π. [MYTH that it is π]**

- The spiral counts in a sunflower head are usually consecutive Fibonacci numbers (such as 34 and 55). The standard model (Vogel, 1979) puts each new seed at the golden angle, 360° × (1 − 1/φ) ≈ 137.5° [C: 137.508°].
- Real data: the "Turing's Sunflowers" citizen-science project (Manchester Science Festival, 2012; Alan Turing centenary) collected data on 657 sunflowers. Swinton & Ochu, "Novel Fibonacci and non-Fibonacci structure in the sunflower", *Royal Society Open Science* 3(5), 2016: Fibonacci structure dominated, but some heads were non-Fibonacci or irregular. [V] (The university press release says "over 500 sunflowers" were analysed.) This is a nice UK link.
- π only creeps in if you measure the golden angle in radians: π(3 − √5) ≈ 2.39996 rad. [C] That is a feature of the unit, not of the sunflower.

**b) The Great Pyramid and "2π". [MYTH as deliberate design]**

- The planned dimensions were 280 royal cubits high and 440 cubits per side of the base (146.7 m and 230.6 m). Perimeter ÷ height = 1760/280 = 44/7 ≈ 6.2857, and 2π ≈ 6.2832: a difference of 0.04%. [V Wikipedia "Great Pyramid of Giza"; C]
- **Simplest explanation: the slope.** Egyptians gave slopes as a *seked*: horizontal palms per cubit (7 palms) of rise. The Great Pyramid's seked is 5½ palms, so the slope is 7 : 5½ = 14 : 11, about 51.84°. With a half-base of 5½ and a height of 7, the perimeter is 4 × 11 = 44 and 44/7 = 2 × 22/7. The famous "2π" is just 22/7, which falls out of a simple whole-number slope. [V Wikipedia; C]
- **The rolling-drum explanation.** If the builders measured horizontal distances by counting turns of a drum 1 cubit across, and heights in plain cubits, π would enter every ratio automatically without anyone knowing about it. The idea was popularised by the physicist Kurt Mendelssohn in *The Riddle of the Pyramids* (1974), who apparently credited it to T. E. Connolly. Critics note that it does not fit other pyramids well, and that rope-stretching ceremonies suggest linear measurement. [P: secondary sources only (Michael Behrend's essay on cantab.net, Hall of Maat)]
- **Bonus:** the same slope "encodes" the golden ratio too. tan(slope) = 14/11 = 1.2727, 4/π = 1.2732 and √φ = 1.2720 all agree to within 0.1% [C]. A shape that "contains" both π and φ shows how easy it is to find any constant in any building.
- The Egyptian scribes' own working value for circle areas (Rhind papyrus) is equivalent to π ≈ (16/9)² ≈ 3.1605, not 22/7. [STD; belongs in the history chapter]
- Opposing view: Petrie judged the relations "so systematic" that they were intended (quoted in Wikipedia). Present both views, but the slope explanation needs no extra assumptions.

**c) "π hidden in monuments".**

With enough measurements of a large building you can find almost any constant: pick two lengths, divide, and compare against a long list of famous numbers. The pyramid's π-and-φ coincidence above is the classic demonstration. Treat any "π is built into [monument]" claim as numerology unless there is a written source from the builders. [Editorial judgement]

**d) "The Bible says π = 3." [MYTH as stated]**

- 1 Kings 7:23 (KJV): "And he made a molten sea, ten cubits from the one brim to the other: it was round all about … and a line of thirty cubits did compass it round about." The same appears in 2 Chronicles 4:2. Verse 26: "And it was an hand breadth thick". [Fixed text, STD]
- This describes a cast bronze basin in round numbers. It is not a definition of a constant. If 10 cubits is the outside diameter and 30 cubits the inside circumference, the inside diameter is 30/π ≈ 9.55 cubits, so the rim would be about 0.23 cubit thick, or roughly 1.35 handbreadths at 6 handbreadths to the cubit [C]. Close to "a hand breadth", given the rounding.
- Rabbinic "hidden π": the Hebrew word for "line" is written קוה (*qaweh*, gematria value 111) but read קו (*qaw*, 106). 3 × 111/106 = 3.14151 [C]. This is popularly credited to the Vilna Gaon, but no passage in his works has been found. In print it is linked to Matityahu Hacohen Munk (20th century). [P: Wikipedia "1 Kings 7:23"; a philarchive paper says its author could not locate the Gaon reference]
- Related myth: **"Indiana made π = 3 by law."** The Indiana Pi Bill (House Bill 246, 1897), drafted by the physician Edward J. Goodwin, implied π = 3.2 (and, by one reading of its area rule, 4). The word "pi" never appears in it. It passed the Indiana House without dissent on 6 February 1897. On 12 February 1897 the Senate postponed it indefinitely, after Purdue professor C. A. Waldo, who happened to be at the State House, talked to senators. [V Wikipedia "Indiana pi bill"] Professor Frink's "Pi is exactly three!" in *The Simpsons* was inspired by this bill (writer Al Jean), even though the bill never said 3. [P]

**e) Other things commonly misattributed to π**

- **"π contains every finite string of digits / your phone number / your bank PIN / all of Shakespeare in code."** This would be true if π is a *normal* number, and that has never been proved. It is still unknown even whether every digit 0–9 appears infinitely often. Statistically the digits look uniform [C: in the first 1,000,000 decimals each digit appears between 99,548 and 100,359 times]. *Person of Interest* (2013) repeats this claim as fact. [Unproven]
- **The Feynman point.** Six 9s in a row start at decimal place 762 [C]. The story that Richard Feynman wanted to memorise π up to there and finish "nine nine nine nine nine nine and so on" has no known source. It is not in his memoirs, and his biographer James Gleick did not know of it. The earliest known version is Douglas Hofstadter's *Metamagical Themas* (1985), describing *his own* "never-attained ambition". [V Wikipedia "Six nines in pi"] For a normal number, the chance of a given six-digit run appearing that early is about 0.08% (Arndt & Haenel, *Pi – Unleashed*, 2001).
- **"π = 22/7."** No: 22/7 = 3.142857…, slightly too big. The A-level proof that 22/7 > π is puzzle 15 in section 8.
- **"Archimedes' last words were 'Do not disturb my circles'."** See section 6.
- **Kate Bush's "mistake"**, the **Raspberry Pi's name** and **Google's "π IPO"**: see section 4.

### 1.6 Where π really turns up without a visible circle (box idea)

| Where | Formula | Why π is there | Status |
|---|---|---|---|
| Buffon's needle (1777) | P(cross) = 2l/(πd) | the needle's random angle is uniform over a half-turn | [STD] |
| Two random whole numbers are coprime | probability → 6/π² ≈ 0.6079 | Euler's Basel sum 1 + 1/4 + 1/9 + … = π²/6 | [STD]; value [C] |
| Bell curve | 1/(σ√(2π)) | Gaussian integral = √π | [STD] |
| Pendulum | T = 2π√(L/g) | swinging is circular motion seen side-on | [STD] |
| Kepler's third law | T² = 4π²a³/(GM) | orbits | [STD] |
| Coulomb's law | F = q₁q₂/(4πε₀r²) | field spreads over a sphere of area 4πr² | [STD] |
| Quantum mechanics | ħ = h/(2π) | angular frequency | [STD] |
| Einstein's field equations | G_μν = (8πG/c⁴)T_μν | matches Newtonian gravity in the limit | [STD] |
| Stirling's formula | n! ≈ √(2πn)(n/e)ⁿ | Gaussian integral again | [STD] |

---

## 2. Pi Day

### 2.1 Larry Shaw and the Exploratorium (1988)

- **Larry Shaw** (born 12 August 1939, Washington, D.C.; died 19 August 2017, Petaluma, California, aged 78) was a physicist and technical curator at the Exploratorium, San Francisco's hands-on science museum. He spent 33 years there helping artists-in-residence turn ideas into exhibits. Nickname: the "Prince of Pi". [V Wikipedia "Larry Shaw (physicist)"; Reed College obituary, *Reed* magazine, March 2018]
- **What happened in 1988:** at an off-site staff retreat, Shaw and colleagues (including Ron Hipschman) talked about mathematical constants, and Shaw linked 3.14 to 14 March. The first celebration was a small staff-only gathering that started with eating (fruit) pies, on 14 March at 1:59 (3.14159). The next year it became a museum-wide public event. [V Wikipedia; Reed obituary; fruit pies per *The Fresno Bee*, 2007, cited by Wikipedia "Pi Day"] The location of the retreat is not stated in the sources I saw. [U]
- **Traditions:** a parade at 1:59 p.m. with visitors holding signs showing π's digits, led by Shaw in a red cap printed with digits. Participants circle the "Pi Shrine" 3.14 times while singing, then eat fruit pies and pizza and sing "Happy Birthday" to Einstein. [V Wikipedia; Reed; KQED 2012]
- **The Pi Shrine and plaque:** Shaw conceived a circular brass plate set in the centre of a circular classroom. Accounts differ on its digits:
  - NBC News: for the first observance, a small brass plate engraved with **the first 100 digits** was installed at the centre of a circular classroom. [P]
  - KQED (2012): "a brass plate, about a foot in diameter, with **the first 108 digits** of pi spiraling inward" until they become too small to see. Ron Hipschman: "That's not a significant number, it's just that's how many we could fit." [V]
  - Best wording for the book: "a brass plate engraved with about a hundred digits spiralling inwards". The plate may have been remade at some point; I did not confirm this.
- **The move:** in 2013 the museum moved to Pier 15 on the Embarcadero (opened 17 April 2013). Shaw prised the shrine out of the old floor on Pi Day 2013 so it could be reinstalled at the new site. [P: press reports via search]
- **Photos:** Wikimedia Commons has "Larry Shaw, the founder of Pi Day, at the Exploratorium in San Francisco--2007 March 21.jpg". Check the licence before use.

### 2.2 US House Resolution 224 (2009)

- H.Res. 224, 111th Congress: "Supporting the designation of Pi Day, and for other purposes". Introduced 9 March 2009. Passed 12 March 2009 on a motion to suspend the rules (two-thirds needed): **391 yeas, 10 nays, 30 not voting**. [V House Clerk roll call 124; govinfo]
- It is non-binding. It supports a Pi Day on 14 March and encourages schools and educators to observe it with activities that teach about π. [V]
- The usual sponsor named is Rep. Bart Gordon (D-Tennessee), then chair of the House Science Committee. [U: not checked; the roll call shows "Mr Davis (Tennessee)" moved the motion]

### 2.3 UNESCO International Day of Mathematics (IDM)

- Proclaimed by the **40th UNESCO General Conference on 26 November 2019**, after adoption by the Executive Board at its 205th session. Coordinated by the International Mathematical Union (IMU). [V IMU press release, IMU outreach page] (One email gives 25 November; 26 November is the widely reported date.)
- **First celebration: 14 March 2020.** The official launch planned in Paris for 13 March 2020 was cancelled because of COVID-19. Organisers reported more than 1,000 events in over 107 countries. [V for cancellation and theme; P for event counts (IMAGINARY news)]
- **Themes** [V IMU outreach page, IDM site]:

| Year | Theme |
|---|---|
| 2020 | Mathematics is Everywhere |
| 2021 | Mathematics for a Better World |
| 2022 | Mathematics Unites |
| 2023 | Mathematics for Everyone |
| 2024 | Playing with Math |
| 2025 | Mathematics, Art and Creativity |
| 2026 | Mathematics and Hope (the seventh IDM) |
| 2027 | Mathematics, AI and our Future (announced) |

- Useful for the teacher: idm314.org runs a free events map and poster/challenge resources each year. Some web pages give wrong themes for 2026, such as "Mathematics for a Sustainable Future". Use the IMU list.

### 2.4 Einstein and Hawking

- Albert Einstein was born on **14 March 1879** in Ulm. Stephen Hawking died on **14 March 2018** in Cambridge. [STD] (Hawking was also born on 8 January 1942, 300 years to the day after Galileo's death.)
- The Exploratorium sings "Happy Birthday" to Einstein. Princeton, where Einstein lived for over twenty years at the Institute for Advanced Study, combines Pi Day with his birthday (2.7).

### 2.5 Other π dates

- **Pi Approximation Day, 22 July** (22/7 in the day/month format used in the UK). 22/7 = 3.142857 overshoots π by 0.04%. [V Wikipedia "Pi Day"; C]
- **Tau Day, 28 June** (τ = 2π ≈ 6.28). Bob Palais, "π Is Wrong!", *The Mathematical Intelligencer* 23(3), 2001, pp. 7–8, started the argument. Michael Hartl's *Tau Manifesto* appeared for Tau Day 2010 and set up Tau Day. A rebuttal, *The Pi Manifesto*, was written by Michael Cavers. "Eat twice the pie." [V Palais's page math.utah.edu/~palais/pi.html; Scientific American]
- **The 314th day of the year:** 10 November (9 November in leap years). [V Wikipedia; C]
- **"Pi Day of the century":** 3/14/15 at 9:26:53 gave 3.141592653 in US month/day format. In the UK format, 3/14 does not exist, which is a good discussion point. MIT released its 2015 decisions at 9:26 a.m. [V Wikipedia; MIT facts page]
- **Calendar for planning** [C]: Pi Day 2027 is a **Sunday** (so celebrate Friday 12 or Monday 15 March 2027). Pi Day 2028 is a Tuesday. Pi Approximation Day 22 July 2027 is a Thursday, probably the last days of the summer term, so check the school calendar. Tau Day 28 June 2027 is a Monday. 10 November 2027 is a Wednesday.
- A suggestion, not an established celebration: 355/113 (Zu Chongzhi's fraction, correct to 6 decimals) could be marked on the 355th day of the year (21 December in non-leap years) at 1:13 pm. [C, editorial idea]

### 2.6 MIT: admissions decisions on Pi Day

- MIT "typically releases admission decisions on Pi Day (March 14)… Frequently… at 6:28 p.m. ET", known as "Tau time" (2π ≈ 6.28). [V facts.mit.edu]
- Wikipedia (citing MIT Admissions blog posts): decisions were posted online at 6:28 p.m. from 2012, at 9:26 a.m. in 2015 and at 1:59 p.m. in 2020. [P]
- In 2025, Regular Action decisions went live on Friday 14 March at 6:28 p.m. ET. [V MIT Admissions blog; *The Tech*, 20 March 2025]

### 2.7 Princeton's Pi Day and Einstein Birthday Party

- Started in **2009** by Mimi Omiecinski of the Princeton Tour Company. (One article says 2010; most say 2009.) It ties π to Einstein's birthday. [V Town Topics; Princeton Info; P on the year]
- Events have included an **Einstein look-alike contest**, a **pie-eating contest**, a **π recitation contest**, a "Pi-rade", walking tours and Einstein-themed activities at Princeton Public Library. Younger-age-group winners of the recitation and look-alike contests receive **$314.15**. [V Princeton Tour Company listing via search]
- 2025: seven-year-old Aradhya won the Einstein Look-Alike Contest at the Princeton Public Library and recited 140 digits of π. [V Town Topics, 19 March 2025]

### 2.8 Pi Day in UK schools (practical notes)

- Pi Day falls in the spring term. Typical UK school activities reported online: tutor groups forming a π shape (Amherst School, Kent), a staff pie-eating contest, codebreaking and circle-geometry challenges (Coombe Dean, Plymouth), and a giant π painted on the playground plus an annual memory competition (Ysgol Uwchradd Caergybi, Holyhead, 2025). [V school news pages via search]
- **UK-linked "hooks"** for the teacher:
  - **Matt Parker** (Stand-up Maths) runs Pi Day hand-calculation challenges. In **2024**, he and hundreds of volunteers at the **City of London School** spent six days calculating **139 correct digits of π by hand**, which he called the biggest hand calculation in a century. Asteroid **314159 Mattparker** was named after him in 2024. [V Wikipedia "Pi Day" and "Matt Parker" (citing his YouTube video and the IAU WGSBN Bulletin)]
  - **Alberto Davila Aragon**, aged 10, of Bristol, set the Guinness World Record for "most decimal places of Pi recalled in one minute": **280**, on 20 February 2025, witnessed by Sean Dewar of the University of Bristol. [V Univ. of Bristol news; Guinness World Records news, 14 March 2025]
  - **Daniel Tammet** recited **22,514** digits on **14 March 2004** at the Museum of the History of Science, Oxford, in about 5 hours 9 minutes, raising money for the National Society for Epilepsy. It was a European record at the time. [V Wikipedia; *The Scotsman* 2004] (Plus Magazine gives 22,511 and Mic gives 5 h 4 min. Mic also says the Pi World Ranking List records a much lower figure because of an uncorrected slip. [P])
- **Free resources:** STEM Learning's "Pi Day – 14th March" collection and circle-measurement packs (stem.org.uk), LGfL's Pi Day page, and the IDM site (idm314.org). [V existence via search; contents not reviewed]

### 2.9 Celebrations elsewhere (for a world-map spread)

- **San Francisco**, Exploratorium: 1:59 p.m. procession round the Pi Shrine since 1988.
- **Princeton, New Jersey**: Einstein look-alikes since 2009.
- **Leiden, Netherlands**: "Pi in de Pieterskerk", 5 July 2000. The Prince of Orange unveiled the new memorial stone for Ludolph van Ceulen in front of about 800 people, with lectures by Henk Bos, Frits Beukers and Peter Borwein. A Leiden University Pi Day contest (2025) was won by Jonathan Love with 169 decimals; he learned them from a song. [V NAW 2000 "Pi in de pers"; Leiden University student news, March 2025]
- **Gießen, Germany**, Mathematikum (Albrecht Beutelspacher's hands-on maths museum): a Pi Day programme on Saturday 14 March 2026. In June 2004 more than 300 people read out 108,000 decimals of π over 30 hours as a "Pi reading world record". Its touring exhibits include "Mein Geburtstag in Pi" (type in your birthday and the computer finds it in π). [V Mathematikum 2026 programme; P for the 2004 record (snippet from an idw press release)]
- **Linz, Austria**: JKU "Zirkus des Wissens" runs a Pi-Tag with a mnemonic-writing competition. [V]
- **Google Doodles**: 2010 (circles and π symbols) and 2018 (30th anniversary, a pie showing circumference ÷ diameter). [V Wikipedia]
- **Worldwide**: IDM events in more than 100 countries each year (see 2.3).

---

## 3. Memory: records, techniques and "piems"

### 3.1 Record holders over time

**Current official holder (checked 12 December 2026): Rajveer Meena (India), 70,000 decimal places, 21 March 2015, VIT University, Vellore.** Guinness: "The most decimal places of Pi memorised is 70,000". He was blindfolded for the whole recall, which took nearly 10 hours (Indian press: 9 h 27 min). [V guinnessworldrecords.com/world-records/most-pi-places-memorised]

| Year | Person | Digits | Status | Notes |
|---|---|---|---|---|
| 1995 | Hiroyuki Goto (Japan) | 42,195 | Guinness record at the time | [P, Wikipedia via search] |
| 2004 | Daniel Tammet (UK) | 22,514 | European record (14 March 2004, Oxford) | see 2.8 [V/P] |
| 2005 | Akira Haraguchi (Japan) | 83,431 | not ratified by Guinness | [V NBC News 2005] |
| 2005 | **Lu Chao** (China) | **67,890** | Guinness record, 20 November 2005 | 24 h 4 min (some sources say 24 h 7 min). Stopped by an error: he said "5" for the 67,891st decimal, which is "0" (Delahaye, via Prime Curios). [V Pi World Ranking List date; Science News; P on duration] |
| 2006 | Akira Haraguchi | 100,000 | **unofficial** | 3–4 October 2006, about 16.5 hours, Kisarazu. Guinness has never accepted his claims despite documentation. [V Wikipedia; Fox News/AP 2006] |
| 2015 | **Rajveer Meena** (India) | **70,000** | **current Guinness record** | 21 March 2015 [V] |
| 2015 | **Suresh Kumar Sharma** (India) | **70,030** | top of the Pi World Ranking List and in the Limca Book of Records; not Guinness | 21 October 2015, Jaipur, about 17 hours [V pi-world-ranking-list.com; NPR 2016; Mic 2017] |
| 2015 | Akira Haraguchi | 111,700 (claimed) | unofficial | claimed on Pi Day 2015 [P] |
| 2025 | Alberto Davila Aragon (UK, aged 10) | 280 in one minute | Guinness: "most decimal places of Pi recalled in one minute" | Bristol, 20 February 2025 [V] |

Pi World Ranking List top 5 (checked December 2026): 1 Sharma 70,030; 2 Meena 70,000; 3 Lu Chao 67,890 (20 Nov 2005); 4 Sudhir Dwivedi 45,000 (25 Mar 2013); 5 Krishan Chahal 43,000 (19 Jun 2006). [V]

Common error in the press: "Sharma holds the Guinness record". He does not.

### 3.2 Techniques (for a "how do they do it?" panel)

- **Chunking:** learn in groups of 5 or 10, like phone numbers. Every printed digit table in the book could be set in blocks of 10. [STD]
- **Method of loci (memory palace):** place vivid images along a familiar route and "walk" it to recall them. The traditional origin story is Simonides of Ceos identifying guests after a banquet hall collapsed, as told by Cicero in *De Oratore*. [STD]
- **Major system:** turn digits into consonant sounds, then add vowels to make words. Pierre Hérigone published the earliest version in 1634. Johann Just Winckelmann developed it in 1648 (as "Stanislaus Mink von Weunsshein"). Gregor von Feinaigle (1808) represented digits by consonants, and Aimé Paris (1825) published the first version in its modern form. [V Wikipedia "Mnemonic major system"]

| 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| s, z, soft c | t, d, th | n | m | r | l | ch, j, sh, soft g | k, hard c, hard g, q | f, v, ph | p, b |

  Example for a box: 3.14 15 92 65 → **m**-e-**t**-e-**r** ("meter" = 314), **t**-i-**l**-e ("tile" = 15), **b**-o-**n**-e ("bone" = 92), **sh**-e-**l**-l ("shell" = 65). (My own example. Check each word against the table before printing.)
- **Stories:** Haraguchi turned digit pairs into Japanese syllables and made stories from them (widely reported). [P]
- **Songs:** the Leiden 2025 winner learned 169 decimals from a song. [V]
- **Piems / Pilish:** word lengths give the digits (3.3, 3.4).

### 3.3 Piems with verified origins (word length = digit)

All digit counts below were checked by script [C]. "Digits" includes the leading 3.

**English**

1. *"How I want a drink, alcoholic of course, after the heavy lectures involving quantum mechanics."* **15 digits** (3.14159265358979). [C]
   - Traditionally attributed to the physicist **Sir James Jeans**. Wikipedia cites A. S. Hawkesworth, "Two Mnemonics", *American Mathematical Monthly*, March 1931, p. 158, for the attribution. Beckmann's *A History of π* (1971) also prints it. I could not see the 1931 page or anything by Jeans himself. Print as "attributed to Sir James Jeans". [P]
2. *"Sir, I bear a rhyme excelling / In mystic force and magic spelling / Celestial sprites elucidate / All my own striving can't relate / Or locate they who can cogitate / And so finally terminate. Finis."* **32 digits** (31 decimals) when "can't" counts as 4 letters and "Finis" as 5. [C] Author and date unknown. A Newcastle University page mentions a "Mnemonic for pi" in *Herbert Strang's Annual* (1912), but I could not confirm it is this rhyme. [U]

**French** (the most famous piem in any language)

*"Que j'aime à faire apprendre un nombre utile aux sages ! / Immortel Archimède, artiste ingénieur, / Qui de ton jugement peut priser la valeur ? / Pour moi, ton problème eut de pareils avantages."*
- **31 digits** in these four lines, counting j' as 1 letter [C]. Longer versions run to 126 digits (Wikipedia, citing Malcolm W. Browne, *New York Times*, 5 July 1988), and Delahaye mentions a 20-line version giving 150 decimals.
- Origin: the opening is described as an anonymous "classic more than a century old". The long version is attributed to Maurice Decerf (IREM de Lille). [P] My search did not confirm the often-repeated claim that it first appeared in *Nouvelles Annales de Mathématiques* in 1879. [U]

**German**

*"Wie, o dies π / Macht ernstlich so vielen viele Müh! / Lernt immerhin, Jünglinge, leichte Verselein, / Wie so zum Beispiel dies dürfte zu merken sein!"*
- **24 digits** when the symbol π counts as one letter. [C] Used as the model example by JKU Linz. Origin unknown. A variant writes "O" and "p". [P]

**Spanish**

*"Soy y seré a todos definible, / mi nombre tengo que daros, / cociente diametral siempre inmedible / soy de los redondos aros."* ("I am and shall be definable to all; my name I must give you: diametral quotient, always immeasurable, I am of the round hoops.")
- **20 digits**. [C] Spanish Wikipedia prints it without an author. [U origin] Spanish Wikipedia credits a different, longer piem to Rafael Nieto París: "Soy π, lema y razón ingeniosa de hombre sabio…" (32 digits by its count; not checked by me).

**Dutch** (for the recipient, who loves the Netherlands)

1. *"Ook u kunt u zeker vergissen, uw zwakke brein kan plots verkeerd beslissen."* ("You too can surely be mistaken; your feeble brain may suddenly decide wrongly.") **13 digits** (3,141592653589). [C] Source: a Dutch open-education Pi Day worksheet on Wikiwijs ("Werkblad Pi-dag"). Author unknown.
2. *"Wel, 't werd 'n fikse puzzelarij om evenzo fraai als Keith, cijferbrij formerend talrijke decimalen van pi…"* ("Well, it became quite a puzzle to form, as beautifully as Keith did, a porridge of digits making many decimals of pi…") The first 17 digits are correct, **but only with the Dutch convention that "ij" counts as one letter**: *puzzelarij* = 9, *cijferbrij* = 8, *talrijke* = 7 [C]. A lovely detail. With "ij" as two letters it breaks at the 5th decimal.
   - Source: entry "pi-verhaal" in the *Algemeen letterkundig lexicon* (DBNL), crediting **T. Nijzink**. It came from a **NRC Handelsblad** prize contest for π stories encoding 402 digits (J. van de Craats, "Cirkelcijfers", NRC Handelsblad, 2 October 1986; results by J. van de Craats & R. Biersma, 18 December 1986). "Keith" is Mike Keith (3.4). [V DBNL]
3. For "Pi in de Pieterskerk" (2000), J. H. van de Pol published a 40-decimal Leiden-themed piem beginning *"Dat u voor π enige ezelsbrug in Leiden zoekt…"*. It uses a special "undenary" digit convention, so it is not a straightforward example. [V NAW 5/1 nr 4, 2000]

### 3.4 Mike Keith, Pilish and the piku

- **Pilish** is writing in which the number of letters in successive words gives the digits of π. **Basic Pilish:** a word of n letters stands for n (n < 10), and a 10-letter word stands for 0. **Standard Pilish** adds that a word of more than 10 letters stands for two digits (e.g. "imagination", 11 letters, gives 1, 1). [V Wikipedia "Pilish"]
- Classroom note [C]: the first 0 in π is at decimal place 32, so a pupil can write 31 decimals before needing a 10-letter word.
- **Mike Keith** (American mathematician and writer):
  - "**Near a Raven**" (1995): a retelling of Poe's "The Raven" in 740 digits. Opening: "Poe, E. / Near a Raven / Midnights so dreary, tired and weary…" (Poe 3, E 1, Near 4, a 1, Raven 5, Midnights 9, so 2, dreary 6, tired 5, and 3, weary 5, giving 3.1415926535). [V Wikipedia; C]
  - "**Cadaeic Cadenza**" (1996): a short story encoding the first **3,835** digits (Keith's figure; Wikipedia also gives 3,834 in one place). The title is itself code: C-A-D-A-E = 3-1-4-1-5 when A = 1, B = 2 and so on. [V]
  - ***Not A Wake: A Dream Embodying π's Digits Fully for 10000 Decimals*** (Vinculum Press, **2010**, ISBN 978-0-9630097-1-5): a full-length book in Pilish covering **10,000** digits, the record for the longest Pilish text. [V]
- **Piku** (or pi-ku): a haiku-like poem with three lines of **3, 1 and 4 syllables**. Some versions continue with 1, 5, 9… syllables. NPR's 2008 Pi Day challenge and Maths Week Scotland's "How to write a pi-ku" use this form. Some writers instead use the name for a word-length (Pilish) haiku, so state the rule in any contest. Martin Krzywinski's Pi Day 2020 art series was called "The piku". [V]

---

## 4. π in culture

### 4.1 Timeline (verified details)

**1966: *Torn Curtain* (Alfred Hitchcock).** The East German underground escape network that helps Paul Newman's character is called **"π"**. A contact draws π in the dirt with his shoe as a recognition sign, and a character explains her late husband, a mathematics professor, chose the symbol. [V Wikipedia; Filmsite; quotes via search]

**1967: *Star Trek*, "Wolf in the Fold"** (season 2, episode 14; first broadcast 22 December 1967; written by Robert Bloch). An evil energy being (Redjac) takes over the *Enterprise*'s computer. Spock drives it out by ordering the computer, as a top-priority directive, to "compute to the last digit the value of pi". Because π is irrational and has no last digit, the computer is kept busy for ever. [V air date and plot; P exact wording: check a transcript]

**1976: Wisława Szymborska, "Liczba Pi" ("Pi").** The poem appeared in the collection *Wielka liczba* (*A Large Number*; Czytelnik, Warsaw, 1976). English translation by Stanisław Barańczak and Clare Cavanagh, opening "The admirable number pi: / three point one four one." Szymborska won the Nobel Prize in Literature in 1996. The translation is in copyright, so quote only a line or two. [V Springer article citation; Marginalian]

**1985: Carl Sagan, *Contact*** (novel, Simon & Schuster, September 1985).
- In the final chapter, "The Artist's Signature", Ellie Arroway runs a program that computes π to enormous length. Deep in its digits, written **in base 11**, she finds a long run of 0s and 1s. Its length is a product of primes ("Is it a product of prime numbers?" "Yes, eleven of them."). Laid out as a square grid, the 1s draw **a perfect circle** inside a frame of 0s: a "signature" built into the universe itself. [V Wikipedia; MathFiction (Alex Kasman); quotes via Mendonça 2012]
- Caveats: the physicist J. Ricardo G. Mendonça ("Sagan Numbers", arXiv:1209.2348, 2012) points out that the novel implies the base rather than stating "base 11" outright. He also notes a mathematical slip: a product of **eleven** primes cannot be a perfect square (a square has an even number of prime factors), so it could not fill a square grid. He calls this poetic licence. The characters also speculate about "the ten-to-the-twentieth-power place", but I could not confirm whether the circle's position is fixed. [P]
- The 1997 film with Jodie Foster leaves out the π ending.

**1988: Umberto Eco, *Foucault's Pendulum*** (English translation by William Weaver, 1989). Its opening describes the pendulum's period as "governed by the square root of the length of the wire and by π, that number which, however irrational to sublunar minds, through a higher rationality binds the circumference and diameter of all possible circles". [V partly: quoted by Brendan McWilliams, *Irish Times*, 17 June 1999. Check the final clause against the book.]

**1993: *The Simpsons*, "Marge in Chains"** (season 4, episode 21; 6 May 1993). Apu tells the court, "I can recite pi to forty thousand places. The last digit is one." The writers asked David H. Bailey (then at NASA) for the 40,000th decimal. **Confirmed: the 40,000th decimal place of π is 1** [C; the 10 digits ending there are 2473837651]. [V Wikipedia; Bailey's blog]

**1993: *Doom*.** John Carmack typed π into the game's code from memory as 3.141592657. The correct value is 3.141592654, so the 9th decimal is wrong. Luke Gotszling's talk "Non-Euclidean Doom: what happens to a game when pi is not 3.14159…" (May Contain Hackers festival, Netherlands, 2022) showed the game still plays with π = 3 but breaks with π = 4. [V Scientific American; media.ccc.de] Good "π in games" box. Gotszling's talk was at a Dutch hacker camp, another Netherlands link.

**1995: *The Net*** (Sandra Bullock). Systems analyst Angela Bennett is sent a program with a small **π symbol** in the corner of a web page. Clicking it opens confidential government databases. π is the mark of the "Praetorians", whose Gatekeeper security software secretly contains a back door. [V Wikipedia/TV Tropes; Gizmodo]

**1996: Mike Keith's "Cadaeic Cadenza"** (3.4).

**1998: *π* (Darren Aronofsky's first feature).** A black-and-white thriller. Number theorist Max Cohen's computer, "Euclid", crashes after printing a **216-digit number**, which Wall Street speculators and Kabbalists both want. Max's mentor Sol suffered a stroke while trying to calculate π. Aronofsky won the **Directing Award at the 1998 Sundance Film Festival**. Budget about $60,000 (the figure varies between sources). [V Wikipedia; Sundance history]

**1999: *Sir Cumference and the Dragon of Pi*** by Cindy Neuschwander, illustrated by Wayne Geehan (Charlesbridge). A picture book much used in classrooms: Radius must find the magic number to turn his father, Sir Cumference, back from a dragon. [V]

**2001: Yann Martel, *Life of Pi*** (Man Booker Prize 2002).
- The hero is **Piscine Molitor Patel**, named after a Paris swimming pool, the Piscine Molitor. Classmates mock it as "Pissing". So at his new school in Pondicherry he writes his name on the blackboard, underlines "Pi" and adds **π = 3.14** with a large circle, renaming himself after the irrational number. [V study guides and Goodreads quote: "For good measure I added π = 3.14 and I drew a large circle…"] (I recall the line describing π as a Greek letter "that looks like a shack with a corrugated tin roof", but did not confirm it. [U])
- **Film:** directed by Ang Lee (2012). Eleven Oscar nominations and four wins, including Best Director. [V]

**2001: *The Simpsons*, "Bye Bye Nerdie"** (season 12, episode 16; 11 March 2001). Professor Frink silences a scientific conference by shouting "**Pi is exactly three!**" and the audience gasps. Writer Al Jean based it on the 1897 Indiana Pi Bill. [V Wikipedia; Simon Singh, *The Simpsons and Their Mathematical Secrets*, via search]

**2004–2011: Google.**
- 2004 IPO (Form S-1 filed 29 April 2004): the planned amount to raise was **$2,718,281,828**, which is *e* × 10⁹, not π. [V InfoWorld; SEC EDGAR filing index]
- 2005 follow-on offering: Google filed to sell **14,159,265** Class A shares, the first eight decimals of π (announced 18 August 2005; prospectus 14 September 2005). [V SEC 424B3 prospectus; Battelle's Search Blog; Fox News]
- 2011 Nortel patent auction (about 6,000 patents, end of June 2011): Google bid **$1,902,160,540** (Brun's constant, 1.902160…), **$2,614,972,128** (Meissel–Mertens constant, 0.2614972128) and **$3.14159 billion**. A consortium (Apple, Microsoft, RIM, Sony, Ericsson, EMC) won with **$4.5 billion**. A source told Reuters "Google was bidding with numbers that were not even numbers." [V Techdirt; iTnews; Engadget via Reuters]

**2005: Kate Bush, "π"** (album *Aerial*, 2005).
- A song about a man obsessed with calculating π. The chorus has her singing digits.
- **Which digits:** decimals 1–78, then a jump to decimals **101–137**, so **115 decimals** (116 digits including the 3). She leaves out decimals 79–100 (22 digits). [V Wikipedia "Aerial (album)"; Futility Closet 2017]
- **Are they right?** In November 2005 the blogger Chris McEvoy claimed she sang a wrong digit at the 54th decimal place (which is 0). He later accepted she does sing "zero" and withdrew the claim. Some outlets still repeat it (e.g. Far Out Magazine). The 22-digit jump is plainly deliberate, for the music. [P: the retraction is reported second-hand; the editor should listen to the track against a digit table]
- BBC Radio 4's *More or Less* playfully proposed the "**Kate Bush conjecture**": the exact digit sequence she sings appears somewhere in π, just not at the start. It is true if π is normal, so it is plausible but unproven. [V Futility Closet]
- A sequence from the song is used in *The Simpsons* "Mathlete's Feat" (season 26 finale, 17 May 2015). [V]

**2005: Hard 'n Phirm, "Pi"** (album *Horses and Grasses*; Chris Hardwick and Mike Phirman), with about 200 digits sung in harmony. The music video was directed by Keith Schofield. Release date varies between sources. [P]

**TeX and METAFONT (Donald Knuth).** TeX's version numbers converge to π and METAFONT's to *e*. After the "TeX tune-up of 2021" (January 2021) they are **TeX 3.141592653** and **METAFONT 2.71828182**. Knuth: his "last will and testament for TeX and METAFONT is that their version numbers ultimately become π and *e*, respectively. At that point they will be completely error-free by definition." He plans to check reported bugs again "at the end of years 2028, 2037, 2047, etc." [V cs.stanford.edu/~knuth/abcde.html; TUGboat 42:1] A planned final change makes METAFONT's banner print "Version e". [P]

**2011–2012: the "Pi Symphony" case, *Erickson v. Blake***, 839 F. Supp. 2d 1132 (D. Or. 2012), decided **14 March 2012** by Judge Michael H. Simon.
- Lars Erickson composed his "Pi Symphony" in 1992 by turning the digits of π into notes. Michael John Blake posted "What Pi Sounds Like" on YouTube (2011, the year Erickson sued [P]), also assigning digits to notes, with his own tempo and arrangement. Erickson sued for copyright infringement.
- Held: "**Pi is a non-copyrightable fact, and the transcription of pi to music is a non-copyrightable idea.**" Under the merger doctrine, an idea with essentially one way of expressing it cannot be protected. Erickson's copyright was "thin" and Blake's work did not infringe. Case dismissed. [V Willamette IP summary; Leagle (date, judge); quote as given by Eric Goldman's law blog]
- Classroom takeaway: anyone may turn π into music (activity 7.11).

**2012: Raspberry Pi** (first boards on sale February 2012). "Pi" comes from **Python**: co-founder Eben Upton said the board would boot into Python "just as a BBC Micro boots into BASIC". "Raspberry" follows the fruit-named computer firms Acorn, Apricot and Tangerine, and is also a nod to "blowing a raspberry". Upton has said he hated the name for the first year. [V Electronics For You interview; TechSpot interview; Computer.org] A UK (Cambridge) story.

**2012: *Pi in the Sky*.** On 12 September 2012, five skywriting planes, coordinated by the artist **ISHKY**, wrote **1,000 decimals of π** in dot-matrix numbers over the San Francisco Bay Area along a loop about 100 miles round. It was part of the ZERO1 Biennial. [V Wikipedia]

**2013: *Person of Interest*, "2 Pi R"** (season 2, episode 11; 3 January 2013). Harold Finch, posing as a substitute teacher, gives a speech about π, saying among other things that its digits contain every possible sequence. Useful as a "great speech, unproven claim" example. [V episode facts; the normality point, see 1.5e]

**2013–2026: Martin Krzywinski's π art.** Krzywinski is a genome scientist at Canada's Michael Smith Genome Sciences Centre. Every Pi Day since 2013 he has published striking π posters, for example circular digit-transition art built on an idea of Cristian Ilies Vasile and drawn with his Circos software. Series titles include "The piku" (2020) and "Art for the 5%" (2026). The website states no free licence; contact martink@bcgsc.ca for permission. Prints are sold through Fine Art America. [V mk.bcgsc.ca/pi/art] Excellent visual reference, but the book will need permission or its own versions.

**Also mentioned elsewhere in this file:** the 2010 *Tau Manifesto* (2.5); the AsapSCIENCE "Pi Song (100 digits)" (exists per Last.fm; not checked further [U]).

### 4.2 Games, briefly

- *Doom* (1993) and its slightly wrong π: see above. [V]
- I found no other well-documented π appearances in video games worth printing. Omit "π Easter egg" claims unless sourced.

---

## 5. π in public spaces

| Place | What it is | What it shows | Free photos? | Status |
|---|---|---|---|---|
| **Pieterskerk, Leiden (NL)**: memorial to Ludolph van Ceulen (1540–1610) | Van Ceulen spent years computing π by Archimedes' polygon method, reaching 35 decimals (20 in *Van den Circkel*, 1596). His original gravestone carried the result but was lost (Commons says around 1800). A replica memorial stone was **unveiled by the Prince of Orange on 5 July 2000** at "Pi in de Pieterskerk". It weighs **975 kg**, was designed and cut by **Cornelia Bakkum**, and was initiated by Hendrik Lenstra (paid for partly from his Spinoza Prize, with NWO). | **π to 35 decimals**: 3.14159265358979323846264338327950288 [C: digits 36–40 are 41971]. The original epitaph gave lower and upper bounds ending …288 and …289. The new stone also shows a curve meant to be a circle, wrapped on a cylindrical stone, which mathematician Frans Oort teased in NAW ("is that really a circle?"). | **Yes**: "File:Monument voor PI.jpg" on Wikimedia Commons, CC BY-SA 3.0, by A. L. Boon / Stichting Pieterskerk Leiden. Portraits of van Ceulen (title page of *Van den Circkel*, Rijksmuseum prints) are also on Commons. | [V] NAW 5/1 (2000) "Pi in de pers" and Henk Bos's lecture; Commons. Exact epitaph wording: [P], see NAW June 2000 "Het grafschrift van Ludolph van Ceulen" |
| **Exploratorium, Pier 15, San Francisco (US)**: the **Pi Shrine** | Brass plate set in the floor, focus of the Pi Day procession since 1988; moved to Pier 15 in 2013 | About 100 (or 108) digits spiralling inwards (see 2.1) | Commons has a 2007 photo of Larry Shaw at the Exploratorium (licence to check). Exploratorium press photos likely need permission. | [V/P] |
| **Karlsplatz / Opernpassage, Vienna (AT)**: ***Pi*** by Ken Lum (Canadian artist) | Permanent multimedia installation in a 130 m underground passage between the U-Bahn entrance and the Secession exit, near the Naschmarkt. Built January 2005–November 2006, opened December 2006. | π to **478 decimal places**, plus 16 illuminated cases of live-updating "factoids" (world population, malnourished children, growth of the Sahara this year, Wiener Schnitzels eaten in Vienna this year, people in love in Vienna…). Data partner: the SORA Institute. | **Yes**: Commons "Category:Pi (Vienna)" has 26 files. Check each file's licence. | [V] Wikipedia "Pi (art project)"; wien.info |
| **Palais de la Découverte, Paris (FR)**: the **Salle π** | Circular room whose dome-like ceiling has π's digits in large wooden characters, installed **1937** | **707 digits** from William Shanks's 1873 calculation, which was **wrong from the 528th decimal place** [C: Shanks's correct digits end at decimal 527]. The error was found in 1946 and corrected on the ceiling in 1949 (Wikipedia; a French source says 704 decimals have been shown since 1950). | Commons has "Daniel Tammet PI Palais de la découverte Paris.jpg" (CC BY-SA 4.0, 2018), a portrait of the memory champion that seems to have the room behind him. Check it. | [V] Wikipedia. **Status:** the museum is closed for renovation and its June 2026 press kit gives a **reopening date of March 2027**. I found no confirmation that the Salle π will return. [U] |
| **Charles River Esplanade, Boston (US)** | A bench plaque with no words, just **the first 100-plus digits of π**; donor unknown | digits only | not checked | [P] Atlas Obscura (via search; page blocked) |
| **Mathematikum, Gießen (DE)** | Hands-on maths museum (opened 2002) | No permanent outdoor π monument found. Has a "find your birthday in π" exhibit (in its travelling exhibition), Pi Day events, and hosted a 2004 π-reading record (see 2.9). | Commons has many exterior photos (e.g. "2026-02-13 Mathematikum Gießen …jpeg") | [P]. I found no π staircase or façade. [U] |
| **Sky over the San Francisco Bay Area (US)**: *Pi in the Sky* (ISHKY, 12 Sept 2012) | Temporary skywriting artwork | 1,000 decimals in the sky | press photos only (not checked) | [V] |
| **Seattle (US)** | A blog photo credited to Niall Kennedy (philnel.com, Pi Day 2015) shows a "π sculpture in Seattle" | unidentified | — | **[U]**: no artwork found in Seattle's public-art lists or elsewhere. Do not print without a name and location. |

Picture-research tips: (1) The Leiden stone and the Vienna passage are the two best free-licence options. (2) Wikimedia Commons' search API rate-limited me, so licences were checked only for the Leiden and Tammet files. (3) A UK option: commission a photo of a school's own π paper chain or π playground painting.

---

## 6. Quotes about π (with attribution checks)

### 6.1 Verified (safe to print with the attribution given)

1. **Augustus De Morgan**, *A Budget of Paradoxes* (1872, published after his death), on circle-squarers: "Let him also say what this mysterious 3.14159... really is, which comes in at every door and window, and down every chimney, calling itself the circumference to a unit of diameter." The next sentence: "This most impudent and successful impostor holds false title-deeds in his hands, and invites examination." [V Project Gutenberg eBook 26408, Volume II]
2. **Simon Newcomb**, *Elements of Geometry* (1881): ten decimals of π are "sufficient to give the circumference of the earth to the fraction of an inch". [V Quote Investigator, 14 July 2018] The often-added clause that "thirty decimal places would give the circumference of the whole visible universe to a quantity imperceptible with the most powerful microscope" appears in MacTutor's Newcomb quotations, but Quote Investigator's excerpt does not show it. [P]
3. **Marc Rayman, NASA/JPL** ("How Many Decimals of Pi Do We Really Need?", JPL Edu, 2016, updated 2022 and 2026): JPL's most precise navigation uses **3.141592653589793** (15 decimals). In the current version of the page, for a circle 40 billion miles across (a Voyager-scale example), using that value of π would make the circumference wrong by "little more than half an inch (about 1.5 centimeters)" [V; my check: (π − 3.141592653589793) × 40 billion miles ≈ 1.5 cm [C]]. (The 2016 original used a smaller circle, so older reprints quote different numbers.) For the observable universe (radius about 46 billion light years), "37 decimal places (38 digits, including the number 3 to the left of the decimal point) would be quite sufficient" to get the circumference right to within the width of a hydrogen atom. [V jpl.nasa.gov] My check: universe diameter ÷ hydrogen atom ≈ 8 × 10³⁶, which fits [C].
4. **Umberto Eco**, *Foucault's Pendulum* (1988; trans. William Weaver 1989): "I knew that the period was governed by the square root of the length of the wire and by π, that number which, however irrational to sublunar minds, through a higher rationality binds the circumference and diameter of all possible circles." [V for most of the sentence via the *Irish Times* 1999; check the end against the book]
5. **Donald Knuth** (TeX errata page): "My last will and testament for TeX and METAFONT is that their version numbers ultimately become π and e, respectively. At that point they will be completely error-free by definition." [V]
6. **Judge Michael H. Simon**, *Erickson v. Blake* (14 March 2012): "Pi is a non-copyrightable fact, and the transcription of pi to music is a non-copyrightable idea." [V via the Goldman law blog]
7. **Professor Frink**, *The Simpsons* "Bye Bye Nerdie" (2001): "Pi is exactly three!" [V]
8. **Apu**, *The Simpsons* "Marge in Chains" (1993): "I can recite pi to forty thousand places. The last digit is one." [V]
9. **Douglas Hofstadter**, *Metamagical Themas* (1985): his "never-attained ambition" was to memorise π up to the six 9s at decimal 762, so he could recite them and end with "and so on!" [V via Wikipedia's summary; check the exact wording in the book]
10. **Wisława Szymborska**, "Pi" (1976; trans. Barańczak and Cavanagh): "The admirable number pi: / three point one four one." [V] Copyright translation: use only a short extract.
11. **Benjamin Peirce** (Harvard, 19th century), after proving Euler's formula in a lecture: "Gentlemen, that is surely true, it is absolutely paradoxical; we cannot understand it, and we don't know what it means. But we have proved it, and therefore we know it must be the truth." Source: Kasner & Newman, *Mathematics and the Imagination* (1940), via MacTutor. [P: the story varies. In W. E. Byerly's 1925 account the formula was e^(π/2) = i^(−i), not e^(iπ) = −1.]

### 6.2 Misattributed or unverified (do not print as given)

- **"Noli turbare circulos meos!"** ("Do not disturb my circles!"), Archimedes' supposed last words. The only ancient source, Valerius Maximus (*Memorable Doings and Sayings* VIII.7, 1st century AD), has Archimedes asking a soldier "noli … istum disturbare" (do not disturb that [sand/drawing]). The famous Latin wording is modern, and Plutarch's account has no such line. Print as "legend says…". [V Wikipedia "Noli turbare circulos meos!"]
- **The Feynman point.** See 1.5e. [MYTH as attribution]
- **"How I want a drink…" by Sir James Jeans.** Traditional; see 3.3. [P]
- **"Probably no symbol in mathematics has evoked as much mystery, romanticism, misconception and human interest as the number pi."** Usually credited to William L. Schaaf (*Nature and History of π*, 1967). I found it only on a blog (which spells him "Schaff"), so the wording and source are unverified. [U]
- **Spock's exact line** ("Computer, this is a Class A compulsory directive. Compute to the last digit the value of pi.") is widely quoted, but I saw only paraphrases. [P]
- **Life of Pi "shack with a corrugated tin roof"** (see 4.1). [U]

---

## 7. Classroom activities for Pi Day (ages 11–18)

**Curriculum codes used.** KS3 = National Curriculum in England, Key Stage 3 programme of study (paraphrased, not quoted). GCSE codes are from the DfE subject content as printed in the AQA 8300 specification (checked): **G9** circle definitions and properties; **G17** "know the formulae: circumference of a circle = 2πr = πd, area of a circle = πr²", perimeters and areas of circles, surface area and volume of spheres, cones and so on; **G18** "calculate arc lengths, angles and areas of sectors of circles"; **N8** calculating exactly with multiples of π; **P3** "relate relative expected frequencies to theoretical probability…"; **P5** "understand that empirical unbiased samples tend towards theoretical probability distributions, with increasing sample size". A-level links are given by topic (Pure: radians, sequences and series, numerical methods, integration; Statistics: binomial and normal distributions).

**Accuracy figures** in "Expected result" were computed by exact probability or simulation [C]. "95% range" means about 19 of every 20 groups should land in that interval.

---

### 7.1 Circle hunt: plot C against d (the gradient is π)

- **Level:** Year 7–9 (KS3 circles; direct proportion and straight-line graphs); GCSE G9, G17. An A-level extension uses regression.
- **Time:** 45–60 min.
- **Materials:** 8–12 round objects from about 2 cm to 30+ cm across (coins, bottle tops, tins, mugs, rolls of tape, plates, a bin, a bike wheel); string or strips of paper; rulers, tape measures and callipers if you have them; graph paper or a spreadsheet.
- **Steps:**
  1. In pairs, measure each object's diameter d (across the widest part, through the centre) and circumference C (wrap string once round, mark it, straighten and measure). Record in cm to 1 decimal place.
  2. Work out C ÷ d for each object. Discuss the spread.
  3. Plot C (vertical) against d (horizontal). Draw the best straight line **through the origin** and explain why it must pass through (0, 0).
  4. Read off the gradient as a value for π. Pool every pair's data in one class spreadsheet and plot it all.
- **Expected result:** with careful measuring, random errors alone give a gradient within about ±0.03 of π (simulated: 95% range 3.11–3.17 for 10 objects) [C]. In practice, systematic errors are bigger: string stretches or overlaps, and diameters measured slightly off-centre come out short, which pushes C ÷ d up. Typical class values are **3.0–3.3**, with small objects worst. Good discussion: "Which objects gave the worst ratio, and why?"
- **Extension:** add the 20p and 50p coins and see activity 7.21. A-level: least-squares line through the origin, gradient = Σxy / Σx²; residual plot.
- **Tip:** the round £1 coin was replaced in 2017 by a 12-sided coin, so ask whether it counts as a circle.

### 7.2 Cut and rearrange: why the area is πr²

- **Level:** Year 7–9 (KS3 area of circles); GCSE G17.
- **Time:** 30 min.
- **Materials:** paper circles of radius 8–10 cm (two colours, one for each half), scissors, glue, protractors.
- **Steps:**
  1. Fold or draw to divide a circle into 8 equal sectors (45° each). Colour one half of the circle.
  2. Cut the sectors out. Arrange them alternately point-up and point-down, coloured half on top, to make a bumpy "parallelogram".
  3. Repeat with 16 sectors (22.5°). The shape gets closer to a rectangle.
  4. Its height is about r. Its length is about half the circumference, πr. So the area is about πr × r = πr².
- **Expected result:** an informal proof, not a number. With 16 sectors the shape is visibly almost a rectangle.
- **Extension:** do the same with rings (like an onion) cut along a radius and unrolled into a triangle of base 2πr and height r, giving area ½ × 2πr × r. Link to the integration idea (A-level).

### 7.3 Counting squares: π on graph paper

- **Level:** Year 7–8 (KS3 area; estimation; bounds).
- **Time:** 30–40 min.
- **Materials:** 1 cm squared paper, compasses, coloured pencils (a sheet of 5 mm paper for the extension).
- **Steps:**
  1. Put the compass point on a grid crossing and draw a circle of radius 10 cm.
  2. Count the squares **completely inside** (lower bound) and the squares **at least partly inside** (upper bound). Divide each by r² = 100.
  3. Use the rule "count a square if more than half of it is inside" for a better estimate.
- **Expected result** [C, circle centred on a grid point]:

| radius (squares) | completely inside | at least partly inside | bounds for π | midpoint | "more than half" rule* |
|---|---|---|---|---|---|
| 5 | 60 | 88 | 2.40 – 3.52 | 2.96 | 80 → 3.20 |
| 10 | 276 | 344 | 2.76 – 3.44 | 3.10 | 316 → 3.16 |
| 20 | 1,176 | 1,324 | 2.94 – 3.31 | 3.125 | 1,264 → 3.16 |
| 50 | 7,644 | 8,024 | 3.06 – 3.21 | 3.13 | — |

  *Counted as "square's centre is inside the circle", which is close to the "more than half" rule. Pupils' own counts will differ by a few squares.
- **Extension:** plot the bounds against radius to see them squeeze towards π. Mention Gauss's circle problem (count lattice points inside a circle). Repeat on 5 mm paper.

### 7.4 Archimedes' polygons in a spreadsheet

- **Level:** Year 10–13 (GCSE G9 and trigonometry; A-level sequences and iteration). Without the trigonometry, a version works from Year 9.
- **Time:** 50–60 min (plus 10 min of history: Archimedes used 96 sides, about 250 BC).
- **Materials:** Excel, Google Sheets or similar; a drawing of a hexagon inside and outside a circle of diameter 1.
- **Steps:**
  1. Explain: for a circle of diameter 1, π is the perimeter. The inscribed hexagon's perimeter is 3 and the circumscribed hexagon's is 2√3 ≈ 3.464, so 3 < π < 3.464.
  2. Set up columns: A = number of sides, B = outside perimeter, C = inside perimeter.
     - A2: `6`  B2: `=2*SQRT(3)`  C2: `3`
     - A3: `=2*A2`  B3: `=2*B2*C2/(B2+C2)`  C3: `=SQRT(B3*C2)`
     - Fill down to row 12 or more. (These are Archimedes' doubling rules: the new outside perimeter is the harmonic mean of the old pair, and the new inside perimeter is the geometric mean of the new outside and old inside. **No π is used anywhere**, so the method is honest.)
  3. Optional check column (A-level): `=A2*SIN(PI()/A2)`. This uses π, so it only checks the result.
- **Expected result** [C]:

| sides | inside (lower) | outside (upper) |
|---|---|---|
| 6 | 3.000000 | 3.464102 |
| 12 | 3.105829 | 3.215390 |
| 24 | 3.132629 | 3.159660 |
| 48 | 3.139350 | 3.146086 |
| **96** | **3.141032** | **3.142715** |
| 192 | 3.141452 | 3.141873 |
| 384 | 3.141558 | 3.141663 |
| 768 | 3.141584 | 3.141610 |
| 1,536 | 3.141590 | 3.141597 |
| 3,072 | 3.1415921 | 3.1415937 |
| 6,144 | 3.14159252 | 3.14159293 |

  Archimedes' own result: 223/71 (3.14085) < π < 22/7 (3.14286). His fractions are slightly cruder than the exact 96-gon values because he rounded square roots by hand.
- **Extension:** each doubling cuts the gap by about a factor of 4. How many doublings for 35 decimals? Van Ceulen reportedly used a polygon with 2⁶² sides [P]. My check: a 2⁶²-gon's error is about 2 × 10⁻³⁷, enough for 35 decimals [C]. Compare Zu Chongzhi's 355/113 (correct to 6 decimals).

### 7.5 Buffon's needle with matches or cocktail sticks

- **Level:** Year 9–11 (GCSE P3, P5: relative frequency); A-level (the derivation by integration; binomial variation).
- **Time:** 40 min (+20 min for the A-level derivation).
- **Materials:** for each group, 10–20 identical **used matchsticks with heads removed**, wooden coffee stirrers or blunt cocktail sticks; an A3 sheet with parallel lines spaced **exactly the stick length** apart (or wider); a tally sheet. Do not use sewing needles.
- **Steps:**
  1. Measure the stick length l and line spacing d.
  2. Drop the sticks from about 30 cm, scattered and spinning. Count how many land crossing a line (a stick touching a line counts as crossing). Repeat until you have N = 100 drops.
  3. The probability of crossing is **P = 2l/(πd)**. So **π ≈ 2lN/(dX)**, where X is the number of crossings. With l = d this is simply 2N/X.
  4. Put every group's totals into one class table and recompute.
- **Expected result** (l = d, P = 2/π ≈ 0.637) [C]:
  - N = 100: expect about 64 crossings (± about 5). 95% of groups get π between **2.74 and 3.70**, and half get between 2.99 and 3.33.
  - N = 300: 95% range 2.90–3.43. N = 1,000: 3.00–3.30. **Whole class pooled (e.g. 30 groups × 100 = 3,000 drops): 3.06–3.23.**
  - If sticks are shorter than the spacing (e.g. l = 6.5 cm, d = 8 cm), P = 0.517.
- **Discussion and extension:**
  - Statistics lesson: the estimate improves only like 1/√N, so 100 times more drops gives just one extra correct digit.
  - **Lazzarini (1901)** reportedly got 3.1415929 (that is 355/113) from 3,408 throws. Statisticians since (Gridgeman 1960; Badger 1994) have argued the result was almost certainly engineered by choosing when to stop. A lesson about scientific honesty. [P]
  - **Buffon's noodle:** bend the sticks. The *expected number* of crossings still depends only on length.
  - A-level derivation: for angle θ, the chance of crossing is l sin θ / d. Average over θ from 0 to π: (1/π)∫₀^π (l sin θ / d) dθ = 2l/(πd).
  - Simulation code: 7.6.

### 7.6 Monte Carlo π: rice grains, and random numbers in Python, Scratch and Excel

- **Level:** Year 8–13 (KS3/GCSE P3, P5; computing crossover; A-level statistics: binomial standard error).
- **Time:** 30 min (rice) + 30 min (computer).
- **Materials:** (a) a square target (e.g. 30 cm × 30 cm) with a quarter circle of radius 30 cm drawn from one corner, a cup of rice or dried lentils, a tray to catch bounces; (b) computers.
- **Steps (rice):** sprinkle grains evenly from above, count grains inside the quarter circle (I) and inside the square (N), and estimate **π ≈ 4I/N**. Honest note: grains bounce and clump and you cannot sprinkle perfectly evenly, so expect errors of 5–10%. This is the reason to move to random numbers.
- **Steps (computer):** choose random points (x, y) with 0 ≤ x, y < 1. A point is inside if x² + y² < 1. π ≈ 4 × (fraction inside).
  - **Excel/Sheets:** A2 `=RAND()`, B2 `=RAND()`, C2 `=IF(A2^2+B2^2<1,1,0)`, fill down to row 1001, then `=4*AVERAGE(C2:C1001)`. Press F9 to re-run and watch the estimate jump about.
  - **Python:**
    ```python
    import random
    N = 1000
    inside = sum(1 for _ in range(N) if random.random()**2 + random.random()**2 < 1)
    print(4 * inside / N)
    ```
  - **Scratch:** variables x, y, inside, n. Repeat 1000: set x to (pick random 0.0 to 1.0), set y to (pick random 0.0 to 1.0). If x·x + y·y < 1, change inside by 1. Then say 4 × inside / 1000. (Scratch gives decimals when a bound is written with a decimal point.) Optional: use the pen to plot red and blue dots, which makes a great display.
- **Expected result** [C] (one standard deviation of the estimate is 4√(p(1−p)/N) with p = π/4):

| N | 95% of estimates within |
|---|---|
| 100 | π ± 0.32 |
| 1,000 | π ± 0.10 |
| 10,000 | π ± 0.03 |
| 100,000 | π ± 0.01 |

  Five sample runs with N = 1,000: 3.196, 3.212, 3.172, 3.092, 3.160.
- **Extension:** plot the running estimate against N on a log scale. Discuss why 1,000,000 points give only about 3 reliable decimals. A-level: confidence intervals.

### 7.7 Coprime pairs: π from dice (6/π²)

- **Level:** Year 9–11 (HCF; relative frequency P3, P5); A-level (series; the Basel problem as enrichment).
- **Time:** 30–40 min.
- **Materials:** pairs of dice, or a spreadsheet or Python for big random numbers.
- **Background:** two whole numbers are **coprime** if their highest common factor is 1. For large random whole numbers, P(coprime) → 6/π² ≈ 0.6079. So **π ≈ √(6 ÷ proportion coprime)**.
- **Steps:**
  1. Roll two dice and record whether the pair is coprime (e.g. (4, 6) is not, because both are divisible by 2; (4, 5) is). Pool the class's results.
  2. Compute √(6/p).
  3. Then do it with big numbers. Sheets/Excel: `=IF(GCD(RANDBETWEEN(1,1000),RANDBETWEEN(1,1000))=1,1,0)` filled down 1,000 rows, then `=SQRT(6/AVERAGE(range))`. Python: `math.gcd(random.randint(1,1000), random.randint(1,1000)) == 1`.
- **Expected result** [C], an important honesty point. **Ordinary dice are biased**: with numbers 1–6, exactly 23 of the 36 ordered pairs are coprime (p = 0.639), so even infinitely many rolls give **π ≈ 3.06**. With 100 rolls, 95% of classes get 2.87–3.33 (mean about 3.07). The bias shrinks with bigger ranges:

| numbers from 1 to | exact proportion coprime | "π" from infinitely many pairs |
|---|---|---|
| 6 (ordinary dice) | 23/36 = 0.639 | 3.064 |
| 10 (d10) | 63/100 = 0.630 | 3.086 |
| 20 (d20) | 255/400 = 0.6375 | 3.068 |
| 100 | 6,087/10,000 = 0.6087 | 3.140 |
| 1,000 | 0.608383 | 3.1404 |

  Random-sampling spread with large numbers: about ±0.25 for 100 pairs and ±0.08 for 1,000 pairs (95%).
- **Extension:** why 6/π²? Link to 1 + 1/4 + 1/9 + 1/16 + … = π²/6 (Euler, 1730s). Spreadsheet the partial sums: they converge slowly.

### 7.8 Pendulum π

- **Level:** Year 10–13 (GCSE Physics, period and frequency; A-level Physics simple harmonic motion; A-level Maths linear modelling).
- **Time:** 45 min.
- **Materials:** string, a bob (large nut or washer), clamp stand, metre rule, stopwatches (phones), protractor.
- **Theory:** for small swings T = 2π√(L/g), where L is measured to the **centre** of the bob and g = 9.81 m/s². So π = T / (2√(L/g)).
- **Steps:**
  1. Set L = 1.00 m. Pull the bob aside by less than 10° and release.
  2. Time **20 complete swings** (there and back = 1). Repeat 3 times and average. T = total ÷ 20.
  3. Compute π. Then vary L (0.25, 0.5, 0.75, 1.0, 1.25 m), plot **T² against L**, and get π from the gradient: gradient = 4π²/g, so π = √(gradient × g)/2.
- **Expected result** [C]: T(1.00 m) = 2.006 s (20 swings ≈ 40.1 s); T(0.25 m) = 1.003 s; T(0.5 m) = 1.419 s; T(1.5 m) = 2.457 s. Gradient of T² against L = 4.02 s²/m. Reaction-time error of about 0.2 s over 20 swings is about 0.5%. Typical class results: **3.10–3.18**. Bigger swings make T longer: +0.05% at 5°, +0.19% at 10°, +0.77% at 20°, +1.7% at 30°.
- **Honest note:** this uses g, which was itself measured with pendulums or free fall. It is better framed as "checking that π is in the swing" than as an independent measurement.
- **Extension:** a pendulum whose half-swing takes exactly 1 s (a "seconds pendulum") has length g/π² ≈ 0.994 m, which is why g ≈ π² ≈ 9.87. The seconds pendulum was considered as a definition of the metre in the 1790s, before the meridian definition was chosen. [P: well known, check before printing]

### 7.9 Weighing a circle (own idea)

- **Level:** Year 8–11 (area; ratio).
- **Time:** 30 min.
- **Materials:** thick card of even thickness (e.g. 160–300 gsm), compasses, scissors, **0.01 g scales** (jewellery or science-department scales). Kitchen scales that read to 1 g are too coarse.
- **Steps:** cut a 20 cm × 20 cm square and a circle of radius 10 cm from the same sheet. Weigh both. Since mass is proportional to area, m(circle) / m(square) = π/4, so **π = 4 × m(circle) / m(square)**.
- **Expected result** [C]: with 160 gsm card the square weighs about 6.4 g and the circle about 5.0 g. Card thickness varies by 1–2%, so expect 3.08–3.20. Several layers or bigger shapes help.
- **Extension:** weigh a cut-out map of the UK to find its area. Weigh a circle and a square cut from aluminium foil.

### 7.10 The coin-rolling paradox

- **Level:** Year 7–11 (circumference; rotation); a great starter.
- **Time:** 15–20 min.
- **Materials:** two identical coins (2p coins are ideal), a mark on one coin's edge (sticky dot or marker).
- **Steps:** hold one coin still. Roll the other round its edge without slipping until it returns to the start. **Predict first** how many times it turns (most people say once).
- **Expected result:** it turns **twice**. Its centre travels round a circle of radius 2r, a distance of 2π(2r) = 4πr, and rolling that far on a coin of circumference 2πr gives 2 turns. In general: rolling round the outside of a circle of radius R gives R/r + 1 turns, and round the inside R/r − 1.
- **Extension:** roll round a ring of six touching coins (answer: 4 turns; see section 8). Link: Earth turns about 366.25 times a year relative to the stars but 365.25 times relative to the Sun, for the same reason.

### 7.11 Turning digits into music

- **Level:** Year 7–9 (KS3 maths and music crossover). Good for mixed-age clubs.
- **Time:** 30–60 min.
- **Materials:** glockenspiels or chime bars, keyboard, free notation software, Scratch (music extension) or Python.
- **Steps:**
  1. Map digits to the C major scale: 1 = C, 2 = D, 3 = E, 4 = F, 5 = G, 6 = A, 7 = B, 8 = high C, 9 = high D, 0 = rest.
  2. Write out the first 20–40 digits as notes and play them. The first twelve digits (3.14159265358) give **E C F C G D′ D A G E G C′** [C].
  3. Groups choose a rhythm, a left-hand drone or chords, and compare with *e* (2.71828…) or √2.
- **Expected result:** a tune that never repeats exactly. Discuss whether it "sounds random".
- **Context:** a US court ruled in 2012 that turning π into music is an idea anyone may use (4.1), so pupils' tunes are their own. Kate Bush's "π" (2005) sings the digits.
- **Extension:** use the digits as durations or loudness. Map digit pairs to a 100-note pentatonic grid.

### 7.12 The π paper chain

- **Level:** all ages; good whole-school or tutor-group project.
- **Time:** ongoing (a week of tutor time); 20 min for the analysis.
- **Materials:** paper strips (about 20 cm × 2.5 cm) in 10 colours, one colour per digit, glue sticks or staplers, a printed digit list, a colour key poster.
- **Steps:** each link is one digit, in order. Tutor groups each take 100 digits (group 1: decimals 1–100, group 2: 101–200, and so on). Join the sections on Pi Day and hang the chain along a corridor.
- **Strips needed per colour** [C]:

| digit | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| first 101 digits (3 + 100 decimals) | 8 | 8 | 12 | 12 | 10 | 8 | 9 | 8 | 12 | 14 |
| first 315 digits (3 + 314 decimals) | 29 | 31 | 36 | 33 | 38 | 28 | 34 | 21 | 35 | 30 |
| first 1,001 digits | 93 | 116 | 103 | 103 | 93 | 97 | 94 | 95 | 101 | 106 |

  First 101 digits for the make sheet: 3. 1415926535 8979323846 2643383279 5028841971 6939937510 5820974944 5923078164 0628620899 8628034825 3421170679 [C]
- **Expected result:** a chain of 100s of links. Measure one link and multiply for the length (my estimate is about 4–5 cm per link, so 1,000 links ≈ 45 m; measure your own). Spot the **six 9s at decimals 762–767** if you go past 762.
- **Extension:** do the colours look evenly mixed? Tally frequencies. With 1,000 decimals each digit appears 93–116 times [C]. A-level/Further Maths: chi-squared goodness-of-fit test.

### 7.13 π skyline and π walk (digit art)

- **Level:** Year 7–9 (bar charts, angles, coordinates; art crossover). The walk links to random walks for A-level.
- **Time:** 40–60 min.
- **Materials:** 1 cm squared paper, felt tips, rulers and protractors; or Python turtle / Scratch pen.
- **Skyline steps:** draw a bar for each digit, with height = digit in cm and one colour per digit, to make a city skyline. Add windows and a night sky. The first 30–50 digits make a good A3 piece.
- **Walk steps:** start in the middle of the page. For each digit d, draw a line 1 cm long in direction 36° × d (0 = east, then anticlockwise). Python:
  ```python
  import turtle
  from mpmath import mp
  mp.dps = 1010
  digits = str(mp.pi).replace('.', '')
  t = turtle.Turtle(); t.speed(0)
  for ch in digits[1:1001]:
      t.setheading(36 * int(ch))
      t.forward(5)
  turtle.done()
  ```
- **Expected result** [C]: the walk wanders like a random walk. After 100 steps it ends 4.0 steps from the start, after 1,000 steps 29.9 and after 10,000 steps 99.0. A typical random walk ends about √N steps away (10, 31.6 and 100).
- **Extension:** compare a π walk with a walk using a calculator's random digits or the digits of 1/7 (which repeat and make a closed pattern). For design inspiration, look at Martin Krzywinski's and Cristian Vasile's π art, but make your own (their work is copyright).

### 7.14 Pilish and piku writing contest

- **Level:** Year 7–13 (English crossover; inclusive for pupils who prefer words to numbers).
- **Time:** set as a week-long challenge; 20 min judging.
- **Rules to print:**
  - **Pilish:** the number of letters in each word gives the next digit of π. A 10-letter word = 0. Punctuation and apostrophes do not count. (Optional "standard Pilish": an 11+-letter word gives two digits.) Score = number of correct digits before the first mistake. Tie-break on style.
  - **Piku:** three lines of 3, 1 and 4 syllables. Optional advanced version: carry on with 1, 5, 9, 2, 6 syllables.
- **Checker:** in a spreadsheet, put one word per row with `=LEN(A2)`. Or in Python:
  ```python
  import re
  text = "How I want a drink, alcoholic of course"
  print(''.join(str(len(w) % 10) for w in re.findall(r"[A-Za-z]+", text)))   # -> 31415926
  ```
  (This simple version treats "can't" as two words; tell pupils to avoid apostrophes.)
- **Expected result:** most pupils reach 10–20 digits. The first zero is at **decimal place 32**, so 31 decimals need no 10-letter word [C].
- **Extension:** piems in other languages: French "Que j'aime à faire apprendre…", German with π itself as a one-letter word, Dutch where "ij" counts as one letter (3.3). Read Mike Keith's "Near a Raven" (740 digits).

### 7.15 Memorisation contest

- **Level:** all ages.
- **Time:** heats in tutor time; 20–30 min final.
- **Materials:** judges' sheets with the first 1,000 digits in blocks of 10 (printed from the script in the appendix), a stopwatch, certificates.
- **Formats:**
  1. **Classic:** recite until the first mistake; score = correct decimals.
  2. **One minute** (the Guinness format): as many correct decimals as possible in 60 s. Benchmark: 280, by a 10-year-old from Bristol (February 2025).
  3. **Team relay:** each pupil adds 10 digits.
- **Teach techniques beforehand** (section 3.2): blocks of 10, a song, the major system or a memory palace. Show the 70,000-digit record, done blindfolded in about 10 hours.
- **Expected result:** most pupils learn 10–30 digits in a week. Keen pupils reach 100+. School records often reach a few hundred.
- **Inclusion tip:** run a parallel "write the longest correct piem" or "best π poster" prize.

### 7.16 π treasure hunt (stations with padlock codes)

- **Level:** Year 7–11 (GCSE G17, N8: exact answers in terms of π).
- **Time:** 40–60 min.
- **Materials:** 8 clue cards hidden around the room or school, a lockbox with an 8-digit code (or several 4-digit padlocks), and a prize (pies or biscuits).
- **Clue set (answers spell 3 1 4 1 5 9 2 6):**
  1. Round π to the nearest whole number. → **3**
  2. A circle has area π cm². What is its radius in cm? → **1**
  3. A circle has diameter 4 cm. What is its circumference divided by π? → **4**
  4. A circle has circumference 2π cm. What is its radius? → **1**
  5. A circle has area 25π cm². What is its radius? → **5**
  6. A circle has circumference 9π cm. What is its diameter? → **9**
  7. A circle has circumference 4π cm. What is its radius? → **2**
  8. A circle has area 36π cm². What is its radius? → **6**
- **Harder versions:** use sector areas (G18), volumes of spheres (4/3 πr³ = 36π gives r = 3), or A-level radians (the angle in radians of a sector with arc length 5 and radius 5 → 1).
- **Expected result:** teams reach 31415926 and open the box. Each clue card can also carry a π fact from this book.

### 7.17 "Pie-π" bake-off with measuring

- **Level:** all ages (food tech crossover).
- **Time:** baking at home or in food tech; 30 min judging.
- **Materials:** home-made pies or tarts in round tins, flexible tape measures, rulers, calculators, a judging sheet. Check **allergens** (nuts and gluten) and food-hygiene rules, and label every pie.
- **Steps:** each team measures its pie's circumference (tape round the rim) and diameter (several directions, then average) and computes C ÷ d. Prizes for: closest to π, best π decoration (digits in pastry), and best value ("area per £": πr² ÷ cost).
- **Expected result:** a fluted crust adds length, so values of 3.1–3.3 are typical. A good discussion of measurement error.
- **Extension:** is a 25 cm pie twice as much as two 12.5 cm pies? No: 4 times one small pie's area, so twice two small pies. See the pizza puzzle (section 8).

### 7.18 Find your birthday in π (own idea; the Mathematikum has a similar exhibit)

- **Level:** Year 7–13 (probability; searching; programming).
- **Time:** 20–30 min.
- **Materials:** computers with Python, or a printed table of the first 10,000 decimals for a DDMM search.
- **Steps:** search π's decimals for your birthday as DDMM (4 digits), then DDMMYY (6 digits). Python:
  ```python
  from mpmath import mp
  mp.dps = 1_000_010
  decimals = str(mp.pi)[2:]          # decimals[0] is the 1st decimal place
  def where(s): return decimals.find(s) + 1   # 0 means not found
  print(where('1403'), where('140315'))
  ```
  (Takes about a second; tested: '1403' gives 6053 and '140315' gives 85866.)
- **Expected result** [C]:
  - Every DDMM date appears within the first **61,000** decimals. The latest is 12 March ("1203") at decimal 60,872. The earliest is 23 July ("2307") at decimal **63**. 229 of the 366 dates appear within the first 10,000 decimals.
  - Pi Day "1403" first appears at decimal 6,053. "2207" (Pi Approximation Day) at 2,372. Christmas "2512" at 1,841.
  - For pupils born 2008–2015, about **63%** of DDMMYY birthdays appear in the first million decimals. Einstein's (140379) is at decimal 227,481.
- **Extension (probability):** why 63%? A 6-digit string has a 1-in-a-million chance at each position, so over a million positions the chance of at least one appearance is about 1 − e⁻¹ ≈ 0.63. This is also why a 4-digit date is almost certain to be found within about 50,000 decimals.

### 7.19 Series race (A-level)

- **Level:** Year 12–13 (A-level Pure: sequences and series; numerical methods; Further Maths: Maclaurin series).
- **Time:** 50 min.
- **Materials:** spreadsheet or Python.
- **Steps:** each group builds one formula and races to 5 correct decimals:
  - **Leibniz:** π = 4(1 − 1/3 + 1/5 − 1/7 + …)
  - **Nilakantha:** π = 3 + 4/(2·3·4) − 4/(4·5·6) + 4/(6·7·8) − …
  - **Wallis:** π/2 = (2/1 · 2/3)(4/3 · 4/5)(6/5 · 6/7)…
- **Expected result** [C]: Leibniz gives 3.0418 after 10 terms, 3.1316 after 100 and 3.1406 after 1,000; it needs about 100,000 terms for 5 decimals. Nilakantha gives 3.14141 after 10 terms. Wallis gives 3.1408 after 1,000 factor pairs. Conclusion: some series are far faster than others, which is why record computations use Ramanujan-type series and the Chudnovsky formula (see the history chapter).
- **Extension:** speed up Leibniz by averaging consecutive partial sums. Derive Leibniz from the series for arctan x at x = 1.

### 7.20 Playground circle and trundle wheel (own idea)

- **Level:** Year 7–9 (KS3 circles; practical measurement).
- **Time:** 30 min outdoors.
- **Materials:** a long rope or tape, chalk, a trundle wheel, cones.
- **Steps:** one pupil stands at the centre holding a rope (radius 3–5 m) while another walks round chalking the circle. Measure the circumference with the trundle wheel and compute C ÷ (2r). Then ask: how many turns does the trundle wheel make (its own circumference is usually 1 m)?
- **Expected result:** 3.0–3.25, depending on rope stretch and how wobbly the chalk line is. For r = 4 m, C ≈ 25.1 m.
- **Extension:** draw a giant π symbol (the Holyhead school's idea) or a human π-digit display for a photo from an upstairs window.

### 7.21 The 50p puzzle: curves of constant width (own idea)

- **Level:** Year 9–13 (GCSE G9, G17; enrichment).
- **Time:** 30 min.
- **Materials:** 20p and 50p coins, callipers or two rulers, thread; card and compasses for making Reuleaux triangles.
- **Steps:**
  1. Measure the "diameter" of a 50p across many directions (between parallel rulers). It is the same every way: the coin has **constant width**, which is why it rolls in vending machines.
  2. Wrap thread round its edge to measure the perimeter. Compare with π × width.
  3. Construct a Reuleaux triangle with compasses (centre each arc on a vertex of an equilateral triangle) and check the same.
- **Expected result:** **Barbier's theorem (1860): every curve of constant width w has perimeter πw**, exactly like a circle of diameter w. For a 50p of width 27.3 mm the perimeter is about 85.8 mm, and for a 20p (21.4 mm) about 67.2 mm [C; coin widths from memory of Royal Mint specifications, check before printing].
- **Extension:** prove it for a Reuleaux triangle: three arcs of radius w, each of angle 60° (π/3), give a total of 3 × w × π/3 = πw. A Reuleaux triangle drill bit drills almost-square holes.

---

## 8. Puzzles (20, with full answers)

Difficulty: ★ = KS3, ★★ = GCSE, ★★★ = A-level or stretch. All numbers were checked by computation [C]. Puzzles 16, 17 and 7 were also checked by simulation.

**1. The rope round the Earth ★ (variant ★★★)**
A rope fits snugly round the equator. You add 1 m and lift it evenly all round. How high above the ground is it? Could a cat crawl under?
*Answer:* the circumference grows by 1 m, so the radius grows by 1/(2π) m ≈ **15.9 cm**. Yes, a cat fits. Surprise: the answer is the same for a football or the Sun, because ΔC = 2πΔr whatever the size.
*Variant ★★★:* instead of lifting it evenly, pull the extra-long rope up at **one point** until it is taut. How high? About **121 m** (with Earth's radius 6,371 km). Solve 2√((R+h)² − R²) − 2R·arccos(R/(R+h)) = 1 numerically, e.g. with Newton–Raphson. The answer surprises almost everyone.

**2. The coin-rotation paradox ★**
Roll one 2p coin round another fixed 2p coin, without slipping, back to the start. How many full turns does it make? *Answer:* **2**, not 1. Its centre travels a circle of radius 2r (length 4πr), and its own circumference is 2πr. *Follow-up ★★:* roll a coin round the outside of a ring of **six** touching identical coins. *Answer:* **4** turns. At each outer coin the moving centre sweeps an arc of 120° at radius 2r: 6 × 120° = 720° of arc at radius 2r, so 4πr × 2 ÷ 2πr = 4 turns.

**3. e^π or π^e? ★★★**
*Answer:* e^π ≈ **23.1407** is bigger than π^e ≈ **22.4592**. *Proof:* f(x) = (ln x)/x has its maximum at x = e (f′(x) = (1 − ln x)/x²). So (ln π)/π < (ln e)/e = 1/e, which gives e ln π < π, so π^e < e^π.

**4. Circle or square from the same string? ★**
A 1 m loop of string is made into a square, then into a circle. Which encloses more? *Answer:* the circle: 1/(4π) m² ≈ **795.8 cm²** against **625 cm²** for the square. For any length, circle area ÷ square area = **4/π ≈ 1.273**. Of all shapes with a given perimeter, the circle encloses the most area.

**5. One 18-inch pizza or two 12-inch pizzas? ★**
*Answer:* one 18-inch has π × 9² = 81π ≈ **254.5 in²**. Two 12-inch have 2 × π × 6² = 72π ≈ **226.2 in²**. The single big pizza has **12.5% more**. But if you love crust: two 12-inch have 24π ≈ 75.4 in of edge, against 18π ≈ 56.5 in.

**6. The lunes of Hippocrates ★★**
Draw a right-angled isosceles triangle with legs 2 cm, inside a semicircle on its hypotenuse. Draw outward semicircles on the two legs. The crescent-shaped regions ("lunes") outside the big semicircle: what is their total area?
*Answer:* exactly the area of the triangle, **2 cm²**, with no π in the answer. The small semicircles have total area 2 × (π × 1²/2) = π. The big semicircle (radius √2) has area π. Lunes = small semicircles − (big semicircle − triangle) = π − (π − 2) = 2. (Hippocrates of Chios, about 440 BC: the first curved shape to be "squared" exactly.)

**7. Archimedes' arbelos (shoemaker's knife) ★★**
On a line AB = 10 cm, mark C with AC = 6 cm and CB = 4 cm. Draw semicircles on AB, AC and CB on the same side. The region inside the big semicircle but outside the two small ones is the arbelos.
(a) Compare the curved length of the big arc with the two small arcs together. *Answer:* big arc = 5π. Small arcs = 3π + 2π = 5π. **Equal.**
(b) Draw CD perpendicular to AB at C, up to the big semicircle. Show that the arbelos has the same area as the circle with diameter CD. *Answer:* arbelos = (π/8)(10² − 6² − 4²) = **6π cm²**. By the intersecting-chords theorem (or similar triangles), CD² = AC × CB = 24, so the circle on CD has area π × 24/4 = **6π cm²**. (From Archimedes' *Book of Lemmas*.)

**8. Is your birthday in π? ★ (probability ★★)**
*Answer:* as DDMM, **certainly**: all 366 dates appear in the first 61,000 decimals (23 July, "2307", already at decimal 63). As DDMMYY, **probably**: about 63% of pupils' birthdays appear in the first million decimals [C]. Why 63%? At each position a given 6-digit string has a 1-in-a-million chance. Over a million positions, P(at least once) ≈ 1 − (1 − 10⁻⁶)^1,000,000 ≈ 1 − 1/e ≈ 0.63. (This assumes π's digits behave randomly, which nobody has proved.)

**9. Square peg, round hole ★★ (extension ★★★)**
Which fits better: a round peg in a square hole, or a square peg in a round hole? *Answer:* the round peg fills **π/4 ≈ 78.5%** of a square hole. A square peg fills only **2/π ≈ 63.7%** of a round hole. Round peg wins. In 3D, a sphere in a cube fills π/6 ≈ 52.4% and a cube in a sphere 2/(π√3) ≈ 36.8%. *Stretch:* in 9 or more dimensions the square peg wins [C: the round peg is better for 2 ≤ n ≤ 8; first shown by David Singmaster, *Mathematics Magazine*, 1964, P].

**10. The tennis-ball tube ★**
Three tennis balls fit snugly in a cylindrical tube. Which is longer: the tube's height or its circumference? *Answer:* the height is about 3d and the circumference is πd, so the **circumference is about 4.7% longer**. Try it with string. Most people guess the height.

**11. The ring with no radius ★★**
Two circles share a centre. A chord of the big circle touches the small circle and is 10 cm long. What is the area of the ring between them? *Answer:* **25π ≈ 78.5 cm²**, whatever the radii. The chord's half-length (5), the small radius r and the big radius R form a right-angled triangle, so R² − r² = 25 and the ring area π(R² − r²) = 25π. Elegant trick: let the small circle shrink to a point. The chord becomes a diameter of 10, area 25π.

**12. The napkin ring ★★★**
A cylindrical hole is drilled straight through the centre of a solid sphere, leaving a ring 6 cm tall. What volume is left? *Answer:* **36π ≈ 113.1 cm³**, whether the sphere was a marble-sized bead or the size of the Earth: V = πh³/6. (A-level integration: volume of revolution of y² = R² − x² between x = ±h/2, minus the cylinder.)

**13. The 50p coin ★★**
A 50p coin is about 27.3 mm wide in every direction. How long is its edge? *Answer:* **π × 27.3 ≈ 85.8 mm**, exactly as for a circle of diameter 27.3 mm. The 50p is a curve of constant width (seven arcs), and by **Barbier's theorem** every such curve has perimeter π × width. Check: a Reuleaux triangle of width w has three arcs of radius w and angle π/3, total πw. (Coin width to be confirmed with the Royal Mint.)

**14. Is 22/7 bigger than π? Prove it ★★★**
*Answer:* yes. ∫₀¹ x⁴(1 − x)⁴/(1 + x²) dx = **22/7 − π** [C: both equal 0.0012644892…]. The integrand is positive on (0, 1), so 22/7 − π > 0. *Hint for the integral:* polynomial division gives x⁴(1 − x)⁴/(1 + x²) = x⁶ − 4x⁵ + 5x⁴ − 4x² + 4 − 4/(1 + x²). Integrating from 0 to 1 gives 1/7 − 2/3 + 1 − 4/3 + 4 − π = 22/7 − π.

**15. Quick-fire π coincidences ★**
(a) π³ or 31? *π³ = 31.006, just bigger.* (b) π² or 10? *π² = 9.8696, smaller. That is why g ≈ 9.81 is close to π² (see activity 7.8).* (c) π⁴ + π⁵ or e⁶? *403.428776 against 403.428793: they agree to 4 decimal places but are not equal.* (d) How many seconds in a year? *About π × 10⁷: π × 10⁷ = 31,415,927 s and a 365.25-day year is 31,557,600 s, within 0.5%. This is the "π seconds is a nanocentury" joke, often credited to the programmer Tom Duff [P].* (e) √2 + √3 = *3.146, close to π but no.* (f) e^(π√163) = *262,537,412,640,768,743.99999999999925: not quite a whole number* (Martin Gardner's April Fool column in *Scientific American*, 1975, claimed it was exactly an integer [P]).

**16. The grazing goat ★★★**
A goat is tied to a post on the fence of a circular field of radius R. How long must the rope be so the goat can graze exactly half the field? *Answer:* about **1.1587 R**. The overlap area of the field with a circle of radius r centred on its edge is r²·arccos(r/2R) + R²·arccos(1 − r²/2R²) − (r/2)√(4R² − r²). Setting it equal to πR²/2 gives an equation with no algebraic solution, so solve numerically (Newton–Raphson or interval bisection). [C; checked by simulation]

**17. Four quarter circles ★★★**
In a unit square, draw four quarter circles of radius 1, each centred at a corner. What is the area of the curved "square" in the middle, where all four overlap? *Answer:* **1 + π/3 − √3 ≈ 0.315**. [C; simulation 0.3150] Method: the corners of the middle region are the points where neighbouring arcs cross, at 30° and 60° angles. Split the region into a central square plus four circular segments, or use inclusion–exclusion.

**18. Why "π = 4" is wrong ★★**
Draw a square round a circle of diameter 1 (perimeter 4). Cut the corners in towards the circle again and again as a staircase. The staircase gets as close to the circle as you like, and its perimeter is always 4. So π = 4?
*Answer:* no. The staircase does get close to the circle **in position**, but its edges always run horizontally or vertically, never along the circle's direction, so its **length** does not converge to the circle's length. (Same trick: a chain of tiny semicircles along a diameter always has length π/2 × d, never d.) Lesson: the limit of the lengths need not be the length of the limit. This is why Archimedes used polygons whose edges hug the circle (activity 7.4).

**19. Running-track stagger ★★**
On a 400 m track, the two bends together make a full circle. Lanes are 1.22 m wide. Roughly how far ahead should each lane start than the one inside it? *Answer:* each lane's bend has radius about 1.22 m more, so its length is about **2π × 1.22 ≈ 7.67 m** more. Official staggers differ slightly because lane 1 is measured 30 cm from the kerb and other lanes 20 cm from their inner line. That makes lane 2's stagger about 2π × 1.12 ≈ 7.04 m. [C; measuring-line rule P: check the World Athletics *Track and Field Facilities Manual*]

**20. Sagan's impossible square ★★**
In Carl Sagan's novel *Contact* (1985), a run of 0s and 1s hidden in π has a length that is the product of eleven primes, and it is arranged in a square grid. Why is that impossible? *Answer:* a perfect square has every prime factor appearing an even number of times, so its total number of prime factors (counted with repeats) is even. A product of **eleven** primes has an odd count, so it cannot be a square number. (Pointed out by J. R. G. Mendonça, arXiv:1209.2348, 2012.)

---

## 9. Open questions for the editor (check before printing)

1. Kate Bush "π": listen to the track against a digit table to confirm 1–78 and 101–137 are all correct. The withdrawn "54th-decimal error" claim is reported only second-hand.
2. Royal Mint widths of the 20p (21.4 mm) and 50p (27.3 mm), from memory.
3. Earth and Saturn radii (NASA Planetary Fact Sheet) and the exact IAU 2006 Resolution B5 wording.
4. Grime's 2015 *Guardian* river data (258 rivers, mean 1.94): the article itself could not be opened.
5. The "How I want a drink" attribution to Jeans: check A. S. Hawkesworth, *Amer. Math. Monthly* 38 (1931) 158.
6. Origins of the French, German and Spanish piems: none has a documented first printing in my sources.
7. Exploratorium Pi Shrine digit count (100 or 108) and whether the plate was remade.
8. Palais de la Découverte: will the Salle π return when the museum reopens in March 2027?
9. Seattle π sculpture: unidentified. Mathematikum: no permanent π façade or stair found.
10. Exact on-screen wording of Spock's line (*Star Trek*, 1967), and the *Life of Pi* "corrugated tin roof" line.
11. Schaaf's "Probably no symbol…" quote: find it in *Nature and History of π* (1967) or drop it.
12. Image rights: Krzywinski's π art (no free licence), Exploratorium photos, the Larry Shaw photo on Commons (licence not checked). Free: Leiden stone (CC BY-SA 3.0), Tammet at the Palais de la Découverte (CC BY-SA 4.0), Vienna *Pi* category on Commons (check per file).
13. A German curiosity for a possible sidebar: according to a Spektrum column, a German vehicle-tax formula effectively used π ≈ 3.12 until 1988, and today's StVZO §30b engine-capacity rule uses 3.1416. [P: snippet only, legal text not opened]

---

## 10. Sources

### Nature
- Stølum, H.-H. (1996). River Meandering as a Self-Organization Process. *Science* 271(5256): 1710–1713. doi:10.1126/science.271.5256.1710
- Hooke, J. (2002). River meander behaviour and instability. *Trans. Inst. Br. Geogr.* (PDF): https://docs.ufpr.br/~foliveira/GB101/Textos/Hooke%20J%202002%20-%20River%20meander%20behaviour%20instability%20-%20Trans%20Inst%20Br%20Geogr.pdf
- Wikipedia, "Sinuosity": https://en.wikipedia.org/wiki/Sinuosity (cites Grime, *The Guardian*, 14 March 2015)
- Autodesk Water blog (2023), "Can you really calculate a river's path using pi?": https://www.autodesk.com/blogs/water/2023/09/05/can-you-really-calculate-a-rivers-path-using-pi/ (snippet only)
- USGS Water Science School, "Raindrops are different shapes": https://www.usgs.gov/water-science-school/science/are-raindrops-shaped-teardrops
- Univ. of Hawai'i (2012), "Sun's almost perfectly round shape baffles scientists": https://hawaii.edu/news/2012/08/21/suns-almost-perfectly-round-shape-baffles-scientists ; Physics Today: https://physicstoday.aip.org/news/the-suns-oblateness-appears-to-be-constant
- UC Berkeley News (2015), pupil shape and ecological niche: https://news.berkeley.edu/2015/08/07/pupil-shape-and-ecological-niche/
- Cornell, "Why bubbles are round": https://sethna.lassp.cornell.edu/SimScience/membranes/intermediate/essay/why_bubbles_round1.html
- Swinton & Ochu (2016), *R. Soc. Open Sci.*: https://pmc.ncbi.nlm.nih.gov/articles/PMC4892450 ; Univ. of Manchester, "Turing's Sunflowers": https://www.manchester.ac.uk/discover/news/turings-sunflowers-growing-alan-turings-legacy
- Wikipedia, "Great Pyramid of Giza": https://en.wikipedia.org/wiki/Great_Pyramid_of_Giza ; M. Behrend essay: https://cantab.net/users/michael.behrend/repubs/ulro/pages/pyramid.html
- Wikipedia, "Indiana pi bill": https://en.wikipedia.org/wiki/Indiana_pi_bill ; "1 Kings 7:23": https://en.wikipedia.org/wiki/1_Kings_7:23 ; "Six nines in pi": https://en.wikipedia.org/wiki/Six_nines_in_pi

### Pi Day
- Wikipedia, "Larry Shaw (physicist)": https://en.wikipedia.org/wiki/Larry_Shaw_(physicist) ; Reed College obituary: https://www.reed.edu/reed-magazine/in-memoriam/obituaries/2018/larry-shaw-1961.html
- KQED (2012), "Pi Day: here are 3.14159265359 reasons to celebrate": https://www.kqed.org/news/91342/pi-day-here-are-3-14159265359-reasons-to-celebrate ; NBC News, "Savor a virtual piece of pi": https://www.nbcnews.com/science/cosmic-log/savor-virtual-piece-pi-flna6c10405318
- Wikipedia, "Pi Day": https://en.wikipedia.org/wiki/Pi_Day
- House Clerk roll call 124 (2009): https://clerk.house.gov/evs/2009/roll124 ; text: https://www.govinfo.gov/content/pkg/BILLS-111hres224eh/html/BILLS-111hres224eh.htm
- IMU IDM page: https://www.mathunion.org/outreach/IDM ; IDM 2026: https://www.idm314.org/2026-idm ; IMU press release (Nov 2019): https://www.mathunion.org/fileadmin/IMU/PressRelease/2019-11-24-Press-Release-IDM-en-V2.pdf
- MIT Facts: https://facts.mit.edu/fun-culture ; *The Tech* (2025): https://thetech.com/2025/03/20/2029-ra-decisions
- Town Topics (Princeton), 19 March 2025: https://www.towntopics.com/2025/03/19/celebrating-einsteins-birthday
- Univ. of Bristol (2025): https://bristol.ac.uk/maths/news/2025/guiness-world-record-observed.html ; Guinness news: https://www.guinnessworldrecords.com/news/2025/3/3-14-and-counting-10-year-old-breaks-record-for-most-decimal-pi-digits-recalled
- Palais, "π is wrong!": https://www.math.utah.edu/~palais/pi.html
- STEM Learning Pi Day: https://www.stem.org.uk/node/417585 ; LGfL: https://lgfl.net/Pi-Day
- Mathematikum 2026 programme: https://www.mathematikum.de/fileadmin/downloads/Mathematikum_2026_1.pdf
- Leiden University student news (2025): https://www.student.universiteitleiden.nl/en/news/2025/03/knowing-169-decimals-of-pi-by-heart-how-to-do-it

### Memory
- Guinness, "Most Pi places memorised": https://www.guinnessworldrecords.com/world-records/most-pi-places-memorised
- Pi World Ranking List: https://www.pi-world-ranking-list.com/index.php?page=lists&category=pi
- NPR (2016), "Asia leads the world in the feat of reciting thousands of pi digits": https://www.npr.org/sections/goatsandsoda/2016/03/14/470412581/asia-leads-the-world-in-the-feat-of-reciting-thousands-of-pi-digits
- Wikipedia: "Akira Haraguchi", "Daniel Tammet", "Mnemonic major system", "Piphilology", "Pilish", "Mike Keith (mathematician)"
- Science News, "Pi master's storied recall" (Lu Chao): https://www.sciencenews.org/article/pi-masters-storied-recall
- Wikiwijs worksheet "Werkblad Pi-dag": https://maken.wikiwijs.nl/bestanden/1286850/Werkblad%20Pi-dag.docx
- DBNL, *Algemeen letterkundig lexicon*, "pi-verhaal": https://www.dbnl.org/tekst/dela012alge01_01/dela012alge01_01_01563.php
- Maths Week Scotland, "How to write a pi-ku": https://www.mathsweek.scot/news/how-to-write-a-pi-ku ; NPR (2008): https://www.npr.org/2008/03/14/88226428/write-a-pi-ku-for-pi-day

### Culture
- Wikipedia: "Torn Curtain", "Wolf in the Fold", "Contact (novel)", "Marge in Chains", "Bye Bye Nerdie", "Pi (film)", "Life of Pi (film)", "Aerial (album)", "Horses and Grasses", "Pi in the Sky", "The Net (1995 film)"
- MathFiction (Kasman), *Contact* ending: https://kasmana.people.charleston.edu/MATHFICT/mf55-spoiler.html ; Mendonça, "Sagan Numbers": https://arxiv.org/abs/1209.2348
- Futility Closet, "The Kate Bush Conjecture" (2017): https://www.futilitycloset.com/2017/04/28/kate-bush-conjecture/ ; Far Out: https://faroutmagazine.co.uk/the-mathematical-mistake-at-the-centre-of-kate-bush-song-pi/
- InfoWorld (2004) on the Google S-1: https://www.infoworld.com/article/2202125/google-aims-to-transcend-ipo.html ; SEC 424B3 (2005): https://www.sec.gov/Archives/edgar/data/1288776/000119312505186870/d424b3.htm ; Techdirt (2011) Nortel bids: https://www.techdirt.com/2011/07/05/google-tried-bidding-geeky-numbers-nortel-patents-how-about-314159-billion
- Knuth, TeXbook errata page: https://cs.stanford.edu/~knuth/abcde.html ; TUGboat 42:1: https://tug.org/TUGboat/tb42-1/tb130knuth-tuneup21.pdf
- *Erickson v. Blake*: Leagle https://leagle.com/decision/infdco20120423939 ; Goldman blog https://blog.ericgoldman.org/archives/2012/03/putting_the_num.htm ; Willamette IP https://wlo.willamette.edu/ip/2012/03/erickson-v-blake.html
- Raspberry Pi name: Electronics For You https://www.electronicsforu.com/technology-trends/interviews/linux-chosen-raspberry-pi-purpose ; TechSpot https://www.techspot.com/article/531-eben-upton-interview
- Scientific American on *Doom*'s π: https://www.scientificamerican.com/article/how-an-error-in-cult-classic-game-doom-sparked-new-appreciation-for-pi/ ; MCH2022 talk: https://media.ccc.de/v/mch2022-236-non-euclidean-doom-what-happens-to-a-game-when-pi-is-not-3-14159-
- Krzywinski π art: https://mk.bcgsc.ca/pi/art

### Public spaces
- NAW 5/1 nr 4 (Dec 2000), "Pi in de pers": https://pub.math.leidenuniv.nl/~smitbde/pop/pipers.pdf ; H. Bos, NAW 5/1 nr 3: https://pub.math.leidenuniv.nl/~smitbde/pop/naw5-2000-01-3-259.pdf
- Commons, "File:Monument voor PI.jpg": https://commons.wikimedia.org/wiki/File:Monument_voor_PI.jpg ; "Category:Pi (Vienna)": https://commons.wikimedia.org/wiki/Category:Pi_(Vienna) ; Tammet photo: https://commons.wikimedia.org/wiki/File:Daniel_Tammet_PI_Palais_de_la_d%C3%A9couverte_Paris.jpg
- Wikipedia, "Pi (art project)": https://en.wikipedia.org/wiki/Pi_(art_project) ; "Palais de la Découverte": https://en.wikipedia.org/wiki/Palais_de_la_D%C3%A9couverte ; Palais de la Découverte press kit (June 2026): https://www.palais-decouverte.fr/sites/default/files/documents/2026-07/PLD_DP_juin26.pdf
- Atlas Obscura, Charles River Esplanade pi plaque: https://www.atlasobscura.com/places/charles-river-esplanade-pi-plaque

### Quotes
- De Morgan, *A Budget of Paradoxes*, Vol. II (Project Gutenberg 26408): https://www.gutenberg.org/ebooks/26408
- Quote Investigator (2018), Newcomb: https://quoteinvestigator.com/2018/07/14/pi/
- NASA/JPL Edu, "How many decimals of pi do we really need?": https://www.jpl.nasa.gov/edu/news/how-many-decimals-of-pi-do-we-really-need/
- *Irish Times*, 17 June 1999 (Eco quote): https://www.irishtimes.com/news/pondering-pi-in-the-pendulum-s-presence-1.196866
- MacTutor, Benjamin Peirce quotations: https://mathshistory.st-andrews.ac.uk/Biographies/Peirce_Benjamin/quotations/
- Wikipedia, "Noli turbare circulos meos!": https://en.wikipedia.org/wiki/Noli_turbare_circulos_meos!

### Curriculum
- AQA GCSE Mathematics 8300, 3.4 Geometry and measures: https://www.aqa.org.uk/subjects/mathematics/gcse/mathematics-8300/specification/subject-content/3.4-geometry-and-measures ; 3.5 Probability: https://www.aqa.org.uk/subjects/mathematics/gcse/mathematics-8300/specification/subject-content/3.5-probability

---

## Appendix: computations

All [C] figures came from Python 3.13 with mpmath 1.3.0 (π computed to 1,000,020 significant digits in about 0.5 s). Scripts are in the session scratchpad (`/tmp/claude-0/s/704676458263/scratchpad/culture-agent/`: `pidigits.py`, `checks1.py`, `checks2.py`, `classroom.py`, `classroom2.py`, `puzzles.py`, `piems.py`). They may be deleted by routine cleanup, so the key results are reproduced in this file.

- Digit positions: 40,000th decimal = 1; six 9s at decimals 762–767; first 0 at decimal 32; decimals 51–60 = 5820974944; decimals 79–100 = 9986280348253421170679 (the part Kate Bush skips); decimals 101–137 = 8214808651328230664709384460955058223; decimals 1–35 = 14159265358979323846264338327950288, then 41971.
- Digit frequencies in the first 1,000,000 decimals: 0: 99,959; 1: 99,758; 2: 100,026; 3: 100,229; 4: 100,230; 5: 100,359; 6: 99,548; 7: 99,800; 8: 99,985; 9: 100,106. Longest run of one digit in the first million: 3333333 (seven 3s) starting at decimal 710,100.
- Buffon (l = d), 20,000 simulated classes per N: 95% ranges as given in 7.5.
- Coprime proportions: exact enumeration over 1..n.
- Pendulum: T = 2π√(L/g) with g = 9.81 m/s². Large-amplitude correction 1 + θ²/16 + 11θ⁴/3072.
- Rope lifted at one point: solved with mpmath `findroot`, h = 121.46 m for R = 6,371 km and 1 m of extra rope.
- Goat problem: bisection, r = 1.158728 R. Monte Carlo check: 0.50007 of the field.
- Four-quarter-circle region: formula 0.315147. Monte Carlo (2 million points): 0.31503.
