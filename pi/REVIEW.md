# Review of *π: The Endless Number*

Reviewed: `dist/pi.pdf`, 210 pages, commit `6434cbd`. Page numbers are the printed ones. The table of problems below describes that version, before any changes.

> **Status, December 2026: applied.** The points in sections 1 to 3 have been dealt with in the source and `dist/pi.pdf` has been rebuilt (still 210 pages). In short:
>
> - **Errors**: all corrected. Van Roomen now has 15 decimals throughout and 251,658,240 sides (p49), checked against a scan of his 1593 book, p. 97. The 2³⁰ found in many histories is wrong.
> - **Type**: body text, boxes, captions and diagram labels are larger. On 22 full pages the text is a little smaller (up to 10%) than on the rest. Labels are at least 6.5 pt, apart from the punched-card digits on p79 (5.3 pt), which are part of the picture.
> - **Layout**: the collisions listed are fixed, and so are others that turned up in a check of the diagrams.
> - **Levels**: page 7 has "Where to start" routes, the contents list shows each topic's levels, and the badges are corrected.
> - **New for KS3**: eleven "Try it" boxes with a KS3 badge, on pp25, 43, 102, 109, 117, 119, 121, 128, 132, 141 and 153, and a number hunt for √2 on p19.
> - **KS3 badges**: 27 older "Try it" activities that need only Years 7 to 9 maths now carry the badge too, and the contents list shows it.
> - **Trims**: the proof that √2 is irrational is now only on p120, and p25 mentions the 14 m gap only in its diagram. The other repeats in section 4 stay.
> - **Also fixed**: the random-points program on p188 runs correctly, but a million points give about two correct decimals, not three as the page said.
> - **Left as it is**: some white space, mostly on reference pages and between blocks.

## Verdict

It is an excellent book: beautiful, consistent, honest about what is known, and full of things a teacher can use on Monday morning. The prose is clear and does not need rewriting.

If you do only three things before printing:

1. **Correct the 12 slips in section 1.** Most are one-line changes. A maths teacher would notice several of them.
2. **Fix the collisions in section 2.** Two captions print on top of their own diagram.
3. **Make the small text bigger.** This is the main readability problem (section 3).

## 1. Errors and contradictions

| Page | The book says | Problem | Suggested fix |
|---|---|---|---|
| 198 | Newton was "ashamed" to say how many decimals | The Myth box on p55 says this story is false | "15 decimals, by his own series" |
| 49 | Every extra decimal costs "about three more doublings" | It is about 1.7. Pages 177 (58 doublings for 35 decimals) and 188 ("a digit every two doublings or so") are right | "about five doublings for every three decimals" |
| 123 | Lazzarini: 3,408 throws, 1,808 crossings, π ≈ 355/113 | With the formula 2N/X on p122, those numbers give 3.77. His needle was 5/6 of the line spacing [1] | Add "with a needle 5/6 as long as the gap between the lines" |
| 37 | Zhang Heng was Liu Hui's "contemporary" | He died in 139 [2], over 120 years before Liu Hui's work of 263 | "The earlier astronomer Zhang Heng" |
| 25 | Everyone used 3 and "nobody yet had a way to do better" | Page 22 shows two better ancient values, 3⅛ and 3.16 | "it was easy, and good enough for most jobs" |
| 19 | 103993/33102 is "the next better one" | That is 52163/16604, as pp39 and 116 say | "a far better one" |
| 56 | Machin "almost doubling the record" | 71 to 100 decimals is 41% more | "beating the old record by 29 decimals" |
| 59 | Vega's 136-decimal record lasted "more than fifty years" | 1794 to 1841 is 47 years (dates from memory, please check) | "almost fifty years" |
| 46, 49 | Van Roomen: sixteen decimals (p46), 15 (p49) | The book disagrees with itself, and so do the sources. The 2³⁰ sides on p49 also needs checking: one biography gives 251,658,240 sides, which is 15 × 2²⁴ [3] | Choose one figure and check the sides |
| 124 | The hydrogen atom is "counting the digits of π" | It isn't: it leads to Wallis's product | "all turn out to have π inside" |
| 156 | π is "the only number with its own day" | Tau Day is on pp129 and 159 | "π has its own day…" |
| 136 | Mains 230 V "is an average" | The average of a sine wave is zero; 230 V is the rms value | "a special kind of average (the rms)" |

### Smaller points

- **p14**, table "Perimeter ÷ distance across the corners": this makes no sense for a triangle, where a pupil would get 3, not 2.598. Use "÷ diameter of the circle through the corners".
- **p31**, table caption "Each line halves the side length": not true of the last line (96 to 3,072 is five doublings). "Archimedes took months" is a guess stated as fact.
- **p39**, "a thousand times better than its neighbours": it is several thousand times better.
- **p91**, worked sum: the rounded numbers printed give 1.23, not 1.24.
- **p105**, Try it: 3.1427 needs 3 *plus* five fractions. If the 3 counts as the first term, pupils get 3.1397.
- **p113**, table: the dashes are not explained.
- **p189**: with Leibniz, 3.14159 first appears after about 136,000 terms, not 100,000.
- **p198**: Eratosthenes' "camel's pace" is never mentioned on p148.
- **Dates**: the Basel problem is 1734 on p60 but 1735 on p196.
- **Names**: "al-Kashi" on p30 and "Nilakantha" on p189 lose their accents. "Archimedes'" and "Archimedes's" are both used.
- **p16**: the pizza answer is "at the back of the book". Say "page 192".
- **Will go out of date**: "still the record in December 2026", the Paris museum reopening, Guinness records. A line such as "Facts checked December 2026" near the front would cover them.

## 2. Layout problems

All seen in the finished PDF at high zoom.

**Fix before printing**

- **p129**: the "π = 2" caption prints over the bottom row of semicircles, and so does the small label.
- **p148**: the caption prints over the bottom of the Earth diagram. "Syene: no shadow" also has a sun ray through it.
- **p189**: one line of the Machin program runs outside its box. The **FURTHER** badge is oversized with dark text, because `.act .further` in `components.css` (meant for "Going further") also hits the badge.
- **p189**: the code font merges `//=` into one odd symbol, so pupils copying the program may mistype it. Turn ligatures off for code.
- **p196**: Machin's formula runs out of its box.
- **p101**: formula II runs into the chart's axis labels.
- **p179**: the text and table touch the dots picture.
- **p174**: the text overlaps the right side of the graph.
- **p36**: the dashed sight lines run off the edge of the page.
- **p37**: the row of three formulas touches the edge of its box.

**Labels that collide or sit on a line**

- p75 (legend and axis title), p101 ("Ramanujan I"), p107 (σ = 1 and σ = 2), p116 (333/106 and 22/7), p145 (the Sun and 3,000 K curves), p147 ("height = width"), p188 ("random points").
- p31 (3.144) and p84 (first row) stick out into the margin.

**Worth a look**

- **p15**: the Byrne page is cropped through its top line and main figure. Show the whole page.
- **pp26, 30, 106**: captions say "blue" for lines that look almost black.

## 3. Readability

**The writing is right for the audience.** The main text averages about 15 words a sentence and scores around US grade 8 (age 13–14). Part 10 is the easiest and Parts 4 to 6 the hardest. The scores are approximate.

**The type is too small.** Body text is 9.4 pt, which is fine for adults but modest for pupils. The rest is the real problem:

| Text | Size now | Suggested |
|---|---|---|
| Body | 9.4 pt | 10 pt |
| Boxes | 8.5–9.4 pt | 9–9.5 pt |
| Captions | 7.3 pt | 8.5 pt |
| Diagram and chart labels | often 5–6 pt, some 4.5 pt | at least 7 pt |

About 30% of the text, not counting formulas and the digit strip, is 7.5 pt or smaller. There is room to grow: many pages have large empty bands (pp83, 87, 99, 101, 109, 116, 117, 119, 121, 129, 145). Start with the diagram labels, since those would be lost on a classroom projector or a photocopy.

**The levels could guide younger readers better.**

- Page 7 promises that the main text "needs nothing more than curiosity". That is not quite true in Parts 4, 6 and 7, where terms such as arctangent, polynomial and convergent appear.
- KS3 is the thinnest of the school levels: 20 page files carry its badge, against 49 for GCSE and 45 for A level. Part 7 is the longest and hardest part.
- Add **"Start here" routes** on page 7: one for Years 7–9, one for GCSE, one for A level. This would help a teacher more than any other addition.
- Mark each spread's level in the contents list.

**Three badges look too low.**

- p91, "How big is the error?" (uses ε and ΔC): KS3 → GCSE
- p119, "Birthday odds" (uses e^(−N/10⁶)): GCSE → A level
- p123, Barbier's noodle (an expected-value argument): KS3 → GCSE or higher

## 4. Optional trims

Repeats are fine in a book people dip into, but cutting some would make room for bigger type:

- The √2 proof is almost word for word the same on pp19 and 120.
- The fence that ends up 14 m short appears three times on p25.
- Also repeated: the rope round the Earth (pp15, 190), manhole covers (pp11, 147), π = 4 (pp128, 191), the onion proof (pp16, 31, 176).
- A few Myth boxes answer something nobody believes, such as "4πr² is just an approximation" (p99). The strong ones, like Newton and Indiana, would stand out more without them.

## 5. Keep exactly as it is

- The "What to expect" boxes in the Toolkit. Honest class results, including why ordinary dice give 3.06, are rare and very useful.
- The Myth or Fact idea, and saying plainly when a portrait is imagined or a source is weak.
- The fair share given to India, China and Persia.
- The digit strip, the puzzles with full answers, and the last line: "This book ends here. π does not."

## 6. What was checked

- **Read**: all the text. **Looked at**: every page, with about 30 of them zoomed in.
- **Recalculated**: many of the tables and sums, including the birthday table's records, digit counts, 2027 weekdays, polygon and series values. Apart from the points above, they were right. Three of the four Python programs (all but the random one) gave the printed output.
- **Looked up**: only Zhang Heng, Lazzarini and van Roomen. Other historical facts were judged from general knowledge and from whether the book agrees with itself. The modern records were not checked again.

Sources:
[1] [Buffon's needle problem, Wikipedia](https://en.wikipedia.org/wiki/Buffon%27s_needle_problem) ·
[2] [Zhang Heng, MacTutor](https://mathshistory.st-andrews.ac.uk/Biographies/Zhang_Heng.html) ·
[3] [Van Roomen, Encyclopedia.com](https://www.encyclopedia.com/doc/1G2-2830903724.html), [MacTutor](https://mathshistory.st-andrews.ac.uk/Biographies/Roomen.html)
