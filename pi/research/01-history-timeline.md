# π: history timeline (fact-checked reference for the writer)

*Research file 01. Compiled 12 December 2026. British English. For personal, non-commercial use: a DK-style illustrated book about π for a maths teacher in England.*

## How to use this file

Each entry follows the same template:

- **Date.** Uncertainty is shown with "c." or a range.
- **Person / place.**
- **Value / method.** The exact fraction plus its decimal. "Correct decimals" means the number of decimal places that agree with π when both are truncated, not rounded.
- **How it was obtained.** Two to four sentences, precise enough to draw a diagram from.
- **Anecdote / quote.** Included only where a source exists.
- **Artefact today.** Where the object is held, with a catalogue number where I found one.
- **Confidence tag:**
  - **[verified]** means two or more reliable sources agree.
  - **[commonly stated but disputed]** means scholars disagree, or the claim is widespread but contested.
  - **[myth]** means the claim is false or legendary.
  - **[single source]** means I found only one reliable source. Treat it as not yet verified.
  - **[unverified]** means I could not confirm the claim. Do not print it as fact.
- **Sources.** One to three URLs.

π values below come from my own arithmetic (mpmath, 50 digits), for example: 355/113 = 3.14159292…, an error of +2.67 × 10⁻⁷.

---

## TOP CORRECTIONS TO COMMONLY REPEATED CLAIMS (read first)

1. **Newton's "ashamed to tell you to how many figures" was not about π.** The Latin is in his letter to Oldenburg of 24 October 1676, the *Epistola posterior*, which was meant for Leibniz. The sentence directly follows his computation of hyperbolic **logarithms** of 2, 10 and so on from the area under a hyperbola. I checked the Newton Project transcription of Cambridge University Library MS Add. 3977.
2. **Shanks's famous error was made in 1853, not 1873.** He went wrong in the 530th decimal of arctan(1/5) in spring 1853. That error propagates to the **528th** decimal of π, so 527 decimals are correct. The 1873 extension to 707 decimals was built on the flawed work (Hayes, *American Scientist*, 2014). Ferguson found the discrepancy in 1944–45 and published it in the *Mathematical Gazette* in 1946.
3. **Lambert's irrationality proof is often dated "1761", which is the volume year, not the date of the work.** The memoir was read in 1767 and printed in Berlin in 1768, in the Academy's volume labelled "Année 1761".
4. **The Indiana "Pi Bill" (House Bill 246, 1897) never contains the word "pi".** It implies several inconsistent values (3.2 and others). It passed the House **67–0 on 5 February 1897**; 6 February is the newspaper date. The Senate "postponed indefinitely" on 12 February 1897, so it was never voted down. Goodwin's first name appears as Edwin or Edward in different sources, and Bailey et al. misspell his surname "Goodman".
5. **The Bible "gematria" value (qav/qaveh, 3 × 111/106 = 3.14151) is not documented before 1962.** That is Rabbi Matityahu Hacohen Munk, in the journal *Sinai*. Tsaban and Garber (*Historia Mathematica*, 1998) found no earlier reference, and the popular attribution to the Vilna Gaon is undocumented.
6. **"Do not disturb my circles" is legend.** Plutarch does not have it. The earliest version, Valerius Maximus (c. CE 30), reads *noli, obsecro, istum disturbare*, "I beg you, don't disturb this". The familiar Latin *Noli turbare circulos meos* is a later coinage.
7. **Madhava's "11 decimals" needs care.** His circumference 2,827,433,388,233 for a diameter of 9 × 10¹¹ gives 3.1415926535922…. That is correct to **10** decimals by truncation, or 3.14159265359 when rounded to 11. The exact integer would be …231 (Sankara Varman / arXiv 2024).
8. **Euclid XII.2 proves only that circles are to one another as the squares on their diameters**, an *area* constant. It never proves that circumference ÷ diameter is constant. That the two constants are the *same* number comes from Archimedes, *Measurement of a Circle*, Proposition 1.
9. **The current world record (as of 12 December 2026) is 314 trillion digits.** It was set by StorageReview (with Micron, Dell and AMD), completed 18/19 November 2025 and announced 11 December 2025. Guinness certified it with the date 18 November 2025. I found **no newer π record in 2026**; Numberworld lists none. Guinness's June 2026 news headline wrongly says "340 trillionth digit".
10. **Zhang Heng's often-quoted "730/232" is doubtful as a deliberate π value.** The DSB (Ho Peng Yoke) gives √10 and **92/29** (= 3.1724). 730/232 ≈ 3.1466 seems to be a modern inference from ratios in his astronomical text *Lingxian*.
11. **Viète's 393,216-gon calculation is often dated 1579 (*Canon mathematicus*).** The standard documented source is the 1593 *Variorum de rebus mathematicis responsorum liber VIII*. MacTutor ties the computation to the 1593 book.
12. **Huygens' bounds:** 3.1415926533 < π < 3.1415926538, from an inscribed **60-gon**. One modern paper's introduction misprints the upper bound as …936538.

---

## 1. Before π: the circle constant, and early wheels

### 1.1 Wheels and circles in early technology
- **Date:** c. 3350–3100 BCE. Radiocarbon dating puts the wheel at about 5,100–5,350 years old.
- **Person / place:** Ljubljana Marshes (Ljubljansko barje), Slovenia.
- **Value / method:** None. The wheel is evidence of practical circular objects, **not** of any knowledge of a constant ratio.
- **How obtained:** Not applicable. A wooden disc wheel about 70–72 cm across was found with a 120 cm oak axle.
- **Anecdote:** Guinness lists it as the "oldest wheel".
- **Artefact today:** City Museum of Ljubljana (Mestni muzej Ljubljana). It was first displayed in the 2013 exhibition "The Wheel – 5,200 years".
- **Confidence:** [verified] for the age and location. Do **not** imply that wheel-makers knew π.
- **Sources:**
  - https://ljubljana.si/en/news/the-wheel-5200-years
  - https://www.guinnessworldrecords.com/world-records/713722-oldest-wheel

### 1.2 Why the ratio is the same for every circle: Euclid, *Elements* XII.2
- **Date:** c. 300 BCE (Euclid's *Elements*).
- **Person / place:** Euclid, Alexandria.
- **Value / method:** No numerical value. The proposition reads: **"Circles are to one another as the squares on their diameters."** This makes area ÷ d² the same for every circle; in modern terms that constant is π/4.
- **How obtained:**
  1. Inscribe a square in each circle, then keep doubling the number of sides (octagon, 16-gon, …) by bisecting arcs.
  2. Each doubling removes more than half of the leftover area (Elements X.1). This is the "method of exhaustion".
  3. Similar polygons are as the squares on the diameters (XII.1).
  4. Assuming the circles' ratio is either smaller or larger than the ratio of the squares leads to a contradiction both ways (double *reductio ad absurdum*).

  Diagram idea: two circles of different sizes, each with an inscribed square, then an octagon, then a 16-gon, with the slivers shaded.
- **Key point for teachers:** XII.2 concerns **area only**. That circumference ÷ diameter is the same constant follows from Archimedes, *Measurement of a Circle* Prop. 1: area = ½ × circumference × radius (see 5.4). The method of exhaustion is traditionally credited to Eudoxus [commonly stated; not checked here].
- **Artefact:** None from Euclid's time survives. Medieval manuscripts survive; I did not research specific shelfmarks.
- **Confidence:** [verified]
- **Sources:**
  - https://mathcs.clarku.edu/~djoyce/java/elements/bookXII/propXII2.html
  - https://arxiv.org/abs/2412.10880 (Villarino & Várilly, *Huygens and π*, introduction: "Greek mathematicians never had a special name or notation for it")

---

## 2. Babylon and Egypt

### 2.1 Old Babylonian practice: π ≈ 3 (area = C²/12)
- **Date:** Old Babylonian period, c. 2000–1600 BCE.
- **Person / place:** Mesopotamian scribes.
- **Value / method:** Area of a circle = **0;5 × C²**, where C is the circumference. In sexagesimal 0;5 = 5/60 = 1/12. Since the true area is C²/(4π), this implies **π = 3**.
- **How obtained:** Scribes worked from the *circumference*, not the radius. They squared it and multiplied by a tabulated coefficient. Coefficient tables list "0;5 is that of a circular field".
- **Artefact:** Coefficient tables and problem texts. Muroi cites YBC 5022 (Yale Babylonian Collection). The often-quoted round tablet **YBC 7302** (a circle with 3, 9 and 45 written on it) I could **not verify** in the CDLI catalogue [unverified]. Do not print its details without checking.
- **Confidence:** [verified] for π = 3 as standard practice (Muroi; MacTutor; Bailey et al.).
- **Sources:**
  - https://arxiv.org/abs/1610.03380 (Muroi 2016)
  - https://mathshistory.st-andrews.ac.uk/HistTopics/Pi_through_the_ages/

### 2.2 Babylon / Susa: π ≈ 3 1/8 = 25/8 = 3.125
- **Date:** Old Babylonian, c. 1900–1600 BCE. The tablets were excavated in 1933, partly published by Bruins in 1950, and fully published by Bruins & Rutten in 1961.
- **Person / place:** Susa (modern Shush, Iran), an Elamite city about 200 miles from Babylon.
- **Value / method:** 3 1/8 = 25/8 = 3.125. That is 1 correct decimal, an error of −0.0166, about −0.53%.
- **How obtained:**
  1. Tablet TMS 3 is a list of geometric constants. Line 30 gives the ratio of a regular hexagon's perimeter to the circumference of its circumscribed circle as **0;57,36**, which is 24/25.
  2. The hexagon's perimeter is 6r = 3d, so 3d ÷ C = 24/25.
  3. Therefore C = 25d/8 and π = 25/8.

  Diagram idea: a regular hexagon inscribed in a circle, with the perimeter shown "unrolled" against the circumference. A companion tablet, TMS 2, shows a hexagon divided into six equilateral triangles.
- **Also:** Muroi (2016) argues that a coefficient of 0;4,48 for circle area (giving π = 3 1/8) appears on a Sumerian field plan dating back to the **23rd century BCE** at the latest. Coefficient tables gloss 0;4,48 as "that of the thickness of a log" and "that of the cylindrical storehouse of barley".
- **Artefact today:** Musée du Louvre, Paris. TMS 3 (= MDP 34, 03) is **Louvre Sb 13089** (CDLI P254835).
- **Confidence:** [verified]
- **Sources:**
  - https://wolframcloud.com/obj/history-of-mathematics/production/artifacts/susa-mathematical-tablets
  - https://cdli.earth/P254835
  - https://arxiv.org/abs/1610.03380

### 2.3 Egypt: the Rhind Mathematical Papyrus (scribe Ahmes)
- **Date:** Copied c. 1550 BCE. It is dated to Year 33 of the Hyksos king Apophis (Apepi). Older books give c. 1650 BCE. Ahmes says he copied it from an older text of the reign of **Amenemhat III**, 12th Dynasty, c. 1850–1800 BCE.
- **Person / place:** The scribe Ahmes (Ahmose), Thebes.
  - Bought at Luxor by A. H. Rhind, usually dated 1858. One recent Oxford study argues for early 1863, using correspondence.
  - The British Museum bought it in **1865** from Rhind's executor, David Bremner. The registration number is 1865,0218.2.
  - The find-spot is given as Thebes; "near the Ramesseum" is reported but not confirmed.
- **Value / method:** A circle of diameter d has the same area as a square of side (8/9)d. Hence πd²/4 = (64/81)d², which gives **π = 256/81 = (16/9)² = 3.160493827…**. That is 1 correct decimal, an error of +0.0189, about +0.6%.
- **The problems:**
  - **Problem 41:** Volume of a cylindrical granary, diameter 9 and height 10 cubits. Area = (9 − 1)² = 64, so volume = 640 cubic cubits, then converted to grain units.
  - **Problem 42:** The same calculation with diameter 10 and height 10.
  - **Problem 43:** A granary of diameter 9 and height 6 using a different, shortcut rule. Some modern commentators regard it as erroneous.
  - **Problem 48:** A figure of a 9 × 9 square with a shape inside it. The computation compares the area of a circle of diameter 9 (64) with the square (81), giving the ratio 64/81.
  - **Problem 50:** "A round field of diameter 9 khet. What is its area? Take away 1/9 of the diameter, namely 1; the remainder is 8. Multiply 8 times 8; it makes 64. Therefore it contains 64 setat of land." The first sentence is MacTutor's rendering; the rest is a standard paraphrase.
- **The octagon interpretation of Problem 48** [commonly stated but disputed; it is a modern reconstruction]:
  1. Divide each side of the 9 × 9 square into thirds.
  2. Cut off the four corner triangles, each with legs 3 and 3, so each has area 4.5.
  3. The remaining octagon has area 81 − 18 = **63**, close to 64 = 8².

  This could explain where "take away 1/9 and square" came from. The octagon alone would imply π ≈ 63/20.25 = 28/9 ≈ 3.111, so Ahmes' 64 is in fact better. The papyrus gives no explanation, so the octagon reading cannot be proved. Gerdes even suggested craft or game origins (MacTutor).
- **Artefact today:**
  - **British Museum, London: EA 10057 and EA 10058.** The papyrus is in two pieces; a middle section about 18 cm long is missing. The first section measures 295.5 × 32 cm and the second 199.5 × 32 cm.
  - Fragments bridging the gap are in the **Brooklyn Museum, 37.1784Ea-b** (via Edwin Smith and the New-York Historical Society).
  - It is often off display because it is light-sensitive [unverified].
- **Confidence:** [verified] for 256/81, the problem contents and the museum numbers. The exact date and the date of Rhind's purchase are [commonly stated but disputed].
- **Sources:**
  - https://en.wikipedia.org/wiki/Rhind_Mathematical_Papyrus (cross-check only)
  - https://mathshistory.st-andrews.ac.uk/HistTopics/Egyptian_papyri/
  - https://www.britishmuseum.org/collection/object/Y_EA10057

### 2.4 Egypt: the Moscow Mathematical Papyrus, Problem 10
- **Date:** Probably 13th Dynasty, c. 1850 BCE (estimates c. 1850–1700 BCE).
- **Person / place:** Unknown scribe. Bought at Thebes (Luxor) in 1892 or 1893 by V. S. Golenishchev.
- **Value / method:** The same 8/9 rule, that is (8/9)² = 64/81, applied to a curved surface.
- **How obtained / dispute:** Problem 10 asks for the surface area of a "basket". Struve (1930), followed by Gillings, read it as a **hemisphere**; if so, it would be the oldest surface-area result for a curved solid. Peet read it as a **half-cylinder**, and others as a dome. [commonly stated but disputed]. Its fame comes from Problem 14, the frustum of a square pyramid (V = h/3 · (a² + ab + b²), example answer 56), not Problem 10.
- **Artefact today:** **Pushkin State Museum of Fine Arts, Moscow, inventory E4676** (also cited as "inv. 4676").
- **Confidence:** [verified] for the location and number. Problem 10's meaning is [commonly stated but disputed].
- **Sources:**
  - https://mathworld.wolfram.com/MoscowMathematicalPapyrus.html
  - https://en.wikipedia.org/wiki/Moscow_Mathematical_Papyrus
  - https://mathshistory.st-andrews.ac.uk/HistTopics/Egyptian_papyri/

---

## 3. The Bible and rabbinic tradition

### 3.1 The "molten sea": 1 Kings 7:23 and 2 Chronicles 4:2
- **Date of text:** After c. 965 BCE (Solomon's reign) but not much later than 561 BCE (Tsaban & Garber, citing *Encyclopaedia Judaica*).
- **Value / method:** 30 cubits around and 10 cubits across, which implies **π = 3** as a description.
- **Text (King James Version):**
  - 1 Kings 7:23: "And he made a molten sea, ten cubits from the one brim to the other: it was round all about … and a line of thirty cubits did compass it round about."
  - 1 Kings 7:26: "And it was an hand breadth thick, and the brim thereof was wrought like the brim of a cup …"
  - 2 Chronicles 4:2: "Also he made a molten sea of ten cubits from brim to brim, round in compass … and a line of thirty cubits did compass it round about."
- **How to present it:**
  - It is a round-number description of a bronze basin, not a calculation.
  - A common reconciliation, which is plausible but unprovable, is that the 10 cubits is the outer brim-to-brim diameter and the 30 cubits is measured round the inside or below a flared lip. The text gives a thickness of "a hand breadth".
  - The Talmud (*Eruvin* 14a) uses the rule "circumference three times diameter" for religious-law purposes.
  - **Maimonides** (c. 1168, *Commentary on the Mishnah*, Eruvin 1:5) explains that the true ratio "is not known and it is never possible to express it precisely". He says the sages used the nearest whole number, while the educated approximation is 3 1/7.
- **Confidence:** [verified] for the texts. "The Bible says π = 3" is [commonly stated but disputed] as an *interpretation*.
- **Sources:**
  - https://www.biblegateway.com/passage/?search=1+Kings+7%3A23-26%3B2+Chronicles+4%3A2-5&version=KJV
  - https://u.cs.biu.ac.il/~tsaban/Pdf/PublishedBackUp/HebpiBU.pdf (Tsaban & Garber, *Historia Mathematica* 25 (1998) 75–84)

### 3.2 The qav/qaveh gematria (111/106)
- **Claim:** In 1 Kings 7:23 the word for "line" is *written* קוה (*qaveh*: q = 100, v = 6, h = 5, total 111) but *read* קו (*qav*, 106). Multiplying 3 by 111/106 gives **3.14150943…**, which is 4 correct decimals, an error of −8.3 × 10⁻⁵.
- **Who first stated it:** Tsaban & Garber (1998) write that "there are no known references to this exegesis in literature earlier than" Rabbi **Matityahu Hacohen Munk**, "Three Geometric Problems in the Bible and the Talmud", *Sinai* 51 (1962) 218–227, in Hebrew. They add that "it is possible that [Munk] was the first to note this fact."
  - The popular attribution to the **Vilna Gaon** (1720–1797) is **undocumented**.
  - One popular source calls him "Max Munk"; the paper's own name is Matityahu Hacohen Munk.
  - Munk's own reading is mystical: in Solomon's Temple the ratio was exactly 3.
- **Credibility:** The arithmetic is real, but there is no evidence that the biblical authors intended it. Medieval commentators used 3 1/7 or "a little less than 3 1/7".
- **Confidence:** [commonly stated but disputed]. The "ancient secret code" framing is effectively [myth].
- **Source:**
  - https://u.cs.biu.ac.il/~tsaban/Pdf/PublishedBackUp/HebpiBU.pdf

---

## 4. India

### 4.1 Śulba Sūtras (altar-building manuals)
- **Date:** MacTutor's dates are rough: Baudhāyana c. 800 BCE, Mānava c. 750 BCE, Āpastamba c. 600 BCE, Kātyāyana c. 200 BCE. Indian chronology for this period is very uncertain [commonly stated but disputed].
- **Value / method:** These are not values of π as such. They are approximate **constructions** for converting a square into a circle and back, and each construction implies a value. MacTutor lists implied values of 2.99, 3.00, 3.004, 3.029, 3.047, 3.088, 3.1141, 3.16049 and 3.2022.
- **How obtained, two diagrammable constructions:**
  1. **Circle from a square:**
     - Start with a square of side 2a and centre O.
     - Swing the half-diagonal OD round to OE, so that OE passes through the midpoint P of a side.
     - Take PQ = ⅓ PE. The circle with centre O and radius OQ = a(2 + √2)/3 is meant to equal the square in area.
     - This implies π = 36/(2 + √2)² ≈ **3.088**.
  2. **Square from a circle:** Use a square of side 13/15 of the diameter, which implies π = 4(13/15)² = 676/225 ≈ **3.004**.
- **Other values:** Baudhāyana also gives 900/289 and 1156/361. Gupta reports **25/8** for the Mānava Śulba Sūtra.
- **Confidence:** [verified] for the constructions and values, from a single good source (MacTutor). The dates are uncertain.
- **Source:**
  - https://mathshistory.st-andrews.ac.uk/HistTopics/Indian_sulbasutras/

### 4.2 Āryabhaṭa, 499 CE: 62832/20000
- **Date:** CE 499. He finished the *Āryabhaṭīya* at the age of 23.
- **Person / place:** Āryabhaṭa I, probably at Kusumapura (near Pāṭaliputra, modern Patna). The location is not certain.
- **Value / method:** "Add four to 100, multiply by eight, and add 62,000. By this rule the circumference of a circle with a diameter of 20,000 can be approached." This gives (100 + 4) × 8 + 62,000 = 62,832, so **π ≈ 62832/20000 = 3.1416**. That is 3 correct decimals (4 when rounded), an error of +7.3 × 10⁻⁶.
- **"Āsanna":** The verse calls the result *āsanna*, "approaching" or "approximate". The 15th-century commentator **Nīlakaṇṭha** argued that the word implies the ratio cannot be expressed exactly, that is, it is incommensurable. Modern claims that "Āryabhaṭa knew π was irrational" rest on this later reading. [commonly stated but disputed]
- **Method:** Not stated in the text. Ahmad links it to a 256-sided polygon; Bruins argues it cannot come from repeated doubling of sides. Jha argues the value was found independently and is not of Greek origin. [commonly stated but disputed]
- **Note:** MacTutor says Āryabhaṭa himself often used √10 in practice.
- **Artefact:** Manuscripts of the *Āryabhaṭīya* survive in later copies; I did not research shelfmarks.
- **Confidence:** [verified] for the value and the verse. The interpretation of *āsanna* is [commonly stated but disputed].
- **Sources:**
  - https://mathshistory.st-andrews.ac.uk/Biographies/Aryabhata_I/
  - https://gauss.dartmouth.edu/~m56s13/Gourdan2010notes_computing_pi_through_ages.pdf (Gourdon & Sebah chronology)

### 4.3 Brahmagupta, 628 CE: √10
- **Date / place:** CE 628, in the *Brāhmasphuṭasiddhānta*.
- **Value / method:** The "practical" circumference is 3 × diameter. The "neat" or accurate value is **√(10d²)**, that is π = √10 = 3.16227…, with 1 correct decimal.
  - Verse XII.40, in Colebrooke's tradition of translation: "The diameter and the square of the radius [each] multiplied by 3 are [respectively] the practical circumference and the area [of a circle]. The accurate [values] are the square-roots from the squares of those two multiplied by ten." This translation was seen only via a secondary transcription [single source].
- **Confidence:** [verified] that Brahmagupta used √10, from the Bailey et al. and Gourdon & Sebah tables. The verse wording is [single source].
- **Sources:**
  - https://www.davidhbailey.com/dhbpapers/pi-quest.pdf (Bailey, Borwein, Borwein & Plouffe, "The Quest for Pi", *Math. Intelligencer* 1997)
  - https://gauss.dartmouth.edu/~m56s13/Gourdan2010notes_computing_pi_through_ages.pdf

### 4.4 Mādhava of Saṅgamagrāma (c. 1340/1350 – c. 1425): infinite series
- **Date / place:** Active c. 1400. Saṅgamagrāma is near Irinjalakuda, Kerala; one 2024 paper revises the place where he worked. He founded the "Kerala school".
- **Value / method:**
  - He found the series equivalent to arctan x = x − x³/3 + x⁵/5 − …, and so:
    - π/4 = 1 − 1/3 + 1/5 − 1/7 + …
    - π = √12 (1 − 1/(3·3) + 1/(5·3²) − 1/(7·3³) + …)
  - **End-correction terms** make the slow series fast. Stopping after the term ±1/(2n−1), add ∓F(n), where Mādhava gave three versions: F₁(n) = 1/(4n), F₂(n) = n/(4n² + 1) and **F₃(n) = (n² + 1)/(4n³ + 5n)**.
  - MacTutor suggests these come from continued-fraction convergents linked to 62832/20000.
- **His value:** A verse quoted in Śaṅkara Vāriar's *Kriyākramakarī* (a commentary on the *Līlāvatī*) gives the circumference of a circle of diameter 9 × 10¹¹ as **2,827,433,388,233**. That gives π ≈ 3.14159265359|22…: **10 correct decimals** by truncation, or 11 when rounded (3.14159265359). The exact nearest integer is …231 (arXiv 2405.11144). MacTutor says the value is "correct to 11 decimal places" and was obtained using 21 terms.
- **How we know:** All of Mādhava's mathematical writings are **lost**. We know his results through Nīlakaṇṭha (4.5), Jyeṣṭhadeva's *Yuktibhāṣā* (4.6) and Śaṅkara Vāriar.
- **Quote:** G. G. Joseph: "We may consider Madhava to have been the founder of mathematical analysis" (quoted by MacTutor).
- **Debates:**
  1. **Dating and attribution:** Some works once credited to him, for example *Mahājyānayana prakāra*, are now generally dated to the 16th century and given to followers.
  2. **Transmission to Europe:** Some authors argue that Kerala results reached Europe via Jesuits. There is no documentary proof, and mainstream historians treat it as unproven. [commonly stated but disputed]
  3. Priority over Gregory and Leibniz for the series itself is **well accepted**. The Europeans found it independently in the 1670s.
- **Confidence:** [verified] for the series and the correction terms. The "11 decimals" is [verified] with the truncation caveat above.
- **Sources:**
  - https://mathshistory.st-andrews.ac.uk/Biographies/Madhava/
  - https://arxiv.org/abs/2405.11144 (on Śankara Varman's correct and Mādhava's incorrect circumference values)
  - https://arxiv.org/abs/2408.12096 (Mādhava: an updated biography)

### 4.5 Nīlakaṇṭha Somayājī (1444 – after 1501): *Tantrasaṅgraha*, 1501
- **Date / place:** Born 14 June 1444 in Kerala. The *Tantrasaṅgraha* was written in 1501: 432 Sanskrit verses in 8 chapters.
- **Contribution:**
  - He recorded and extended Mādhava's series. MacTutor: he "introduced series for π/4 that converged more rapidly".
  - The series often called the "Nīlakaṇṭha series", π = 3 + 4/(2·3·4) − 4/(4·5·6) + 4/(6·7·8) − …, is widely attributed to him or his school. I did not find it stated explicitly in MacTutor [commonly stated]. See R. Roy, *Mathematics Magazine* 63 (1990).
  - He also argued for the "incommensurable" reading of Āryabhaṭa's *āsanna* (4.2).
- **Confidence:** [verified] for his dates and the work. The exact form of the series attribution is [commonly stated].
- **Source:**
  - https://mathshistory.st-andrews.ac.uk/Biographies/Nilakantha/

### 4.6 Jyeṣṭhadeva, *Yuktibhāṣā* (c. 1530; MacTutor says c. 1550)
- **What:** A Malayalam text, unusual in Indian mathematics because it gives **proofs** (*yukti*, rationales) of Mādhava's and Nīlakaṇṭha's series.
- **Date:** c. 1530 per the Springer/HBA translation of 2008 (Sarma, with Ramasubramanian, Srinivas & Sriram). MacTutor says "about 1550". Use "c. 1530–50".
- **Confidence:** [verified] for its existence and content. The exact date is [commonly stated but disputed].
- **Sources:**
  - https://mathshistory.st-andrews.ac.uk/Biographies/Jyesthadeva/
  - https://link.springer.com/book/9781848820722

---

## 5. Greece and the Greek-speaking world

### 5.1 Antiphon and Bryson (5th century BCE)
- **Antiphon (c. 430 BCE):**
  - He inscribed a square in a circle, then an octagon, then a 16-gon, and so on, doubling the sides in the belief that the polygon would eventually coincide with the circle.
  - Aristotle dismissed this: "it is not the business of the geometer to refute the arguments of Antiphon".
- **Bryson (c. 400 BCE):** He used **both** inscribed and circumscribed polygons. Themistius reports that Bryson "declared the circle to be greater than all inscribed, and less than all circumscribed polygons". This anticipates Archimedes' two-sided squeeze.
- **Diagram:** a circle with nested inscribed squares, octagons and 16-gons (Antiphon), plus outer polygons (Bryson).
- **Confidence:** [verified] via MacTutor and the classical sources it cites.
- **Source:**
  - https://mathshistory.st-andrews.ac.uk/HistTopics/Squaring_the_circle/

### 5.2 Hippocrates of Chios: lunes (c. 440 BCE)
- **What:** The first exact **squaring of curved figures**. He showed that certain lunes, the crescent-shaped regions between two circular arcs, have areas exactly equal to rectilinear figures.
  - Classic example: on the hypotenuse and legs of a right isosceles triangle, the two small lunes together equal the triangle.
  - He did not square the circle, and MacTutor says he knew his method did not.
- **Confidence:** [verified]
- **Source:**
  - https://mathshistory.st-andrews.ac.uk/HistTopics/Squaring_the_circle/

### 5.3 Anaxagoras in prison (5th century BCE)
- See 10.1.

### 5.4 Archimedes (287–212 BCE): *Measurement of a Circle*, c. 250 BCE
- **Person / place:** Archimedes of Syracuse, Sicily.
- **The three propositions** (the surviving text is probably only a fragment of a longer work):
  1. **Prop. 1:** The area of a circle equals that of a right-angled triangle whose legs are the **radius** and the **circumference**, that is A = ½ · C · r. It is proved by exhaustion with a double *reductio*. This is the bridge showing the "area constant" and the "perimeter constant" are the same π.
  2. **Prop. 2:** A circle is to the square on its diameter as **11 : 14**, which is π ≈ 22/7. It depends on Prop. 3, so its position is probably due to a later editor.
  3. **Prop. 3:** "The circumference of any circle is greater than three times the diameter and exceeds it by a quantity less than a seventh part of the diameter but greater than ten seventy-first parts." That is **3 10/71 < π < 3 1/7**, or **223/71 < π < 22/7**: 3.14084… < π < 3.14285…. These are 2 correct decimals each; the midpoint is 3.14185.
- **How obtained (for the diagram):**
  1. **Start with hexagons.** For an inscribed hexagon, perimeter = 3 × diameter. For a circumscribed hexagon, perimeter/diameter = 2√3 = 3.4641….
  2. **Use a recurrence.** Archimedes repeatedly **bisects the angle at the centre**, doubling the sides from 6 to 12 to 24 to 48 to **96**. Geometrically he uses the angle-bisector theorem, equivalent to cot(θ/2) = cot θ + csc θ.
  3. **Bound √3 with fractions.** Because √3 is irrational he needs rational bounds: **265/153 < √3 < 1351/780**, that is 1.7320261 < 1.7320508 < 1.7320513. He gives no derivation.
  4. **Round in his own favour.** At every square root he rounds so that the inequality stays safe.
  5. **Circumscribed 96-gon:** perimeter/diameter < 14688/4673½ = 3 + 667½/4673½ < 3 1/7.
  6. **Inscribed 96-gon:** perimeter/diameter > 6336/2017¼ > 3 10/71.

  The exact 96-gon values are 3.14103 (inscribed) and 3.14271 (circumscribed).

  Diagram idea: the 30° triangle OCA, with OC the radius and CA half a side of the circumscribed hexagon, then successive bisector lines; plus a table of sides 6 → 96 with perimeter bounds closing in. Polygon perimeter ÷ diameter for (inscribed, circumscribed):

  | Sides | Inscribed | Circumscribed |
  |---|---|---|
  | 6 | 3.00000 | 3.46410 |
  | 12 | 3.10583 | 3.21539 |
  | 24 | 3.13263 | 3.15966 |
  | 48 | 3.13935 | 3.14609 |
  | 96 | 3.14103 | 3.14271 |

- **Anecdote:** none specific to this work. For his death, see 5.6.
- **Artefact:**
  - No autograph survives.
  - The text survives in Byzantine copies, including the **Archimedes Palimpsest** (see 5.7), which contains *Measurement of a Circle*.
- **Confidence:** [verified]
- **Sources:**
  - https://mathshistory.st-andrews.ac.uk/Biographies/Archimedes/
  - https://arxiv.org/abs/2412.10880 (gives the 14688/4673½ and 6336/2017¼ fractions)
  - https://en.wikipedia.org/wiki/Measurement_of_a_Circle (cross-check)

### 5.5 Archimedes, *On the Sphere and Cylinder*, and his tomb (Cicero, 75 BCE)
- **Result:**
  - A sphere's surface area is 4 × its great circle, 4πr².
  - A sphere's volume is ⅔ of the circumscribing cylinder's. Its surface is also ⅔ of the cylinder's total surface, bases included.
  - Archimedes considered this his finest result and asked that a sphere inside a cylinder be put on his tomb (MacTutor).
- **Cicero:** As quaestor in Sicily in **75 BCE**, 137 years after Archimedes' death, Cicero searched for the tomb.
  - The Syracusans denied it existed.
  - He remembered verses saying a sphere and cylinder were on top, and noticed "a small column arising a little above the bushes, on which there was the figure of a sphere and a cylinder" (MacTutor's rendering).
  - He found it near the Agrigentine Gate, overgrown with brambles. Workers with sickles cleared it; about half of each line of the inscription had worn away.
  - Source text: Cicero, *Tusculan Disputations* V.64–66. The book was written in 45 BCE.
- **Artefact:** The tomb is lost. The so-called "Tomb of Archimedes" shown to tourists in Syracuse is not his [unverified here; widely stated].
- **Confidence:** [verified]
- **Sources:**
  - https://math.nyu.edu/Archimedes/Tomb/Cicero.html
  - https://mathshistory.st-andrews.ac.uk/Biographies/Archimedes/

### 5.6 The death of Archimedes and "Do not disturb my circles"
- **What the ancient sources say:**
  - **Plutarch** (*Life of Marcellus*, c. CE 100) gives three versions:
    1. He was absorbed in a diagram and refused to go to Marcellus until he had finished, and an angry soldier killed him.
    2. He begged the soldier to wait so he could finish, but was killed anyway.
    3. Soldiers thought the instruments he was carrying were gold.
  - **Livy** XXV.31 says he was killed "by a soldier who did not know who he was".
  - **Valerius Maximus** VIII.7.ext.7 (c. CE 30) has him say *"noli, obsecro, istum disturbare"*, "I beg you, don't disturb this". He was drawing in the dust.
  - **Tzetzes** (12th century): "Stand away, fellow, from my diagram."
  - **Zonaras** (12th century): "Let them come at my head, but not at my line!"
- **Verdict:** The phrase "Do not disturb my circles" (*Noli turbare circulos meos*) does not appear in any ancient source; it is a later legendary polish. **[myth]** as a quotation. The general story that he was killed while absorbed in geometry is [commonly stated but disputed], since accounts vary.
- **Sources:**
  - https://math.nyu.edu/Archimedes/Death/Histories.html
  - https://mathshistory.st-andrews.ac.uk/Biographies/Archimedes/

### 5.7 The Archimedes Palimpsest
- **History:**
  1. A 10th-century Byzantine copy of Archimedes, probably made in Constantinople.
  2. It was scraped and overwritten as a prayer book, whose colophon is dated **13 April 1229**. The colophon was read in 2002 by John Lowden.
  3. **J. L. Heiberg** identified and photographed it in Constantinople in 1906 and last studied it in 1908.
  4. It then disappeared. It was in a French private collection by the mid-20th century.
  5. Christie's New York sold it in **October 1998** for **$2,000,000** to an anonymous collector. The Greek Orthodox Patriarchate's legal challenge failed.
  6. Since **January 1999** it has been on deposit at the **Walters Art Museum, Baltimore**, for conservation and multispectral imaging (1999–2008, led by curator Will Noel).
- **Contents:**
  - It contains *Measurement of a Circle* and *On the Sphere and Cylinder*, among other works.
  - It holds the **only** surviving copies of *The Method* and of *Stomachion* in Greek, and the only Greek text of *On Floating Bodies*.
- **Artefact:** The Walters Art Museum, Baltimore, holds it on deposit; it is owned by a private collector. I found **no** confirmed catalogue number. "W.574" circulates online [unverified]; do not print it.
- **Confidence:** [verified]
- **Sources:**
  - https://www.archimedespalimpsest.org/about/history/
  - https://www.pbs.org/wgbh/nova/physics/inside-archimedes-palimpsest.html

### 5.8 Heron of Alexandria (fl. c. CE 60)
- **What:** In *Metrica* I.25/26, Heron quotes a lost work of Archimedes, *On Plinthides and Cylinders*, as giving the bounds **211875/67441** and **197888/62351**, which he then "reduced to least numbers as 22 to 7".
- **Problem:** As printed, **both** fractions exceed π (3.14164 and 3.17377), so the text is corrupt. Editors have proposed emendations, for example 195882/62351 > π > 211872/67441, which brackets π correctly.
- **Confidence:** [verified] that the passage exists and is textually corrupt. Any "Archimedes' better bounds" claim built on it is [commonly stated but disputed].
- **Sources:**
  - https://link.springer.com/article/10.1007/s00407-023-00308-y
  - https://encyclopedia.com/science/dictionaries-thesauruses-pictures-and-press-releases/hero-alexandria-mathematics

### 5.9 Ptolemy (c. CE 150): 3;8,30 = 377/120
- **Value:** In sexagesimal 3;8,30 = 3 + 8/60 + 30/3600 = 3 17/120 = **377/120 = 3.141666…**. That is 3 correct decimals, an error of +7.4 × 10⁻⁵.
- **How obtained:** Not stated by Ptolemy. A common modern explanation is that it follows from his chord table: the chord of 1° in a circle of radius 60 is 1;2,50, and 360 × 1;2,50 ÷ 120 = 3;8,30. [commonly stated; not checked against the *Almagest* here]
- **Confidence:** [verified] for the value (Bailey et al.; Gourdon & Sebah). The derivation is [commonly stated].
- **Sources:**
  - https://www.davidhbailey.com/dhbpapers/pi-quest.pdf
  - https://gauss.dartmouth.edu/~m56s13/Gourdan2010notes_computing_pi_through_ages.pdf

---

## 6. China

### 6.1 The early value 3: *Zhoubi suanjing* and the *Nine Chapters*
- **Date:**
  - The *Nine Chapters on the Mathematical Art* (*Jiuzhang suanshu*) was compiled roughly 200 BCE – CE 50. Most historians say shortly after 200 BCE; Liu Hui himself believed it was much older.
  - The *Zhoubi suanjing* dates from roughly the same Han period [date not verified here].
- **Value:** **π = 3**, that is circumference = 3 × diameter. The DSB states "the ancient value of π used in China was 3".
  - The rule "area = half circumference × half diameter", which is correct in itself, appears in the *Nine Chapters*. It is quoted and endorsed by Liu Hui: "multiplying half the diameter and half the circumference, one gets the area".
  - The specific "diameter 1, circumference 3" wording in the *Zhoubi* I did not verify [unverified].
- **Confidence:** [verified] for π = 3 in early Chinese practice.
- **Sources:**
  - https://mathshistory.st-andrews.ac.uk/DSB/Liu_Hui.pdf (DSB, Ho Peng Yoke)
  - https://mathshistory.st-andrews.ac.uk/HistTopics/Nine_chapters/

### 6.2 Liu Xin (d. CE 23): 3.1547
- **Value:** ≈ **3.1547**, 1 correct decimal. The method is unknown.
- **Context:** It is often linked to the standard bronze grain measure (*jialiang hu*) made for **Wang Mang** in CE 9. One source says that measure is in the **National Palace Museum, Taipei** [single source]. Implied values from Wang Mang-era vessels of 3.1590, 3.1497 and 3.167 are also quoted [single source].
- **Confidence:** [verified] for 3.1547 (DSB and MacTutor). The museum attribution is [single source].
- **Sources:**
  - https://mathshistory.st-andrews.ac.uk/DSB/Liu_Hui.pdf
  - https://mathshistory.st-andrews.ac.uk/Biographies/Liu_Hui/

### 6.3 Zhang Heng (CE 78–139): √10, 92/29 (and the doubtful "730/232")
- **Value:**
  - **√10 ≈ 3.1623.** MacTutor says this came from a treatise on the circles inscribed in and circumscribed about a square, and calls it a theoretical rather than measured value.
  - **92/29 ≈ 3.1724.** Source: the DSB.
- **"730/232" (≈ 3.1466)** is widely repeated online [unverified as a value Zhang intended]. In his *Lingxian* the sun's and moon's diameters are given as fractions of the heavens' circumference and of the earth's breadth, with denominators of 730 and 232. Reading the ratio of those as π is a modern inference. Note that 736/232 = 92/29 exactly, so a misprint chain is possible [my observation, unverified].
- **Anecdote:** Zhang Heng also invented a seismoscope (CE 132), a bronze vessel with eight dragons dropping balls into eight toads' mouths. It detected an earthquake in February 138.
- **Confidence:** [verified] for √10 (DSB and MacTutor). 92/29 is [single source] (DSB). 730/232 is [unverified].
- **Sources:**
  - https://mathshistory.st-andrews.ac.uk/Biographies/Zhang_Heng/
  - https://mathshistory.st-andrews.ac.uk/DSB/Liu_Hui.pdf

### 6.4 Wang Fan (CE 219–257): 142/45
- **Value:** 142/45 = 3.1555…, 1 correct decimal. The method is unknown.
- **Confidence:** [verified] (DSB; Wikipedia, as a cross-check).
- **Source:**
  - https://mathshistory.st-andrews.ac.uk/DSB/Liu_Hui.pdf

### 6.5 Liu Hui (fl. CE 263): polygon algorithm, 3.14, 3927/1250
- **Date / place:** His commentary on the *Nine Chapters* is traditionally dated **263 CE**, though he did not date it himself. He worked in the Kingdom of Wei.
- **Value / method:**
  - From a 96-gon, which gives the area of the 192-gon, he took **3.14 = 157/50**, which became known as the "Hui rate". That is 2 correct decimals.
  - Later he gave **3.1416 = 3927/1250**, 3 correct decimals. Some scholars attribute 3927/1250 to Zu Chongzhi rather than Liu Hui [commonly stated but disputed].
  - The DSB says he "also used a polygon of 3,072 sides and obtained his best value, 3.14159".
- **How obtained (diagram):**
  1. Inscribe a regular hexagon in a circle of radius r = 1 *chi* (10 *cun*); its side equals r.
  2. To double the sides, take a side AB with midpoint M. Extend OM to meet the circle at C, so AC is a side of the 12-gon.
  3. Use the *gougu* (Pythagorean) theorem: OM = √(r² − (AB/2)²), MC = r − OM, and AC = √((AB/2)² + MC²). Repeat: L₆ = 1, L₁₂ = 0.517638, L₂₄ = 0.261052, L₄₈ = 0.130806, L₉₆ = 0.065438.
  4. **Area trick:** the area of the 2n-gon equals ½ × (perimeter of the n-gon) × r. This uses the kites OACB.
  5. **Two-sided bound from inscribed polygons only:** S₂ₙ < (circle area) < S₂ₙ + (S₂ₙ − Sₙ). The extra strips are rectangles on each side AB with height MC, and they cover the leftover segments.
  6. With n = 96, the usual report is **3.14 + 64/62500 < π < 3.14 + 169/62500**, that is **3.141024 < π < 3.142704**. My check: S₉₆ = 3.139350 and S₁₉₂ = 3.141032, so the upper bound is 3.142714. This is consistent with his rounding.
- **Quote:** Liu Hui's famous lines on cutting finer and finer ("the finer the cut, the smaller the loss … cut and cut again until it cannot be cut further, then it coincides with the circle and nothing is lost") circulate in several English renderings.
  - I could not confirm a scholarly English translation [unverified wording]. Use a reputable translation, for example Dauben 2007 or Martzloff 1997, before printing.
  - The Chinese source text is in his commentary to *Nine Chapters* Ch. 1.
- **Note:** MacTutor states that he did *not* use circumscribed polygons as Archimedes did. The upper bound comes from the area inequality.
- **Artefact:** No original survives. The text is transmitted in later editions of the *Nine Chapters*.
- **Confidence:** [verified] for the method, 3.14 and the 3072-gon. The specific bounds are [commonly stated] (MathWorld; Wikipedia). The 3927/1250 attribution is [commonly stated but disputed].
- **Sources:**
  - https://mathshistory.st-andrews.ac.uk/Biographies/Liu_Hui/
  - https://mathshistory.st-andrews.ac.uk/DSB/Liu_Hui.pdf
  - https://mathworld.wolfram.com/LiuHuisExhaustionMethod.html

### 6.6 Zu Chongzhi (429–500/501) and his son Zu Gengzhi: 3.1415926 < π < 3.1415927; 22/7 and 355/113
- **Person / place:**
  - Zu Chongzhi (祖沖之) lived 429–500 by the usual dating; MacTutor gives 501. He worked in Jiankang (Nanjing) under the Liu Song and Southern Qi dynasties.
  - He worked with his son **Zu Gengzhi** (祖暅之, also called Zu Geng or Zu Xuan).
  - He was also an astronomer: his calendar of 462 used a 391-year cycle with 144 leap months. MacTutor spells it "Tam-ing"; usually it is the *Daming* calendar.
- **Value:**
  - Bounds **3.1415926 < π < 3.1415927**: 7 correct decimals.
  - The "approximate ratio" (*Yuelü* 約率) **22/7**, 2 correct decimals.
  - The "close ratio" (*Milü* 密率) **355/113 = 3.14159292…**, 6 correct decimals, an error of +2.7 × 10⁻⁷.
  - 355/113 is the best fraction with a denominator below 16,604.
- **Source text:** The *Sui shu* (History of the Sui dynasty, compiled in the 7th century under Wei Zheng, with the calendar treatise by Li Chunfeng), *Lülizhi* (Treatise on Harmonics and Calendar).
  - It records that he took a diameter of 1 *zhang* divided into 100,000,000 units (*yi*). The circumference's "excess" bound (盈數) is 3 zhang 1 chi 4 cun 1 fen 5 li 9 hao 2 miao 7 hu; the "deficit" bound (朒數) is …6 hu; "the true value lies between".
  - Then: 密率，圓徑一百一十三，圓周三百五十五。約率，圓徑七，周二十二 ("Close ratio: diameter 113, circumference 355. Approximate ratio: diameter 7, circumference 22.")
- **How obtained:** Unknown, because the book that described the method, the ***Zhui Shu*** (綴術, "Method of Interpolation"), is **lost**. The usual guess is Liu Hui's method carried to a **24,576-gon** (12,288 × 2), which would need repeated square roots to about 9 digits. MacTutor calls this inferred, not documented [commonly stated but disputed].
- **The *Zhui Shu*:**
  - Li Chunfeng edited it in 656 and it became an Imperial Academy textbook.
  - It was reprinted as one of the "Ten Classics" in 1084.
  - Reportedly it was dropped because students found it too hard, and it was lost by about the early 12th century (MacTutor).
- **How long the record stood:** The 7-decimal precision was not surpassed until **al-Kashi (1424)**, roughly 900+ years later.
  - In Europe, 355/113 was found independently by **Valentin Otho (1573)** and is associated with **Adriaan Anthonisz** and his son **Adriaan Metius**. Metius took the mediant of 333/106 and 377/120.
  - In China, the DSB says 355/113 "disappeared for many centuries" until Zhao Youqin (c. 1300) took it up again.
- **Confidence:** [verified] for the values and the *Sui shu* record. The method is [commonly stated but disputed]. A Taiwanese article notes that some scholars question whether the 密率 passage is original; I did not check this, so treat it as a possible caveat [unverified].
- **Sources:**
  - https://mathshistory.st-andrews.ac.uk/Biographies/Zu_Chongzhi/
  - https://mathshistory.st-andrews.ac.uk/DSB/Liu_Hui.pdf
  - https://www.maa.org/press/periodicals/convergence/mathematical-treasure-arithmetic-and-geometry-of-metius

---

## 7. The Islamic world

### 7.1 al-Khwārizmī (c. 780 – c. 850): three values, *Algebra*, c. 820s
- **Value / method:** In *al-Kitāb al-mukhtaṣar fī ḥisāb al-jabr wa'l-muqābala* he gives three rules for the circumference:
  1. d × 3 1/7, which he calls the easiest;
  2. √(10 d²);
  3. the "astronomers'" rule, d × 62,832 / 20,000 (= 3.1416), an Indian value.
- **Confidence:** [verified] for 3.1416 (Muslim Heritage summary; Bailey; Gourdon). The full set of three rules is [single source] (Muslim Heritage).
- **Sources:**
  - https://muslimheritage.com/pi-in-arabic-mathematics/
  - https://www.davidhbailey.com/dhbpapers/pi-quest.pdf

### 7.2 Banū Mūsā (9th century, Baghdad)
- **What:** In their book on measuring plane and spherical figures they re-derived **3 10/71 < π < 3 1/7** by an Archimedes-style method, though not an identical one.
- **Confidence:** [single source] (Muslim Heritage).
- **Source:**
  - https://muslimheritage.com/pi-in-arabic-mathematics/

### 7.3 al-Bīrūnī (973–1048): *al-Qānūn al-Masʿūdī*, c. 1030
- **Method:** The perimeters of inscribed and circumscribed **180-gons**, taking a mean. Muslim Heritage says the result was "not much more accurate" than the Indian 3.1416. The numerical value often quoted, ≈ 3.1417, I did not verify [unverified].
- **Quote (verified via Tsaban & Garber):** In *Qānūn* Book III, ch. 5: "and the number of the circumference has also a ratio to the number of the diameter, although this (ratio) is irrational." Tsaban & Garber call it "the only explicit statement concerning the irrationality of π in the earlier extant literature" before Maimonides.
- **Confidence:** [verified] for the quotation (Tsaban & Garber, citing Rosenfeld and Youschkevitch). The method is [single source].
- **Sources:**
  - https://u.cs.biu.ac.il/~tsaban/Pdf/PublishedBackUp/HebpiBU.pdf
  - https://muslimheritage.com/pi-in-arabic-mathematics/

### 7.4 Jamshīd al-Kāshī (c. 1380 – 22 June 1429): *Treatise on the Circumference* (*al-Risāla al-muḥīṭiyya*), July 1424
- **Person / place:** Ghiyāth al-Dīn Jamshīd al-Kāshī, born in Kashan, Iran. He worked in **Samarkand** at the scientific school of the ruler-astronomer **Ulugh Beg**, founded c. 1420. Ulugh Beg began building his observatory in 1424.
- **Value:**
  - 2π to **9 sexagesimal places**, converted to **16 decimal places**:
    - **2π ≈ 6;16,59,28,1,34,51,46,14,50.** This is my conversion of the true value, which rounds to this; it is the form usually reported.
    - Equivalently **π ≈ 3;8,29,44,0,47,25,53,7,25** (Muslim Heritage).
    - In decimal, **π ≈ 3.14159265358979325**: **16 correct decimals**, an error of about 1 × 10⁻¹⁷.
  - Strick says "10-digit accuracy" in sexagesimal; MacTutor says 9 sexagesimal places. The difference is a matter of counting.
- **How obtained (diagram):**
  1. Start from an inscribed hexagon in a circle of **radius 60**.
  2. Double the sides **28 times**, to a polygon of **3 × 2²⁸ = 805,306,368 sides**. Use a recurrence for the chord of the supplementary arc, working in sexagesimal with enough extra places to control rounding.
  3. Compute the perimeters of the inscribed and circumscribed polygons and take a value between them.
- **Why that precision:** He chose the precision so that, for a circle the size of the celestial sphere (then estimated at about 600,000 Earth diameters), the error in the circumference would be less than the width of a **horse's hair**, an old unit of about 0.7 mm (Strick). Muslim Heritage phrases the target as "closest that might be, save for the knowledge of Almighty Allah" [single source for that wording].
- **Also:** *Key to Arithmetic* (*Miftāḥ al-ḥisāb*), completed 2 March 1427, uses decimal fractions as well as sexagesimal ones, about 150 years before Stevin.
- **Quote:** Ulugh Beg, after al-Kāshī's death: "a remarkable scientist, one of the most famous in the world, who had a perfect command of the science of the ancients" (MacTutor).
- **Anecdote:** al-Kāshī's surviving Persian letters to his father in Kashan describe scientific life at Samarkand (MacTutor).
- **How long the record stood:** Until van Roomen (1593, 15–16 decimals) and van Ceulen (1596, 20 decimals), about 170 years.
- **Artefact:** A manuscript of the treatise, **Mashhad, Āstān-e Qods (Holy Shrine) Library MS 5389**, published in facsimile by Hogendijk (2009) and in Tehran (2013). Whether it is al-Kāshī's autograph is debated: Hogendijk initially thought not, and others argued for authenticity.
- **Confidence:** [verified] for the date, the 16 decimals and the polygon. The "horse's hair" image is [verified] in substance (Strick; Muslim Heritage).
- **Sources:**
  - https://mathshistory.st-andrews.ac.uk/Biographies/Al-Kashi/
  - https://mathshistory.st-andrews.ac.uk/Strick/al-kashi.pdf
  - https://ismi.mpiwg-berlin.mpg.de/text/499858 (Hogendijk 2009, *ZGAIW* 19)

### 7.5 Ulugh Beg and Samarkand
- **What:** Ulugh Beg (1394–1449), Timurid ruler of Samarkand, founded a school (madrasa) c. 1420 and invited about 60 scientists. He began a great observatory in 1424 (MacTutor). Its remains survive in Samarkand, Uzbekistan [widely stated; not specifically verified here].
- **Confidence:** [verified] for the founding dates (MacTutor al-Kāshī page).
- **Source:**
  - https://mathshistory.st-andrews.ac.uk/Biographies/Al-Kashi/

---

## 8. Europe 1200–1650

### 8.1 Fibonacci (Leonardo of Pisa), *Practica geometriae*, 1220
- **Value:** **864/275 = 3.141818…**: 3 correct decimals, an error of +2.3 × 10⁻⁴.
- **Method:** An Archimedes-style 96-gon. The exact intermediate figures, sometimes quoted as 1440/458⅓ and so on, I could **not verify** [unverified].
- **Confidence:** [verified] for the value (Bailey et al.; Gourdon & Sebah).
- **Sources:**
  - https://www.davidhbailey.com/dhbpapers/pi-quest.pdf
  - https://gauss.dartmouth.edu/~m56s13/Gourdan2010notes_computing_pi_through_ages.pdf

### 8.2 Valentin Otho (1573) and Adriaan Anthonisz / Metius: 355/113 rediscovered in Europe
- **What:**
  - Otho gave 355/113 in 1573 (Bailey; Gourdon).
  - Adriaan Metius reported that his father, Adriaan Anthonisz, found it as the mediant of the bounds **333/106 < π < 377/120**: (333 + 377)/(106 + 120) = 710/226 = 355/113. The bounds are credited to Simon a Quercu.
- **Confidence:** [verified] for Otho 1573 (two tables). The Metius story is [single source] (MAA Convergence). Metius's book date: one source says 1626; the "1611" sometimes quoted is [unverified].
- **Sources:**
  - https://www.davidhbailey.com/dhbpapers/pi-quest.pdf
  - https://www.maa.org/press/periodicals/convergence/mathematical-treasure-arithmetic-and-geometry-of-metius

### 8.3 François Viète (1540–1603): 9 decimals (393,216-gon) and the first infinite product (1593)
- **Value:** **3.1415926535 < π < 3.1415926537**: 9 correct decimals, 10 by some counts.
- **Method:**
  - Archimedes' method with polygons of **6 × 2¹⁶ = 393,216 sides**, obtained by 16 doublings of a hexagon.
  - The date is often given as **1579** (*Canon mathematicus*). MacTutor and the standard references place the calculation in the **1593** *Variorum de rebus mathematicis responsorum liber VIII*; one chronology cites Liber VII.
- **Infinite product (1593, same work), "Viète's formula":**
  2/π = √½ · √(½ + ½√½) · √(½ + ½√(½ + ½√½)) · …
  - Diagram: start with a square inscribed in a circle and double the sides repeatedly. The ratio of areas of the n-gon to the 2n-gon is cos(π/n), and the product of these cosines converges to 2/π.
  - MacTutor: "as far as is known, the earliest infinite representation of π".
- **Confidence:** [verified] for the polygon, the bounds and the product. The 1579 vs 1593 date is [commonly stated but disputed]; prefer 1593.
- **Sources:**
  - https://mathshistory.st-andrews.ac.uk/Biographies/Viete/
  - https://homepages.math.uic.edu/~kauffman/Viete.pdf

### 8.4 Adriaan van Roomen (Romanus) (1561–1615): 16 decimals, 1593
- **Value:** π to **16 decimals** (MacTutor). Gourdon & Sebah and Bailey et al. count **15 correct**.
- **Method:**
  - Archimedes' method with polygons of **2³⁰ sides** (MacTutor; Gourdon).
  - The DSB (Encyclopedia.com) instead says he used the side of a **251,658,240-gon** (= 15 × 2²⁴).
  - In *Ideae mathematicae pars prima* (Antwerp, 1593).
  - **Settled from the book itself** (p. 97, scan bub_gb_qinevzxnHFoC, Internet Archive): the table for the inscribed polygon gives the index "2.5165.8240", so **251,658,240 sides**, and the value 3.1415 9265 3589 7930, right to 15 decimals. 2³⁰ is wrong.
- **Anecdote:** In the same book he challenged "mathematicians all over the world" to solve an equation of degree 45. When the Dutch ambassador boasted that no Frenchman could solve it, Henri IV asked Viète, who solved it by seeing that it was a trigonometric identity, and published in 1595. The two became friends (MacTutor).
- **Confidence:** [verified] for 1593 and 15–16 decimals. The polygon size is [verified] in the 1593 book; 2³⁰ is a common error.
- **Sources:**
  - https://mathshistory.st-andrews.ac.uk/Biographies/Roomen/
  - https://www.encyclopedia.com/science/dictionaries-thesauruses-pictures-and-press-releases/roomen-adriaan-van

### 8.5 Ludolph van Ceulen (1540–1610): 20, then 35 decimals; the "Ludolphine number"
- **Person / place:**
  - Born 28 January 1540 in Hildesheim; died 31 December 1610 in Leiden; buried 2 January 1611 in the **Pieterskerk, Leiden**.
  - He was a **fencing master**: he opened a fencing school in Delft in 1580 and one in Leiden in 1594.
  - He taught arithmetic, surveying and fortification at Leiden's engineering school, founded in 1600.
- **Values and how they were published:**
  1. **1596, *Van den Circkel*:** **20 decimals**. MacTutor says he used a polygon of 15 × 2³¹ sides; Gourdon & Sebah say 60 × 2³³ [commonly stated but disputed].
  2. **1615 (posthumous), *De arithmetische en geometrische fondamenten*:** **33 decimals**, published by his widow, **Adriana Simonsdochter**.
  3. **35 decimals:** computed with polygons of **2⁶² sides**. First printed by his pupil **Willebrord Snell** in *Cyclometricus* (1621).
- **The tombstone:**
  - The 35 decimals were engraved on his tombstone as bounds: 3.14159265358979323846264338327950288 < π < …950289.
  - The original stone was **lost**: MacTutor says c. 1800; others say "in the 19th century".
  - The text survived in a 1712 guidebook.
  - A reconstructed memorial stone was unveiled in the Pieterskerk on **5 July 2000** by **Prince Willem-Alexander**, during the "Pi in de Pieterskerk" event for World Mathematical Year 2000.
- **Name:** In Germany π was long called the **"Ludolphsche Zahl"**. Duden spells it *ludolfsche Zahl* (also *Ludolf'sche Zahl*) and marks it as rarely used.
- **Confidence:** [verified]
- **Sources:**
  - https://mathshistory.st-andrews.ac.uk/Biographies/Van_Ceulen/
  - https://pub.math.leidenuniv.nl/~smitbde/pop/naw5-2000-01-3-250.pdf (report on the 2000 ceremony)
  - https://www.duden.de/rechtschreibung/ludolfsche_Zahl

### 8.6 Willebrord Snell (Snellius), *Cyclometricus*, 1621
- **What:**
  - He improved Archimedes' method by combining inscribed and circumscribed information.
  - The lower bound (due to **Nicholas of Cusa**, c. 1450) is 3 sin x/(2 + cos x) ≤ x. Snell's upper bound is x ≤ (2 sin x + tan x)/3.
  - With his refinements a **96-gon gives 7 decimals** where the classical method gives 2 (MacTutor).
  - He re-derived van Ceulen's digits using a 2³⁰-gon instead of 2⁶², getting 34 decimals (Gourdon; MacTutor).
  - He did not prove his inequalities rigorously; Huygens did (8.8).
- **Confidence:** [verified]
- **Sources:**
  - https://mathshistory.st-andrews.ac.uk/Biographies/Snell/
  - https://arxiv.org/abs/2412.10880

### 8.7 Christoph Grienberger (1630): 39 decimals
- **What:** A Jesuit astronomer in Rome. He used Snell's method to reach **39 decimals**, published in *Elementa trigonometrica* (1630). This is the last major record by polygons.
- **Confidence:** [verified] for 39 (EB1911; Vatican Observatory; Gourdon & Sebah). Wikipedia's chronology says 38 [minor dispute].
- **Sources:**
  - https://www.vaticanobservatory.org/sacred-space-astronomy/homemade-pi-part-ii/
  - https://gauss.dartmouth.edu/~m56s13/Gourdan2010notes_computing_pi_through_ages.pdf

### 8.8 Christiaan Huygens, *De circuli magnitudine inventa*, 1654
- **Value:** From an inscribed **60-gon**: **3.1415926533 < π < 3.1415926538**, 9 correct decimals. His working gave 3.14159265339060 < π < 3.14159265377520.
- **Method:**
  - He gave the first rigorous proofs of the Cusa and Snell inequalities, which are Theorems XII and XIII of *Inventa*.
  - He added new "barycentric" inequalities, derived from the centre of gravity of a circular segment.
  - Numerical analysts recognise these as the first examples of **Richardson extrapolation**, nearly three centuries early.
  - Comparison: Cusa's bound with a hexagon and Snell's with a 12-gon already give 3.1411 < π < 3.1424, which Archimedes needed a 96-gon to match.
- **Note:** Huygens was 25. Villarino & Várilly's introduction misprints the upper bound as 3.1415936538; their equation (3.16) has it correctly.
- **Confidence:** [verified]
- **Source:**
  - https://arxiv.org/abs/2412.10880

---

## 9. The calculus era (1650–1900)

### 9.1 John Wallis, *Arithmetica infinitorum* (written 1655, published 1656)
- **Value / method:** The **Wallis product**:
  π/2 = (2·2·4·4·6·6·8·8…)/(1·3·3·5·5·7·7·9…)
- **How obtained:**
  - Wallis wanted the area under y = (1 − x²)^½ from 0 to 1, a quarter circle, which equals π/4.
  - He could do ∫(1 − x²)ⁿ for whole-number n but not for n = ½, so he **interpolated** between the integer cases. He introduced the word "interpolation".
  - Diagram idea: the quarter-circle shaded, plus a table of the integer-power areas with the "missing" half-power column.
- **Anecdote:** Huygens at first refused to believe the product until shown that it gave π numerically (MacTutor).
- **Confidence:** [verified]
- **Source:**
  - https://mathshistory.st-andrews.ac.uk/Biographies/Wallis/

### 9.2 William Brouncker's continued fraction (c. 1655)
- **Value:** 4/π = 1 + 1²/(2 + 3²/(2 + 5²/(2 + 7²/(2 + …))))
- **How:** Brouncker gave it in response to Wallis's product, probably finding it in 1654–55. Wallis printed it in *Arithmetica infinitorum*. Brouncker became the **first President of the Royal Society**, 1662–77.
- **Confidence:** [verified]
- **Sources:**
  - https://mathshistory.st-andrews.ac.uk/Biographies/Brouncker/
  - https://mathshistory.st-andrews.ac.uk/HistTopics/Pi_through_the_ages/

### 9.3 James Gregory (1638–1675): the arctangent series, letter of 15 February 1671
- **What:** In a letter from **St Andrews** to John Collins dated **15 February 1671**, Gregory gave series including the equivalent of arctan x = x − x³/3 + x⁵/5 − …. With x = 1 this gives the π/4 series.
- **Also:**
  - In *Vera circuli et hyperbolae quadratura* (1667) he tried to prove that the circle cannot be squared, in effect that π is transcendental. MacTutor: his conclusion was right but the proof had a subtle error.
  - He died in October 1675, aged 36, after a stroke while showing students the moons of Jupiter in Edinburgh.
- **Confidence:** [verified]
- **Sources:**
  - https://mathshistory.st-andrews.ac.uk/Biographies/Gregory/
  - https://www.newtonproject.ox.ac.uk/view/texts/normalized/NATP00372

### 9.4 Gottfried Wilhelm Leibniz: π/4 = 1 − 1/3 + 1/5 − 1/7 + … (found 1673–74, published 1682)
- **What:**
  - Leibniz found the series independently in 1673–74 and told Oldenburg about it in 1674.
  - He published it in February 1682 in the first volume of *Acta Eruditorum*, under the title "De vera proportione circuli ad quadratum circumscriptum in numeris rationalibus expressa".
  - It is now called the Madhava–Gregory–Leibniz series.
  - It converges **very slowly**: about 10,000 terms are needed for 4 correct decimals (MacTutor).
- **Confidence:** [verified]
- **Sources:**
  - https://dbnl.org/tekst/huyg003oeuv20_01/huyg003oeuv20_01_0076.php (Huygens' *Œuvres*, editorial note)
  - https://www.17centurymaths.com/contents/Leibniz/ae6.pdf (English translation by Ian Bruce)

### 9.5 Isaac Newton: π to about 15–16 decimals (c. 1665–66), and the "ashamed" quote (1676)
- **π computation:**
  - During the plague years Newton found π to about 15–16 decimals. Bailey et al.: "He published 15 digits". Gourdon & Sebah list it under 1671 with 15 digits. Other tables say 16 [commonly stated; details vary].
  - Method: the area of a circular segment (the region under y = √(x − x²) from 0 to ¼) plus a triangle. Expand with his binomial series:
    π = 3√3/4 + 24 (1/12 − 1/(5·2⁵) − 1/(28·2⁷) − 1/(72·2⁹) − …)
  - One popular account says he used 22 terms [single source].
- **The quote, with its correct context:**
  - In his letter to **Henry Oldenburg** of **24 October 1676**, the *Epistola posterior* intended for Leibniz, written in Latin, Newton describes computing hyperbolic **logarithms** (ln 2 = 0.6931471805597, ln 10 = 2.3025850929933, and so on) from the area under a hyperbola. He then writes:
  - *"Pudet dicere ad quot figurarum loca has computationes otiosus eo tempore perduxi. Nam tunc sane nimis delectabar inventis hisce."*
  - My literal translation: "I am ashamed to say to how many places of figures I carried these computations, having nothing else to do at that time; for then I took far too much delight in these discoveries."
  - The popular English form, "I am ashamed to tell you to how many figures I carried these computations, having no other business at the time", is quoted, for example, by Bailey et al. 1997 in connection with π.
  - **The computations were logarithms, not π.** A separate Newton memorandum says that in summer 1665 he "computed the area of the Hyperbola at Boothby … to two and fifty figures".
- **Artefact:** Scribal copies of the letter are at **Cambridge University Library, MS Add. 3977.1** (c. 1700 copy) and **MS Add. 3977.4**, in the Portsmouth Collection, transcribed by the Newton Project. I did not verify the location of the original sent letter. The *Correspondence of Isaac Newton*, vol. 2 (ed. Turnbull, 1960), prints it.
- **Confidence:** [verified] for the Latin text and its context (primary transcription). The π digit count is [commonly stated].
- **Sources:**
  - https://www.newtonproject.ox.ac.uk/view/texts/normalized/NATP00180
  - https://www.newtonproject.ox.ac.uk/view/texts/normalized/NATP00196
  - https://www.davidhbailey.com/dhbpapers/pi-quest.pdf

### 9.6 Abraham Sharp (1653–1742): 72 decimals (71 correct), 1699
- **Method:** Gregory's series at x = 1/√3, using π/6 = arctan(1/√3) = (1/√3)(1 − 1/(3·3) + 1/(5·3²) − …). The work was encouraged by Edmond Halley.
- **Person / place:** He lived at Horton Hall, Little Horton, near Bradford, Yorkshire. He was Flamsteed's assistant at Greenwich.
  - MacTutor reports Sharp's own complaint that Halley used his methods and claimed them.
  - The result was printed in Sherwin's *Mathematical Tables*; MacTutor cites the 1710 edition.
- **Confidence:** [verified] for 72 digits computed. "71 correct" is [commonly stated] (Bailey; Gourdon & Sebah).
- **Source:**
  - https://mathshistory.st-andrews.ac.uk/Biographies/Sharp/

### 9.7 John Machin (1680–1751): 100 decimals, 1706
- **Formula:** **π/4 = 4 arctan(1/5) − arctan(1/239)**
- **Why it works (a lovely diagram):**
  - Let tan α = 1/5. Then tan 2α = 5/12 and **tan 4α = 120/119**, just over 1.
  - So 4α overshoots 45° by a tiny angle β with tan β = (120/119 − 1)/(1 + 120/119) = **1/239**.
  - Both series converge fast because 1/5 and 1/239 are small.
  - Diagram idea: four copies of the 5-by-1 right-angled triangle's angle laid side by side, overshooting the 45° line by the sliver arctan(1/239).
- **Publication:** It was printed without proof in William Jones's *Synopsis Palmariorum Matheseos* (1706), p. 243: "True to above a 100 Places; as Computed by the Accurate and Ready Pen of the Truly Ingenious Mr. John Machin".
  - Machin became Gresham Professor of Astronomy (1713) and Secretary of the Royal Society (1718–47).
- **Legacy:** Machin-type formulas were the workhorse of nearly every record from 1706 to the 1970s, including ENIAC.
- **Confidence:** [verified]
- **Sources:**
  - https://mathshistory.st-andrews.ac.uk/Biographies/Machin/
  - https://archive.org/details/SynopsisPalmariorumMatheseosOrANewIntroductionToTheMathematics

### 9.8 William Jones, *Synopsis Palmariorum Matheseos* (London, 1706): first π for the circle ratio
- **Person:** William Jones (1675–1749), born in Llanfihangel Tre'r Beirdd, **Anglesey, Wales**, the son of a farmer.
  - He went to a charity school and taught navigation at sea (1695–1702).
  - He was at the battle of Vigo Bay (1702) and taught mathematics in London coffee houses.
  - He was elected FRS in 1711 and was a friend of Newton.
- **Where in the book** (I checked the scanned text on the Internet Archive):
  - **p. 243:** π first appears in "Periphery (π)", alongside Machin's 100-plus-decimal value.
  - **p. 263:** "…in the Circle, the Diameter is to Circumference as 1 to [Machin's series] = **3.14159, &c. = π**". It continues: "This Series (among others for the same purpose, and drawn from the same Principle) I receiv'd from the Excellent Analyst, and my much Esteem'd Friend Mr. John Machin".
- **Why "π":** It is usually explained as the first letter of Greek *periphereia* / *perimetros* [commonly stated; Jones does not say].
- **Artefact:** Copies of the 1706 book are in many libraries, and a full scan is on the Internet Archive. Jones's library and papers (c. 15,000 books) went to the Earls of Macclesfield. The Macclesfield Collection of Newton papers is now at Cambridge University Library.
- **Confidence:** [verified]
- **Sources:**
  - https://archive.org/details/SynopsisPalmariorumMatheseosOrANewIntroductionToTheMathematics
  - https://mathshistory.st-andrews.ac.uk/Biographies/Jones/
  - https://mathshistory.st-andrews.ac.uk/Miller/mathsym/constants/

### 9.9 Earlier notation: Oughtred, Barrow, David Gregory
- **William Oughtred:** π/δ ("periphery over diameter") in *Clavis mathematicae* from the **1647** edition onward (Cajori via Jeff Miller). Here π stands for the perimeter of a given circle, not for the constant.
- **Isaac Barrow:** a similar π/δ [single source: MoMath/Wolfram].
- **David Gregory (1697):** π/ρ for circumference over radius, that is 6.28… (MacTutor; MoMath).
- **Confidence:** [verified] for Oughtred and David Gregory; Barrow is [single source].
- **Sources:**
  - https://mathshistory.st-andrews.ac.uk/Miller/mathsym/constants/
  - https://mathshistory.st-andrews.ac.uk/HistTopics/Pi_through_the_ages/

### 9.10 Euler adopts π (1736–1748)
- **Timeline** (Jeff Miller's "Earliest uses of symbols", based on Cajori):
  - 1729: Euler used π for 6.28….
  - 1734: he used *p*.
  - **1736, *Mechanica*:** he used "1 : π" for the ratio.
  - **1737:** he used π for 3.14159… in letters, as again in 1738 and 1739.
  - **1748, *Introductio in analysin infinitorum*:** *"pro quo numero, brevitatis ergo, scribam π"* ("for which number, for the sake of brevity, I shall write π"), where π is the semicircumference of a circle of radius 1.
  - Others: Johann Bernoulli switched from *c* to π by 1740; Nicolaus Bernoulli used π in 1742.
- **Confidence:** [verified]
- **Sources:**
  - https://mathshistory.st-andrews.ac.uk/Miller/mathsym/constants/
  - https://mathshistory.st-andrews.ac.uk/HistTopics/Pi_through_the_ages/

### 9.11 Euler and the Basel problem (1734/35)
- **Result:** 1 + 1/4 + 1/9 + 1/16 + … = **π²/6**.
- **Dates:** Solved in 1734 and read to the St Petersburg Academy on **5 December 1735**. Published as "De summis serierum reciprocarum" in *Commentarii academiae scientiarum Petropolitanae* 7 (1740).
- **Background:** The problem was posed by Pietro Mengoli in 1650 and named after Basel, the home town of Euler and the Bernoullis. Euler's first argument, which treats sin x as an "infinite polynomial", was not rigorous; he gave a sounder proof c. 1741.
- **Also:** π⁴/90 = Σ1/n⁴. Euler reportedly computed 20 digits of π in an hour (1755) using π/4 = 5 arctan(1/7) + 2 arctan(3/79) [single source: Gourdon & Sebah].
- **Confidence:** [verified] for the Basel dates.
- **Sources:**
  - https://arxiv.org/abs/math/0506415 (translation of E41, with the presentation date)
  - https://www.davidhbailey.com/dhbpapers/pi-quest.pdf

### 9.12 Thomas Fantet de Lagny (1719): 127 decimals computed, 112 correct
- **Method:** Sharp's arctan(1/√3) series.
- **Confidence:** [verified] for 127/112 (Bailey et al.; Gourdon & Sebah). MacTutor's biography says "120 places", which is inconsistent.
- **Source:**
  - https://gauss.dartmouth.edu/~m56s13/Gourdan2010notes_computing_pi_through_ages.pdf

### 9.13 Japanese *wasan*: Takebe Katahiro (1722) and Matsunaga (1739) [added]
- **Takebe Katahiro:**
  - *Tetsujutsu sankei* (1722) gives **40 correct decimals** (MacTutor; Bailey says 41).
  - He doubled the sides of inscribed polygons, starting from a square, and accelerated convergence by successively removing powers of the error. MacTutor says this is "essentially equivalent to the Romberg algorithm".
- **Matsunaga Yoshisuke (1739):** 49–50 decimals (Gourdon; Bailey).
- **Confidence:** [verified] for the approximate digit counts; the exact counts differ by 1.
- **Sources:**
  - https://mathshistory.st-andrews.ac.uk/Biographies/Takebe/
  - https://www.davidhbailey.com/dhbpapers/pi-quest.pdf

### 9.14 Buffon's needle (presented 1733, published 1777)
- **Problem:**
  - Drop a needle of length l on a floor ruled with parallel lines a distance d apart, with l ≤ d.
  - The probability that it crosses a line is **2l/(πd)**.
  - So π can be "estimated" by throwing needles. This is the first geometric-probability problem of its kind.
- **Dates:**
  - Stated in **1733**, in a memoir to the Académie royale des sciences, which also discussed the game of *franc-carreau*.
  - Solved in print in **1777**, in *Essai d'arithmétique morale*, in the *Supplément à l'Histoire naturelle*, vol. 4.
  - MacTutor: Buffon threw sticks over his shoulder onto a tiled floor.
- **Anecdote (with caution):** **Mario Lazzarini (1901)** claimed 3,408 throws and 1,808 crossings, giving **355/113**. Lee Badger (*Mathematics Magazine* 67, 1994) showed this was almost certainly engineered to hit the known answer. [commonly stated but disputed as an honest experiment]
- **Confidence:** [verified] for the dates and the formula.
- **Sources:**
  - https://mathshistory.st-andrews.ac.uk/Biographies/Buffon/
  - https://dornsife.usc.edu/sergey-lototsky/wp-content/uploads/sites/211/2023/06/BuffonNeedle.pdf

### 9.15 Johann Heinrich Lambert: π is irrational (read 1767, printed 1768)
- **Method:**
  - He used a continued fraction for the tangent: tan x = x/(1 − x²/(3 − x²/(5 − …))).
  - He showed that if x is a non-zero rational, tan x is irrational.
  - Since tan(π/4) = 1 is rational, π/4 cannot be rational, so π is irrational.
  - He also conjectured that π and e are transcendental.
- **Dates:** The memoir "Mémoire sur quelques propriétés remarquables des quantités transcendantes circulaires et logarithmiques" was **read in 1767**. It was printed in the Berlin Academy's *Histoire* for the year 1761, which carries the volume date "Année 1761" but was printed "Berlin 1768". The widely quoted "1761" is the **volume year**; Rudio (1892) already warned of the error.
- **Confidence:** [verified]
- **Sources:**
  - https://publikationen.badw.de/de/003895871/003895871.pdf
  - https://mathshistory.st-andrews.ac.uk/Biographies/Lambert/

### 9.16 Adrien-Marie Legendre (1794): π² is irrational
- **Where:** *Éléments de géométrie* (1794), in a note. Bailey et al. and Gourdon & Sebah give 1794.
- **Confidence:** [verified]
- **Source:**
  - https://gauss.dartmouth.edu/~m56s13/Gourdan2010notes_computing_pi_through_ages.pdf

### 9.17 Jurij Vega (1789, 1794)
- **What:** Vega used two Machin-type formulas, each checking the other: π/4 = 5 arctan(1/7) + 2 arctan(3/79) and π/4 = 2 arctan(1/3) + arctan(1/7).
  - Gourdon & Sebah: in 1789 he computed 143 decimals (126 correct); in 1794 he computed 140 (136 correct), in *Thesaurus logarithmorum completus*.
  - MacTutor says "140 places in a paper published in 1789" [the counts differ between sources].
  - MacTutor: the record stood for over 50 years.
- **Anecdote:** His body was found in the Danube near Vienna on 26 September 1802. MacTutor calls the popular story that a miller murdered him over a horse without factual basis.
- **Confidence:** [verified] that he set records in 1789 and 1794. The digit counts are [commonly stated but disputed].
- **Source:**
  - https://mathshistory.st-andrews.ac.uk/Biographies/Vega/

### 9.18 Zacharias Dase (1824–1861): 200 decimals in about two months, 1844
- **Method:** Dase was a famous **mental calculator**, urged on by L. K. Schulz von Strassnitzky. He used Strassnitzky's formula, **π/4 = arctan(1/2) + arctan(1/5) + arctan(1/8)**, and worked on paper over about two months.
  - The result appeared in *Crelle's Journal* 27 (1844), p. 198, and was correct.
- **Feats** (MacTutor):
  - He multiplied 79,532,853 × 93,758,479 in his head in 54 seconds.
  - Two 20-digit numbers took 6 minutes; two 100-digit numbers took about 8¾ hours (my reading of MacTutor's figure; check before printing).
  - Gauss endorsed his later factor tables for 7 to 10 million.
- **Confidence:** [verified]
- **Source:**
  - https://mathshistory.st-andrews.ac.uk/Biographies/Dase/

### 9.19 William Rutherford (1841, 1853) and Thomas Clausen (1847)
- **Rutherford:** In 1841 (*Phil. Trans.* 131) he computed 208 decimals, of which 152 were correct. In 1853 he reached 440.
- **Clausen:** 248 decimals in 1847.
- **Confidence:** [verified] (Bailey; Gourdon; MacTutor's Shanks page).
- **Source:**
  - https://gauss.dartmouth.edu/~m56s13/Gourdan2010notes_computing_pi_through_ages.pdf

### 9.20 William Shanks (1812–1882): 607 (1853) and 707 (1873) decimals, correct only to 527
- **Person / place:**
  - Born 25 January 1812 at Corsenside, Northumberland. From 1847 he ran a small **boarding school at Houghton-le-Spring**, County Durham. He died there on 13 June 1882.
  - As a boy he had been taught by William Rutherford.
- **Timeline:**
  1. **Early 1853:** Shanks and Rutherford reach 530 decimals; 440 were confirmed by Rutherford.
  2. **Spring 1853:** He extended this to **607 decimals** in a privately printed book, *Contributions to Mathematics, Comprising Chiefly the Rectification of the Circle to 607 Places of Decimals* (London, 1853).
  3. **1873:** He extended the calculation to **707 decimals** (*Proc. Roy. Soc.* 21 (1873) 315–319).
  - He used **Machin's formula**.
- **The error:**
  - His arctan(1/5) value goes wrong at the **530th decimal**, made in March–April 1853. It was probably a copying slip: he omitted a 0 in term 248, a repeating decimal he copied rather than computed.
  - Because arctan(1/5) is multiplied by 16, the error shows in π from the **528th decimal**.
  - There are further errors, including one in arctan(1/239) from the 592nd place and another near term 72.
  - The 1873 digits were built on the flawed 1853 work (Brian Hayes, *American Scientist*, Sept–Oct 2014).
- **Discovery:** **D. F. Ferguson** compared his own desk-calculator computation, using Loney's formula π/4 = 3 arctan(1/4) + arctan(1/20) + arctan(1/1985).
  - MacTutor's Shanks page says the error was found in 1944; MacTutor's π history says 1945.
  - Published as "Evaluation of π. Are Shanks' figures correct?", *Mathematical Gazette* 30 (May 1946), pp. 89–90.
  - So the error was found about **92 years** after it was made, and 71 years after the 707-digit publication.
- **De Morgan:** Augustus De Morgan noticed a suspicious **shortage of 7s** among Shanks's later digits, in *A Budget of Paradoxes* (1872). Later computations show no real shortage (MacTutor).
- **Quotes:**
  - Shanks's preface (1853): "He was anxious to fill up scanty intervals of leisure with the achievement of something original…". It also says the work "would add little or nothing to his fame as a Mathematician, though it might as a Computer" (quoted by Hayes 2014).
  - De Morgan on Shanks: "the power to calculate, and… the courage to face the labour" (quoted by Hayes 2014).
- **Artefact:** The 1853 book and the *Proc. R. Soc.* paper survive. A claim that Shanks's (wrong) digits were painted in a frieze in the "π room" at the Palais de la Découverte, Paris, and later corrected is widely repeated [unverified; I did not confirm].
- **Confidence:** [verified]
- **Sources:**
  - https://www.americanscientist.org/article/pencil-paper-and-pi (PDF: https://www.americanscientist.org/sites/americanscientist.org/files/20148513205110590-2014-09CompSciHayes.pdf)
  - https://mathshistory.st-andrews.ac.uk/Biographies/Shanks/
  - https://gauss.dartmouth.edu/~m56s13/Gourdan2010notes_computing_pi_through_ages.pdf

### 9.21 Charles Hermite (1873): e is transcendental
- **What:** Hermite proved e is transcendental in 1873. Lindemann then discussed the methods with him in Paris. MacTutor: "Hermite did most of the hard work but missed the final step" for π.
- **Confidence:** [verified]
- **Source:**
  - https://mathshistory.st-andrews.ac.uk/Biographies/Lindemann/

### 9.22 Ferdinand von Lindemann (1882): π is transcendental, so the circle cannot be squared
- **Proof idea:**
  - If π were algebraic, so would iπ be. Then by the Lindemann (later Lindemann–Weierstrass) theorem, e^{iπ} would be transcendental.
  - But e^{iπ} = −1, which is algebraic, a contradiction.
  - Since every ruler-and-compass length is algebraic, **squaring the circle is impossible**.
- **Publication:**
  - A short version was presented to the Berlin Academy at Hermite's urging; the talk was on 22 June 1882, with offprints 8 days later. MacTutor gives its title as "Über die Ludolph'sche Zahl" [title not independently confirmed].
  - The full paper is "**Ueber die Zahl π**", *Mathematische Annalen* **20** (1882), 213–225.
- **Note:** MacTutor's "Squaring the circle" page wrongly dates this to 1880; the biography says 1882.
- **Person:** He was at Freiburg in 1882, then Königsberg (1883), where **David Hilbert** was his doctoral student, then Munich (1893).
- **Confidence:** [verified]
- **Sources:**
  - https://eudml.org/doc/157031
  - https://mathshistory.st-andrews.ac.uk/Biographies/Lindemann/
  - https://epub.ub.uni-muenchen.de/4629/1/4629.pdf

---

## 10. Squaring the circle: the long saga

### 10.1 Anaxagoras in prison (5th century BCE)
- **Source:** Plutarch (1st century CE), *On Exile*: "Anaxagoras, indeed, wrote on the squaring of the circle while in prison." He is the first person on record to attempt it (MacTutor).
- **Confidence:** [verified] as Plutarch's report, written about 500 years later.
- **Source:**
  - https://mathshistory.st-andrews.ac.uk/HistTopics/Squaring_the_circle/

### 10.2 Aristophanes, *The Birds* (414 BCE)
- **What:** The astronomer **Meton** appears as a pompous surveyor: "Well I now apply the straight rod — so — thus squaring the circle: and there you are." This is MacTutor's rendering; translations vary. It shows that "circle-squarer" was already a joke in Athens.
- **Confidence:** [verified]
- **Source:**
  - https://mathshistory.st-andrews.ac.uk/HistTopics/Squaring_the_circle/

### 10.3 Hobbes versus Wallis (1655–1679)
- **What:**
  - Thomas Hobbes's *De Corpore* (1655) included a claimed squaring of the circle.
  - Wallis demolished it within about two months in *Elenchus geometriae Hobbianae* (1655).
  - A pamphlet war followed for over 20 years, until Hobbes's death in 1679. It mixed mathematics with religion and politics: Wallis was a Presbyterian attacking Hobbes's philosophy.
- **Quote:** Wallis on Hobbes: "If he is mad, he is not likely to be convinced by reason" (MacTutor).
- **Standard account:** Douglas Jesseph, *Squaring the Circle: The War between Hobbes and Wallis* (Chicago, 1999).
- **Confidence:** [verified]
- **Sources:**
  - https://mathshistory.st-andrews.ac.uk/Biographies/Wallis/
  - https://press.uchicago.edu/ucp/books/book/chicago/S/bo3640378.html

### 10.4 Paris Académie des sciences refuses circle-squaring submissions (1775)
- **What:** In 1775 the Académie royale des sciences resolved to stop examining papers claiming to square the circle.
  - The decision is explained in the Académie's *Histoire* for 1775 (printed 1778), pp. 61ff.
  - D'Alembert led the hard line (Marie Jacob, *Revue d'histoire des mathématiques* 11 (2005)).
  - The resolution is often said to have covered cube duplication, angle trisection and perpetual motion too [unverified in my sources].
  - MacTutor says the Royal Society later took a similar line. De Morgan called the decision the "official blow to circle-squarers".
- **Confidence:** [verified] for the 1775 decision.
- **Sources:**
  - https://www.numdam.org/item/10.24033/rhm.26.pdf
  - https://mathshistory.st-andrews.ac.uk/HistTopics/Squaring_the_circle/

### 10.5 De Morgan's *A Budget of Paradoxes* (1872, posthumous)
- **What:** A catalogue of cranks. De Morgan proposed St Vitus as patron saint of circle-squarers and named their condition *morbus cyclometricus*. He described James Smith, a Liverpool merchant who insisted π = 25/8 (MacTutor).
- **Confidence:** [verified]
- **Source:**
  - https://mathshistory.st-andrews.ac.uk/HistTopics/Squaring_the_circle/

### 10.6 The Indiana Pi Bill: House Bill No. 246, 1897
- **People:**
  - Author: **Dr Edwin J. Goodwin**, MD, of Solitude, Posey County, Indiana. Some sources give Edward Johnston Goodwin, c. 1825–1902.
  - Sponsor: Representative **Taylor I. Record** of Posey County.
  - Goodwin's "solutions" had been printed in the *American Mathematical Monthly* (1894) "published by request of the author", in its Queries section, with no review.
- **The bill:**
  - It is titled "A Bill for an act introducing a new mathematical truth…".
  - It offered the state free use of Goodwin's copyrighted discovery in school textbooks, while others would pay royalties.
  - Key line: "…disclosing the fourth important fact, that the ratio of the diameter and circumference is as **five-fourths to four**". That is π = 4 ÷ 5/4 = **16/5 = 3.2**.
- **Other implied values:**
  - Its area rule gives a circle area of π/4 times the true value, which some read as π = 4.
  - Its model circle has diameter 10 and circumference 32 (π = 3.2), and gives a 90° chord of 7 against the true 7.071.
  - David Singmaster (*Mathematical Intelligencer* 7 (1985) 69–72) counted **seven** different values of π implied in Goodwin's work. The bill never uses the word "pi".
- **Legislative history** (Edington 1935, from the House and Senate Journals):
  1. **18 January 1897:** Introduced, and referred to the **Committee on Canals**, also called the "Committee on Swamp Lands".
  2. Re-referred to the **Committee on Education**, which reported favourably on 2 and 4 February.
  3. **5 February 1897:** Second reading. The rules were suspended by 72 to 0, then the bill passed its third reading **67 to 0**. Newspapers reported it on 6 February, which is why many sources say 6 February.
  4. **10–11 February:** Sent to the Senate and referred to the **Committee on Temperance**, which reported favourably on 12 February.
  5. **12 February 1897:** An amendment to strike the enacting clause was lost. Then **Senator Hubbell moved to postpone indefinitely, which carried**. It was never formally defeated, simply shelved.
- **Professor C. A. Waldo** (Clarence Abiathar Waldo, Purdue) was at the State House to secure the Indiana Academy of Science's appropriation.
  - His own account (*Proceedings of the Indiana Academy of Science* 1916, pp. 445–446) was written from memory 20 years later and misdates the bill to 1899.
  - In it he says he was offered an introduction to "the learned doctor" and "declined the courtesy with thanks remarking that he was acquainted with as many crazy people as he cared to know". He adds that "that evening the senators were properly coached".
- **Newspaper:** *Indianapolis Journal*, 13 February 1897: Senator Hubbell said "consideration of such a proposition was not dignified or worthy of the Senate"; the Senate "made bad puns about it, ridiculed it and laughed over it".
- **Artefact:** Edington says the bill, in handwritten and typewritten copies, is "on file in the Indiana State Library". The Indiana Archives (IARA) blog shows images of the bill and its file cover; the blog misnumbers it "264".
- **Confidence:** [verified]
- **Sources:**
  - https://journals.indianapolis.iu.edu/index.php/ias/article/download/4753/4589/10591 (Edington, "House Bill No. 246, Indiana State Legislature, 1897", *Proc. Indiana Acad. Sci.* 1935)
  - https://www.in.gov/iara/from-the-vault-blog/vault-pi-bill/
  - https://www.purdue.edu/newsroom/releases/2014/Q1/purdue-professor-protected-pi-from-half-baked-bill-in-1897.html

---

## 11. Ramanujan

### 11.1 "Modular equations and approximations to π" (1914)
- **Publication:** Srinivasa Ramanujan, *Quarterly Journal of Pure and Applied Mathematics* **45** (1914), 350–372.
- **Contents:**
  - **17 series for 1/π**, given without full proofs.
  - The most famous:
    **1/π = (2√2/9801) Σₖ (4k)! (1103 + 26390k) / ((k!)⁴ 396⁴ᵏ)**
  - Each term adds about **8 correct digits**. The first term alone gives 1103·2√2/9801, so π ≈ 3.14159273, close to 7 decimals.
- **Proofs:** Jonathan and Peter Borwein gave the first complete rigorous proofs of all 17 series, published in 1987 (*Pi and the AGM*).
- **Ramanujan's approximations:**
  - In the same circle of work (1913–14) he gave a ruler-and-compass construction equivalent to 355/113.
  - Another construction is equivalent to **(9² + 19²/22)^¼ = 3.14159265258…**, which is 8 correct decimals, an error of −1.0 × 10⁻⁹ (MacTutor, "Squaring the circle").
- **Confidence:** [verified]
- **Sources:**
  - https://bhavana.org.in/ramanujan-pi/
  - https://www.davidhbailey.com/dhbpapers/pi-quest.pdf
  - https://mathshistory.st-andrews.ac.uk/HistTopics/Squaring_the_circle/

### 11.2 Bill Gosper, 1985: 17 million digits using Ramanujan's series
- **What:** In October–November 1985 Gosper computed **17,526,200 digits**. Some sources say 17,526,100. He used the 1103 series on a **Symbolics 3670** Lisp machine and also computed over 17 million terms of π's simple continued fraction.
- **Twist:** At the time it was not proved that the 1103 series sums **exactly** to 1/π. Gosper checked his digits against Kanada's earlier 10 million, so the computation itself served as strong evidence (Bhavana; Borwein accounts).
- **Confidence:** [verified] for the digit count and machine (Bailey; Gourdon). The "no proof yet" point is [verified] in substance from two accounts.
- **Sources:**
  - https://gauss.dartmouth.edu/~m56s13/Gourdan2010notes_computing_pi_through_ages.pdf
  - https://bhavana.org.in/ramanujan-pi/

---

## 12. The computer era: records table

**Notes on dates.** "Done" means the month the computation was completed. Times are wall-clock. Sources: Shanks & Wrench (1962) for 1949–1959; Gourdon & Sebah and Bailey et al. for 1946–2009; Numberworld (Alexander Yee's y-cruncher site) for 2010–2025; Guinness where certified.

| Done | Who | Decimal digits | Machine / method | Time | Confidence |
|---|---|---|---|---|---|
| Jul 1946 | D. F. Ferguson | 620 | By hand / desk calculator; Loney's arctan formula. The last "hand" record. | – | [verified] |
| Jan 1947 | D. F. Ferguson | 710 | Desk calculator | – | [verified] |
| Sep 1947 | Ferguson & J. W. Wrench Jr | 808 | Desk calculator; Machin | – | [verified] |
| Jun 1949 | Smith & Wrench | 1,120 | Desk calculator | – | [verified] |
| Sep 1949 | G. W. Reitwiesner et al. | 2,037 | **ENIAC** (Ballistic Research Laboratory, Aberdeen MD); Machin's formula | **≈ 70 hours** over the Labor Day weekend 1949, with intermediate results punched out and read back on cards | [verified] |
| Nov 1954 | S. C. Nicholson & J. Jeenel | 3,089 (the paper's figure; tables say 3,092/3,093) | **NORC** (IBM Naval Ordnance Research Calculator, Watson Lab) | **13 minutes** | [verified] |
| 1957/58 | G. E. Felton (UK) | 10,021 computed, 7,480 correct | **Ferranti Pegasus**; Klingenstierna and Gauss formulas | 33 hours | [verified] (Shanks & Wrench footnote) |
| Jan 1958 | F. Genuys (Paris) | 10,000 | IBM 704; Machin | 100 minutes | [verified] |
| Jul 1959 | J. Guilloud (CEA Paris) | 16,167 | IBM 704 | 4.3 hours | [verified] |
| 29 Jul 1961 | Daniel Shanks & John W. Wrench Jr | 100,265 | **IBM 7090** (IBM Data Processing Center, New York); Størmer's formula, checked with Gauss's formula | **8 h 43 min** (check: 4 h 22 min) | [verified] (their paper) |
| Feb 1966 | Guilloud & Filliatre | 250,000 | IBM 7030 "Stretch" | – | [verified] |
| Feb 1967 | Guilloud & Dichampt | 500,000 | CDC 6600 | – | [verified] |
| May 1973 | **Jean Guilloud & Martine Bouyer** | **1,001,250** | **CDC 7600**; Machin-type arctan | ≈ 23.3 hours [commonly stated] | [verified] (digits) |
| 1981–1983 | Y. Kanada and colleagues (Tokyo) | 2 million rising to 16.7 million | FACOM M-200, Hitachi M-280H; Gauss–Legendre AGM from 1982 | – | [verified] |
| Oct–Nov 1985 | Bill Gosper | 17,526,200 | Symbolics 3670; Ramanujan series | – | [verified] |
| Jan 1986 | David H. Bailey (NASA Ames) | 29,360,111 | **Cray-2**; Borwein quartic and quadratic | – | [verified] |
| 1986–1988 | Kanada & Tamura | 33.5 million, 67 million, 134 million, then 201,326,551 | Hitachi S-810/20, NEC SX-2, Hitachi S-820/80 | – | [verified] |
| May–Aug 1989 | David & Gregory Chudnovsky | 480 million, 525 million, then **1,011,196,691** (the first billion, Aug 1989) | Cray-2 and IBM 3090; Chudnovsky series | – | [verified] |
| Nov 1989 | Kanada & Tamura | 1,073,741,799 | Hitachi S-820/80 | – | [verified] |
| Aug 1991 | Chudnovskys | 2,260,000,000 (Preston's later book: 2,260,321,336) | **m zero**, home-built in Gregory's Manhattan apartment | – | [verified] |
| May 1994 | Chudnovskys | 4,044,000,000 | m zero | – | [verified] |
| Jun–Oct 1995 | Takahashi & Kanada | 3.22 billion, 4.29 billion, then 6.44 billion | Hitachi S-3800/480 | – | [verified] |
| 1997 | Kanada & Takahashi | 17.2 billion, then 51.5 billion | Hitachi SR2201 | – | [verified] |
| Apr / Sep 1999 | Kanada & Takahashi | 68.7 billion, then **206,158,430,000** | Hitachi SR8000 | – | [verified] |
| Dec 2002 | Kanada, Ushiro, Kuroda et al. | **1,241,100,000,000** | Hitachi SR8000/MP (64 of 144 nodes), University of Tokyo; two Machin-type arctan formulas (Gourdon & Sebah); Hitachi's release also credits a new divide-and-conquer method | ≈ 600 hours (Science News ≈ 602 h; some reports ≈ 400 h for a different run) | [verified] (digits) |
| Aug 2009 | Daisuke Takahashi et al. | 2,576,980,370,000 | T2K Tsukuba supercomputer; Gauss–Legendre | – | [verified] |
| 31 Dec 2009 | **Fabrice Bellard** | **2,699,999,990,000** | **One desktop PC**: Core i7 at 2.93 GHz, 6 GiB RAM, five 1.5 TB discs; Chudnovsky series by binary splitting | **131 days**: 103 days computing, 13 verifying, 12 converting to base 10, 3 verifying the conversion | [verified] |
| 2 Aug 2010 | **Shigeru Kondo & Alexander Yee** | 5,000,000,000,000 | 2 × Xeon X5680, 96 GB; **y-cruncher**; Chudnovsky | 90 days | [verified] |
| 16 Oct 2011 | Shigeru Kondo | 10,000,000,000,050 | 2 × Xeon X5680, 96 GB, 24 × 2 TB | 371 days | [verified] |
| 28 Dec 2013 | Shigeru Kondo | 12,100,000,000,050 | 2 × Xeon E5-2690, 128 GB | 94 days | [verified] |
| Oct 2014 | Sandon Van Ness ("houkouonchi") | 13,300,000,000,000 | 2 × Xeon E5-4650L, 192 GB | 208 days | [verified] |
| 11 Nov 2016 | Peter Trueb | 22,459,157,718,361 (π^e × 10¹²) | 4 × Xeon E7-8890 v3 | 105 days | [verified] |
| 21 Jan 2019 (announced 14 Mar 2019) | **Emma Haruka Iwao** (Google) | **31,415,926,535,897** | **Google Cloud**; 25 virtual machines reported | 121 days | [verified] |
| 29 Jan 2020 | Timothy Mullican (USA) | 50,000,000,000,000 | 4 × Xeon E7-4880 v2, 315 GB, 48 hard drives | 303 days | [verified] |
| 14 Aug 2021 | UAS Grisons / FH Graubünden (Switzerland) | 62,831,853,071,796 (2π × 10¹³) | AMD Epyc 7542, 1 TB RAM | 108 days | [verified] |
| 21 Mar 2022 (announced 8 Jun 2022) | **Emma Haruka Iwao** (Google Cloud) | **100,000,000,000,000** | n2-highmem-128 (128 vCPU, 864 GB) plus 32 storage nodes; y-cruncher v0.7.8 | 157 days 23 h 31 min | [verified] |
| 27 Feb 2024 (announced 14 Mar 2024) | StorageReview (Jordan Ranous, Kevin O'Brien, Brian Beeler) | 105,000,000,000,000 | 2 × AMD Epyc 9754, 1.5 TB, 960 TB storage | 75 days | [verified] |
| 20 May 2024 (announced 28 Jun 2024) | StorageReview | 202,112,290,000,000 | 2 × Xeon Platinum 8592+, 1 TB, 1.6 PB | 104 days | [verified] |
| **2 Apr 2025** (announced 16 May 2025) | **Linus Media Group (Jake Tivy) & KIOXIA** | **300,000,000,000,000** | 2 × AMD Epyc 9684X, 3 TB RAM, about 2.2 PB KIOXIA storage | 225 days | **[verified]**; **Guinness-certified** |
| **18/19 Nov 2025** (announced 11 Dec 2025) | **StorageReview** (Kevin O'Brien, Divyansh Jain, Brian Beeler) with Micron, Dell and AMD | **314,000,000,000,000** | **One** Dell PowerEdge R7725: 2 × AMD Epyc 9965 (192-core), 1.5 TB RAM, 40 × 61.44 TB Micron 6550 ION SSDs | **110 days**, run as one uninterrupted job; verification 4.37 h | **[verified]**; **Guinness-certified** (record dated 18 Nov 2025) |

**2026 status (checked 12 December 2026):**
- Numberworld's records page still lists 314 trillion as the π record. y-cruncher news for 2026 lists only other constants: log 10 (January 2026), Γ(1/5) (July 2026) and log 2 (October 2026).
- Guinness's news story of 1 June 2026 confirms the 314-trillion title. Its headline says "340 trillionth digit", an error; the body says 314 trillion.
- **I found no newer π record in 2026.**
- Guinness also states that this run was the first in which every possible 13-digit string was found to occur [single source; not independently checked].

**ENIAC detail** (Wittenberg University account, quoting Reitwiesner, *MTAC* 4 (1950) 11–15):
- "Early in June, 1949, Professor John von Neumann expressed an interest in the possibility that the ENIAC might sometime be employed to determine the value of π and e to many decimal places…"
- Nicholas Metropolis took up the project in July 1949 and gave programming suggestions. George Reitwiesner did the work over the Labor Day weekend.
- A companion paper (Metropolis, Reitwiesner & von Neumann, *MTAC* 1950) tested the digits statistically. It found no significant departure from randomness for π, but found departures for e.

**Chudnovsky detail** (Richard Preston, "The Mountains of Pi", *The New Yorker*, 2 March 1992):
- Gregory Chudnovsky built a supercomputer, **m zero**, from mail-order parts in his Manhattan apartment.
- About **$70,000** was spent on parts, against more than $30 million for a Cray Y-MP C90. It drew about 2,000 watts and heated the room to about 100 °F in summer.
- The brothers grew up in Kiev and left the USSR in 1977. Gregory has severe myasthenia gravis.
- They had earlier paid **$750 an hour** for Cray time.

**Sources for section 12:**
- https://www.ed-thelen.org/Shanks-Wrench-Pi.pdf (Shanks & Wrench, *Math. Comp.* 16 (1962) 76–99)
- https://www.wittenberg.edu/news/2013/03-14-pi
- https://www.ams.org/journals/mcom/1950-04-029/S0025-5718-1950-0037597-6
- https://www.ams.org/mcom/1955-09-052/S0025-5718-1955-0075672-5/
- https://gauss.dartmouth.edu/~m56s13/Gourdan2010notes_computing_pi_through_ages.pdf
- https://www.davidhbailey.com/dhbpapers/pi-quest.pdf
- https://bellard.org/pi/pi2700e9/ and https://bellard.org/pi/pi2700e9/pipcrecord.pdf
- https://www.numberworld.org/y-cruncher/records.html and https://www.numberworld.org/y-cruncher/
- https://cloud.google.com/blog/products/compute/calculating-31-4-trillion-digits-of-archimedes-constant-on-google-cloud
- https://cloud.google.com/blog/products/compute/calculating-100-trillion-digits-of-pi-on-google-cloud
- https://www.businesswire.com/news/home/20250518801709/en/KIOXIA-and-Linus-Media-Group-Set-World-Record-for-Pi-Calculation
- https://www.storagereview.com/review/storagereview-sets-new-pi-record-314-trillion-digits
- https://www.guinnessworldrecords.com/world-records/66179-most-accurate-value-of-pi
- https://www.guinnessworldrecords.com/news/commercial/2026/6/pi-high-computing-achievement-technology-companies-calculate-pi-to-340-trillionth-digit
- https://www.hitachi.co.jp/New/cnews/2002/1206/index.html and https://www.sciencenews.org/article/trillion-pieces-pi
- https://www2.math.uconn.edu/~glaz/math2720f17/Handouts/Preston_TheMountainsofPi_NYer_2Mar92.pdf

**How many digits are actually needed?** Marc Rayman of NASA JPL: "For JPL's highest accuracy calculations, which are for interplanetary navigation, we use 3.141592653589793", that is 15 decimals.
- Using it for a circle 40 billion miles across (the scale of Voyager 1's distance) gives a circumference error of "about 1.5 centimeters".
- 37 decimals would give the circumference of a circle 46 billion light-years in radius to within the width of a hydrogen atom.
- Source: https://www.jpl.nasa.gov/edu/news/how-many-decimals-of-pi-do-we-really-need/ [verified, single authoritative source]. The page shows "originally published 24 October 2022, updated 4 March 2026"; an earlier 2016 version may exist [unverified].

---

## 13. Algorithm milestones

| Year | Milestone | What it does | Source and confidence |
|---|---|---|---|
| 1706 → 1970s | **Machin-type arctan formulas**, for example Machin, Euler, Gauss π/4 = 12 arctan(1/18) + 8 arctan(1/57) − 5 arctan(1/239), Størmer, Loney | Fast series because the arguments are small. Two different formulas give an independent check, as Shanks & Wrench did in 1961. | Gourdon & Sebah; Shanks & Wrench [verified] |
| 1965 onward | **FFT-based multiplication** | Bailey et al.: "in 1965 it was found that the newly-discovered fast Fourier transform (FFT) could be used to perform high-precision multiplications much more rapidly". Schönhage–Strassen and later variants followed. | Bailey et al. 1997 [verified]; the Schönhage–Strassen date (1971) is [commonly stated] |
| **1976** | **Salamin–Brent (Gauss–Legendre / AGM) algorithm** | Found independently by **Eugene Salamin** (*Math. Comp.* 30 (1976) 565–570) and **Richard Brent** (*J. ACM* 23 (1976) 242–251), building on Gauss's arithmetic–geometric mean and Legendre's relation. **Correct digits roughly double with each iteration** (quadratic convergence). Used by Kanada from 1982. | Bailey et al.; Gourdon & Sebah [verified] |
| **1984–87** | **Borwein algorithms** (Jonathan & Peter Borwein): quadratic, cubic and **quartic**. The quartic version **roughly quadruples the digits per step**. | Used by Bailey (1986, Cray-2) and Kanada. *Pi and the AGM* (1987). | Bailey et al.; Gourdon [verified]. The exact year of the quartic, often given as 1985, is [commonly stated] |
| 1914 / **1988** | **Ramanujan → Chudnovsky series** | The Chudnovsky series is 1/π = 12 Σ (−1)ᵏ (6k)! (13591409 + 545140134k) / ((3k)! (k!)³ 640320^(3k+3/2)). It gives about **14 digits per term**. Published in *Ramanujan Revisited* (Academic Press, 1988), pp. 375–396, and *PNAS* 86 (1989) 8178–8182. Evaluated with "binary splitting", it underlies every record since 2009, including Bellard's and all y-cruncher records. | Bailey et al.; Gourdon; Bellard [verified] |
| **1995** (published 1997) | **BBP formula (Bailey–Borwein–Plouffe)** | π = Σ 16⁻ᵏ (4/(8k+1) − 2/(8k+4) − 1/(8k+5) − 1/(8k+6)). It lets you compute the **n-th hexadecimal (or binary) digit without computing the earlier ones**, using only ordinary-precision arithmetic. It was **found by Simon Plouffe using a computer search with the PSLQ integer-relation algorithm** (Ferguson–Bailey), not by reasoning; a proof came afterwards. Paper: *Math. Comp.* 66 (1997) 903–913. Plouffe later publicly complained he received too little credit [commonly stated; from his own Usenet posts]. Modern records use BBP to **verify** the final hex digits. | Bailey compendium; Bailey et al. [verified] |
| 1779 (recognised 2023) | **Euler had BBP-type formulas** | Nick Craig-Wood (*Euleriana* 3 (2023)) showed Euler published two formulas in 1779 with the digit-extraction property, though "neither Euler nor anyone else until 1997 recognized" it. | Bailey's compendium (2023) [single source, authoritative] |
| **1995** | **Rabinowitz–Wagon spigot algorithm** | *Amer. Math. Monthly* 102 (1995) 195–203. Produces decimal digits of π one at a time using only small-integer arithmetic, from a mixed-radix form of π = 2 + 1/3(2 + 2/5(2 + 3/7(2 + …))). It coined the term "spigot". The number of digits must be fixed in advance, and the last few digits can be wrong (Gibbons 2006). | [verified] |
| **1997** | **Bellard's formula** | A BBP-type formula about **43% faster** than BBP for computing the n-th binary digit (Bellard's page, dated 20 January 1997). | [single source: Bellard] |
| 2009 → | **y-cruncher** (Alexander J. Yee) | Multithreaded software using the Chudnovsky series with binary splitting and disc-based ("swap") arithmetic. Every π record since August 2010 has used it. It is verified by a BBP spot-check of hex digits. Development is currently "on hiatus" (Numberworld, 2026), with maintenance only; the latest release is v0.8.7 (November 2025). | Numberworld [verified] |

**Sources:**
- https://www.davidhbailey.com/dhbpapers/pi-quest.pdf
- https://www.davidhbailey.com/dhbpapers/bbp-formulas.pdf
- https://www.cs.ox.ac.uk/jeremy.gibbons/publications/spigot.pdf
- https://bellard.org/pi/pi_bin/pi_bin.html
- https://www.numberworld.org/y-cruncher/

---

## 14. Notation and names

- **Symbol timeline:**
  - Oughtred, π/δ (1647).
  - David Gregory, π/ρ (1697).
  - **William Jones, π alone for 3.14159… (1706, pp. 243 and 263).**
  - Euler: 1736 *Mechanica*, then letters from 1737, then **1748 *Introductio***, which popularised it.
  - The Bernoullis by 1740–42.
  - Some disagreement over whether π should mean 3.14… or 6.28… persisted until at least 1761 (MoMath/Wolfram).
  - [verified] See 9.8–9.10.
- **Names:**
  - **German:** *Kreiszahl*, *Ludolphsche Zahl* / *ludolfsche Zahl*, after Ludolph van Ceulen (Duden; Spektrum Lexikon). Also *Archimedes-Konstante* (Spektrum).
  - **English:** "Archimedes' constant" is used, for example in Google's 2019 blog title "31.4 trillion digits of Archimedes' constant". Preston (1992) writes "the Ludolphian number".
  - **Chinese:** 圆周率 *yuánzhōulǜ*, "circle-circumference ratio".
  - **Japanese:** 円周率 *enshūritsu*.
  - These two are the standard terms [verified as standard usage; no specific source cited].
  - Zu Chongzhi's fractions: 約率 *yuelü* (22/7) and 密率 *milü* (355/113).
- **Pi Day:**
  - First celebrated on **14 March 1988** by physicist **Larry Shaw** at the Exploratorium, San Francisco, with pie at 1:59 pm.
  - US House Resolution 224 (2009) recognised "National Pi Day".
  - UNESCO's 40th General Conference (November 2019) proclaimed **14 March the International Day of Mathematics**, first observed in 2020.
  - [verified in substance: Wikipedia and news reports; the House vote date is given as 11 or 12 March 2009]
- **Sources:**
  - https://mathshistory.st-andrews.ac.uk/Miller/mathsym/constants/
  - https://www.duden.de/rechtschreibung/ludolfsche_Zahl
  - https://en.wikipedia.org/wiki/Pi_Day

---

## 15. Myths and disputed claims

| Claim | Verdict | What to say instead | Key source |
|---|---|---|---|
| Archimedes' last words were "Do not disturb my circles" | **[myth]** as a quotation | The earliest version is Valerius Maximus (c. CE 30): "I beg you, don't disturb this" (*noli, obsecro, istum disturbare*). Plutarch gives three different death stories and no such line. | NYU Archimedes pages |
| "The Bible says π = 3" | **[commonly stated but disputed]** | 1 Kings 7:23 describes a basin "ten cubits from brim to brim" with "a line of thirty cubits" round it, a round-number description. The rim was "a hand breadth thick" (7:26). Maimonides (12th century) said the true ratio can only be approximated. | KJV; Tsaban & Garber |
| The qav/qaveh spelling secretly encodes 3.1415 (Vilna Gaon) | **[commonly stated but disputed]**; the ancient-intent claim is effectively **[myth]** | The arithmetic 3 × 111/106 = 3.14151 is real, but the earliest documented statement is M. H. Munk (1962). No evidence links it to the Vilna Gaon or to the biblical authors. | Tsaban & Garber 1998 |
| The Great Pyramid deliberately encodes π (perimeter ÷ height = 2π) | **[commonly stated but disputed]**; best treated as coincidence | The idea starts with John Taylor (1859), promoted by Piazzi Smyth (1864). Egyptian builders set slopes by the *seked*, the run per cubit of rise. A seked of 5 palms 2 fingers (= 22/28 cubit) gives a slope of 28/22 = 14/11 ≈ 4/π, so "π" appears as a by-product of 22/7-type ratios. With the commonly quoted design of 280 cubits high and 440 cubits base, perimeter ÷ height = 1760/280 = 6.2857 (= 2 × 22/7) [the dimensions are commonly stated; not verified here]. | Greenberg, Univ. of Washington |
| Ahmes found 256/81 using an octagon (Problem 48) | **[commonly stated but disputed]** | The papyrus shows a figure and the 64/81 ratio but no reasoning. The octagon of area 63 is a modern reconstruction. | Rhind literature; Wikipedia, Egyptian geometry |
| Āryabhaṭa knew π was irrational | **[commonly stated but disputed]** | He called 3.1416 *āsanna*, "approximate". Reading this as "incommensurable" comes from Nīlakaṇṭha, about 1,000 years later. | MacTutor; Wikipedia, cross-check |
| Madhava's series reached Europe and inspired Gregory and Leibniz | **[commonly stated but disputed]** | Madhava's *priority* is accepted. *Transmission* via Jesuits is unproven, with no documentary trail. | MacTutor, Madhava |
| Madhava found π to 11 decimals | Needs care | His value 2,827,433,388,233/(9 × 10¹¹) is correct to 10 decimals by truncation and gives 11 only when rounded. The exact integer is …231. | arXiv 2405.11144 |
| Zu Chongzhi used a 24,576-gon | **[commonly stated but disputed]** | His method book, the *Zhui Shu*, is lost. The 24,576-gon is a modern guess. | MacTutor |
| 3927/1250 is Liu Hui's | **[commonly stated but disputed]** | Some scholars credit it to Zu Chongzhi. | Wikipedia; MathWorld |
| Zhang Heng's π = 730/232 | **[unverified]** | The DSB gives √10 and 92/29. 730/232 appears to be a modern inference from ratios in his *Lingxian*. | DSB, Liu Hui |
| Euler invented the symbol π | **[myth]** | William Jones, 1706. Euler popularised it (1737; *Introductio*, 1748). | Jones, p. 263; Miller |
| Lambert proved π irrational in 1761 | Date garbled | The memoir was read in 1767 and printed in 1768, in the volume labelled 1761. | BAdW reprint; Rudio |
| Shanks made his famous mistake in 1873 | **[myth]** as stated | The error dates from spring 1853 (the 530th place of arctan(1/5), so the 528th place of π). The 1873 digits inherited it. | Hayes 2014 |
| Newton was "ashamed" of how many digits of π he computed | **Misattributed context** | The passage, in a letter of 24 October 1676, is about **logarithms** computed from the hyperbola. | Newton Project, CUL MS Add. 3977 |
| "Indiana once legislated π = 3.2" | **[myth]** in that form | House Bill 246 (1897) never says "pi". It implies several values, mainly 3.2, and passed the House 67–0, but the Senate postponed it indefinitely. It never became law. | Edington 1935 |
| Ludolph's original tombstone is in Leiden | **[myth]** | The original was lost (c. 1800 / 19th century). The present stone is a reconstruction unveiled on 5 July 2000. | MacTutor; NAW report |
| Lazzarini's 1901 needle experiment gave 355/113 | **[commonly stated but disputed]** as genuine | Badger (1994) shows the numbers were almost certainly engineered. | Badger, *Math. Mag.* 67 |
| π contains every finite string of digits, such as your phone number or birthday | **Unproven** | That would follow if π were *normal*, which nobody has proved. Statistical tests on computed digits look random, as ENIAC's 1950 analysis already reported. Note that Guinness claims every 13-digit string appears in the 314-trillion-digit run [single source]. | Bailey et al.; Reitwiesner |
| "Babylonians used π = 3 1/8" | Half-true | Standard practice was 3 (area = C²/12). 3 1/8 appears in certain coefficient lists (the Susa tablet; 0;4,48). | Muroi 2016 |
| 22/7 *is* π | **[myth]**, still common in schools | 22/7 is Archimedes' *upper bound* (3.142857…), accurate to 2 decimals. | Archimedes, Prop. 3 |
| The Archimedes Palimpsest is owned by the Walters Art Museum | **[myth]** | It is owned by an anonymous private collector and has been on deposit at the Walters since 1999. | archimedespalimpsest.org |

---

## 16. Value of π through time (for the big infographic)

"Correct decimals" means the decimal places that agree with π = 3.14159265358979… when both are truncated. "Error" means approximation minus π.

| Year (approx.) | Who / where | Approximation | Decimal value | Correct decimals | Error |
|---|---|---|---|---|---|
| c. 2000–1600 BCE | Babylonian practice | 3 | 3.0 | 0 | −0.142 |
| c. 1900–1600 BCE (traditions from the 23rd century BCE) | Babylon / Susa (TMS 3) | 25/8 | 3.125 | 1 | −0.0166 |
| c. 1550 BCE (copy of a c. 1850 BCE original) | Egypt, Rhind Papyrus (Ahmes) | 256/81 = (16/9)² | 3.16049… | 1 | +0.0189 |
| c. 800–200 BCE (uncertain) | India, Śulba Sūtras | e.g. 36/(2+√2)², 676/225, 25/8 | 3.088, 3.004, 3.125 | 0–1 | varies |
| c. 950–550 BCE (text) | Bible (molten sea) | 3 (description) | 3.0 | 0 | −0.142 |
| c. 250 BCE | Archimedes | 223/71 < π < 22/7 | 3.14084… – 3.14285… | 2 | ±0.001 |
| c. CE 150 | Ptolemy | 377/120 (3;8,30) | 3.141666… | 3 | +7.4 × 10⁻⁵ |
| c. CE 1–23 | Liu Xin, China | – | 3.1547 | 1 | +0.013 |
| CE 78–139 | Zhang Heng, China | √10 (also 92/29) | 3.16227… | 1 | +0.021 |
| CE 219–257 | Wang Fan, China | 142/45 | 3.1555… | 1 | +0.014 |
| CE 263 | Liu Hui, China | 157/50 (later 3927/1250) | 3.14 (3.1416) | 2 (3) | −0.0016 (+7.3 × 10⁻⁶) |
| c. CE 480 | Zu Chongzhi, China | 355/113; 3.1415926 < π < 3.1415927 | 3.14159292… | 6 (bounds give 7) | +2.7 × 10⁻⁷ |
| CE 499 | Āryabhaṭa, India | 62832/20000 | 3.1416 | 3 | +7.3 × 10⁻⁶ |
| CE 628 | Brahmagupta, India | √10 | 3.16227… | 1 | +0.021 |
| c. CE 820 | al-Khwārizmī, Baghdad | 3 1/7; √10; 62832/20000 | 3.1416 (best) | 3 | +7.3 × 10⁻⁶ |
| 1220 | Fibonacci, Pisa | 864/275 | 3.141818… | 3 | +2.3 × 10⁻⁴ |
| c. 1400 | Mādhava, Kerala | 2827433388233 / 9×10¹¹ | 3.14159265359(22) | 10 | +2.4 × 10⁻¹² |
| 1424 | al-Kāshī, Samarkand | 3×2²⁸-gon | 3.14159265358979325 | 16 | ≈ 1 × 10⁻¹⁷ |
| 1573 | Valentin Otho | 355/113 | 3.14159292… | 6 | +2.7 × 10⁻⁷ |
| 1593 | Viète | 393,216-gon | 3.1415926535–7 | 9 | – |
| 1593 | van Roomen | 251,658,240-gon | – | 15 (16 claimed) | – |
| 1596 | van Ceulen | – | – | 20 | – |
| 1615 / 1621 | van Ceulen (posthumous) | 2⁶²-gon | – | 33 / 35 | – |
| 1621 | Snell | 2³⁰-gon plus refinements | – | 34 | – |
| 1630 | Grienberger | Snell's method | – | 39 | – |
| 1654 | Huygens | 60-gon plus inequalities | 3.1415926533–8 | 9 | – |
| c. 1665–71 | Newton | arcsine / binomial series | – | 15 (16 in some tables) | – |
| 1699 | Sharp | arctan(1/√3) series | – | 71 | – |
| 1706 | Machin | 4 arctan(1/5) − arctan(1/239) | – | 100 | – |
| 1719 | de Lagny | arctan(1/√3) series | – | 112 (127 computed) | – |
| 1722 | Takebe, Japan | polygons plus extrapolation | – | 40 | – |
| 1789 / 1794 | Vega | Machin-type | – | 126 / 136 | – |
| 1844 | Dase | Strassnitzky formula | – | 200 | – |
| 1853 | Rutherford | Machin | – | 440 | – |
| 1853 / 1873 | Shanks | Machin | – | 527 (607 / 707 computed) | – |
| 1897 | Indiana HB 246 (not law) | 16/5 | 3.2 | 0 | +0.058 |
| 1914 | Ramanujan (construction) | (9² + 19²/22)^¼ | 3.14159265258… | 8 | −1.0 × 10⁻⁹ |
| 1946 | Ferguson | Loney's arctan formula, by hand | – | 620 | – |
| 1949 | ENIAC | Machin | – | 2,037 | – |
| 1961 | Shanks & Wrench, IBM 7090 | Størmer | – | 100,265 | – |
| 1973 | Guilloud & Bouyer, CDC 7600 | arctan | – | 1,001,250 | – |
| 1989 | Chudnovskys | Chudnovsky series | – | 1,011,196,691 | – |
| 2002 | Kanada et al. | arctan | – | 1.2411 × 10¹² | – |
| 2009 | Bellard (desktop PC) | Chudnovsky | – | 2.7 × 10¹² | – |
| 2019 | Iwao (Google Cloud) | Chudnovsky / y-cruncher | – | 3.14 × 10¹³ | – |
| 2022 | Iwao (Google Cloud) | Chudnovsky / y-cruncher | – | 1.0 × 10¹⁴ | – |
| 2025 (April) | Linus Media Group & KIOXIA | y-cruncher | – | 3.0 × 10¹⁴ | – |
| **2025 (November)** | **StorageReview** | y-cruncher | – | **3.14 × 10¹⁴ (current record, Dec 2026)** | – |

**Infographic tip:** the number of digits has grown by about 1.4–1.5 orders of magnitude per decade (roughly ×25–30 every ten years), both from ENIAC (1949) to the first billion (1989) and from 1989 to 2025. On a log scale it is nearly a straight line from ENIAC to today. I suggest the designer plot log₁₀(digits) against year. [This is my observation from the table above.]

---

## 17. Quotations about π with verified attributions

Wording is as given in the cited source or translation. Check the translation's licence before printing long extracts.

1. **Archimedes, *Measurement of a Circle*, Prop. 3 (c. 250 BCE):** "The circumference of any circle is greater than three times the diameter and exceeds it by a quantity less than a seventh part of the diameter but greater than ten seventy-first parts." (Translation in Villarino & Várilly, arXiv 2412.10880.)
2. **Aristophanes, *The Birds* (414 BCE), Meton speaking:** "Well I now apply the straight rod — so — thus squaring the circle: and there you are." (As given by MacTutor, "Squaring the circle"; translations vary.)
3. **Plutarch, *On Exile* (1st–2nd century CE):** "Anaxagoras, indeed, wrote on the squaring of the circle while in prison." (MacTutor.)
4. **Cicero, *Tusculan Disputations* V.64–66 (written 45 BCE, recalling 75 BCE):** he noticed "a small column arising a little above the bushes, on which there was the figure of a sphere and a cylinder". (MacTutor's rendering; see also math.nyu.edu/Archimedes/Tomb/Cicero.html.)
5. **Valerius Maximus, *Memorable Doings and Sayings* VIII.7.ext.7 (c. CE 30), Archimedes to the soldier:** "I beg you, don't disturb this" (*noli, obsecro, istum disturbare*). (Shackleton Bailey translation, via NYU.)
6. **al-Bīrūnī, *al-Qānūn al-Masʿūdī* III.5 (c. 1030):** "…the number of the circumference has also a ratio to the number of the diameter, although this (ratio) is irrational." (Tsaban & Garber 1998.)
7. **Maimonides, *Commentary on the Mishnah*, Eruvin 1:5 (c. 1168):** "You need to know that the ratio of the circle's diameter to its circumference is not known and it is never possible to express it precisely." (Tsaban & Garber 1998, translating.)
8. **Ulugh Beg on al-Kāshī (after 1429):** "a remarkable scientist, one of the most famous in the world, who had a perfect command of the science of the ancients". (MacTutor.)
9. **Isaac Newton to Oldenburg, 24 October 1676 (about logarithms):** "Pudet dicere ad quot figurarum loca has computationes otiosus eo tempore perduxi. Nam tunc sane nimis delectabar inventis hisce." (Newton Project, CUL MS Add. 3977.) For English, use the translation in Turnbull's *Correspondence* vol. 2, or label your own translation as such.
10. **William Jones, *Synopsis Palmariorum Matheseos* (1706), p. 263:** "…the Diameter is to Circumference as 1 to … = 3.14159, &c. = π." Also p. 243: Machin's value is "True to above a 100 Places; as Computed by the Accurate and Ready Pen of the Truly Ingenious Mr. John Machin". (Internet Archive scan.)
11. **Leonhard Euler, *Introductio in analysin infinitorum* (1748):** "pro quo numero, brevitatis ergo, scribam π" ("for which number, for brevity, I shall write π"). (Jeff Miller / Cajori.)
12. **John Wallis on Hobbes (1650s–70s):** "If he is mad, he is not likely to be convinced by reason." (MacTutor, Wallis.)
13. **William Shanks, preface to *Contributions to Mathematics* (1853):** "He was anxious to fill up scanty intervals of leisure with the achievement of something original…" (via Hayes, *American Scientist* 2014.)
14. **Augustus De Morgan on Shanks:** he admired "the power to calculate, and… the courage to face the labour". (Via Hayes 2014.)
15. **Indiana House Bill 246 (1897):** "…disclosing the fourth important fact, that the ratio of the diameter and circumference is as five-fourths to four…" (Edington 1935; Bailey et al. 1997.)
16. **Prof. C. A. Waldo, *Proc. Indiana Acad. Sci.* 1916, pp. 445–446:** "He declined the courtesy with thanks remarking that he was acquainted with as many crazy people as he cared to know." (Quoted in Edington 1935.)
17. **George Reitwiesner, *MTAC* 4 (1950):** "Early in June, 1949, Professor John von Neumann expressed an interest in the possibility that the ENIAC might sometime be employed to determine the value of π and e to many decimal places…" (Quoted by Wittenberg University, 2013.)
18. **David Chudnovsky, *The New Yorker*, 2 March 1992 (Richard Preston, "The Mountains of Pi"):** "Maybe in the eyes of God pi looks perfect."
19. **Marc Rayman, NASA/JPL:** "For JPL's highest accuracy calculations, which are for interplanetary navigation, we use 3.141592653589793." (jpl.nasa.gov/edu.)

## 18. Popular misattributed or unverified quotations (do NOT print as fact)

- **"Do not disturb my circles" / *Noli turbare circulos meos*** (Archimedes). A legend; see 5.6.
- **"I am ashamed to tell you to how many figures I carried these computations…" presented as being about π.** Genuine Newton, but about logarithms (9.5).
- **"An equation for me has no meaning unless it expresses a thought of God"** (Ramanujan). It is second-hand, usually traced to a later biography's anecdote. I could not verify a primary source [unverified].
- **"How I want a drink, alcoholic of course, after the heavy lectures involving quantum mechanics"**, the word-length mnemonic for 3.14159265358979. It is often attributed to Sir James Jeans; I could not verify the attribution [unverified].
- **"Ten decimal places of π are sufficient to give the circumference of the earth to a fraction of an inch…"**, attributed to Simon Newcomb. Not verified [unverified]. Use the NASA/JPL figures (quote 19) instead.
- **"39 digits of π are enough to compute the circumference of the observable universe to within a hydrogen atom."** A loose popular claim. JPL's own worked example says 37 decimals (38 digits) for a circle of radius 46 billion light-years.
- **"Probably no symbol in mathematics has evoked as much mystery, romanticism, misconception and human interest as the number pi."** Widely quoted, with an attribution (to William L. Schaaf) I could not confirm [unverified].
- **Carl Sagan's "message hidden in π"** comes from his *novel* *Contact* (1985). It is fiction, not a claim about real π [unverified wording].
- **Any "quote" from the Bible giving π = 3.** The Bible gives measurements (30 and 10 cubits), not a ratio.

---

## 19. Artefact finder (for picture research)

| Object | Where | Catalogue number | Confidence |
|---|---|---|---|
| Rhind Mathematical Papyrus | British Museum, London | **EA 10057, EA 10058** (reg. 1865,0218.2) | [verified] |
| Rhind papyrus fragments | Brooklyn Museum, New York | 37.1784Ea-b | [verified via Wikipedia; check] |
| Moscow Mathematical Papyrus | Pushkin State Museum of Fine Arts, Moscow | **E4676** | [verified] |
| Susa coefficient tablet (TMS 3) | Musée du Louvre, Paris | **Sb 13089** (CDLI P254835) | [verified] |
| Ljubljana Marshes Wheel | City Museum of Ljubljana | – | [verified] |
| Archimedes Palimpsest | Walters Art Museum, Baltimore (on deposit from a private owner) | not confirmed | [verified] |
| al-Kāshī, *Treatise on the Circumference* manuscript | Āstān-e Qods (Holy Shrine) Library, Mashhad | **MS 5389** | [verified] |
| Ulugh Beg observatory remains | Samarkand, Uzbekistan | – | [commonly stated] |
| Ludolph van Ceulen memorial stone (2000 reconstruction) | Pieterskerk, Leiden | – | [verified] |
| Jones, *Synopsis Palmariorum Matheseos* (1706) | Many libraries; full scan on the Internet Archive | – | [verified] |
| Newton's *Epistola posterior* (scribal copies) | Cambridge University Library | **MS Add. 3977.1, 3977.4** | [verified] |
| Wang Mang standard measure (*jialiang*) | National Palace Museum, Taipei | – | [single source] |
| Indiana HB 246 (handwritten and typed copies) | Indiana State Library / Indiana Archives | – | [verified] (Edington; IARA) |
| ENIAC, NORC, m zero | not researched | – | – |

---

## 20. Open questions and items I could NOT verify (flag for the writer)

1. YBC 7302 (Yale circle tablet "3, 9, 45"). No catalogue record found.
2. Liu Hui's "cut and cut again" passage. I need a scholarly English translation (Dauben 2007 or Martzloff 1997 suggested).
3. Zhang Heng's 730/232.
4. Al-Bīrūnī's numerical value (≈ 3.1417?).
5. Fibonacci's intermediate fractions.
6. The Palais de la Découverte "π room" story (Shanks's digits on the frieze).
7. Exact Senate committee timings beyond Edington. These are fine as given, but Waldo's own 1916 account has errors, such as the year 1899.
8. Bellard's formula speed claim, from his own page only.
9. Newton's exact π digit count (15 vs 16) and date (1665–66 vs 1671).
10. Ptolemy's chord-table derivation of 377/120. It is a plausible modern explanation; I have not checked the *Almagest* myself.
11. Van Roomen's polygon (settled: 15 × 2²⁴, see 8.4) and van Ceulen's 1596 polygon (15 × 2³¹ vs 60 × 2³³). Sources disagree.
12. Vega's 1789 and 1794 digit counts. Sources disagree.
13. Whether Guinness separately certified the 2019, 2021 or 2022 records. I verified Guinness certification only for 2025 (300T) and 2025 (314T).
14. The title of Lindemann's 1882 Berlin Sitzungsberichte announcement, "Über die Ludolph'sche Zahl" (from MacTutor only).
15. The Moscow Papyrus Problem 10 interpretation (hemisphere vs half-cylinder).

---

## 21. Core bibliography (most-used sources)

- MacTutor History of Mathematics (St Andrews):
  - "A history of Pi": https://mathshistory.st-andrews.ac.uk/HistTopics/Pi_through_the_ages/
  - "A chronology of π": https://mathshistory.st-andrews.ac.uk/HistTopics/Pi_chronology/
  - "Squaring the circle": https://mathshistory.st-andrews.ac.uk/HistTopics/Squaring_the_circle/
- D. H. Bailey, J. M. Borwein, P. B. Borwein, S. Plouffe, "The Quest for Pi", *Mathematical Intelligencer* 19 (1997): https://www.davidhbailey.com/dhbpapers/pi-quest.pdf
  - Caution: it misspells Goodwin as "Goodman".
- X. Gourdon & P. Sebah, "π through the ages" (chronology with methods): https://gauss.dartmouth.edu/~m56s13/Gourdan2010notes_computing_pi_through_ages.pdf
- B. Tsaban & D. Garber, "On the rabbinical approximation of π", *Historia Mathematica* 25 (1998) 75–84: https://u.cs.biu.ac.il/~tsaban/Pdf/PublishedBackUp/HebpiBU.pdf
- M. B. Villarino & J. C. Várilly, "Huygens and π" (2024–25): https://arxiv.org/abs/2412.10880
- B. Hayes, "Pencil, Paper, and Pi", *American Scientist* (Sept–Oct 2014): https://www.americanscientist.org/article/pencil-paper-and-pi
- W. E. Edington, "House Bill No. 246, Indiana State Legislature, 1897", *Proc. Indiana Acad. Sci.* (1935): https://journals.indianapolis.iu.edu/index.php/ias/article/download/4753/4589/10591
- D. Shanks & J. W. Wrench, "Calculation of π to 100,000 decimals", *Math. Comp.* 16 (1962): https://www.ed-thelen.org/Shanks-Wrench-Pi.pdf
- Newton Project transcriptions of the 24 October 1676 letter: https://www.newtonproject.ox.ac.uk/view/texts/normalized/NATP00180
- Numberworld (y-cruncher) records: https://www.numberworld.org/y-cruncher/records.html
- Guinness World Records, "Most accurate value of pi": https://www.guinnessworldrecords.com/world-records/66179-most-accurate-value-of-pi

*End of file.*
