# π book: research file 03, mathematics and physics (verified content)

*For the writer and the illustrator. British English. Compiled 12 December 2026.*

**How this file was verified.** Every number here was either **computed** or **sourced**. Computed means Python 3.13 with mpmath 1.3 (gmpy backend) at 30 to 6000 significant digits, plus sympy, numpy and scipy. Exact rational or integer arithmetic was used wherever possible (lattice counts, coprime counts, colliding blocks). Sourced means the source is named next to the number. I computed 1,000,020 decimals of π and checked them against two independent spigot algorithms (first 1000 digits) and BBP hex extraction (to the millionth hex digit). The scratch scripts are in `/tmp/claude-0/s/704676458263/scratchpad/math-agent/` (temporary; they may be cleared).

**Contents.** 0 Conventions · Part A Geometry (G1–G13) · Part B Analysis (A1–A14) · Part C Number theory and probability (N1–N9) · Part D Surprises (S1–S6) · Part E Physics (P1–P11) · Part F Curriculum map · Part G Errata checklist · Part H Top wow items · Appendix.

**Each topic gives:** (a) statement; (b) derivation with level tag; (c) diagram spec; (d) computed numbers; (e) hook; (f) misconceptions; (g) references.

---

## 0. Conventions used throughout

### 0.1 Level tags (English system)

| Tag | Meaning | Source of truth |
|---|---|---|
| **[KS3]** | Years 7–9 national curriculum | DfE, *Mathematics programmes of study: key stage 3* (Sept 2013, DFE-00179-2013) |
| **[GCSE-F]** | GCSE content in standard or underlined type, assessed on both tiers | DfE, *GCSE mathematics subject content and assessment objectives* (Nov 2013, DFE-00233-2013) |
| **[GCSE-H]** | GCSE content in **bold**, Higher tier only | same |
| **[AS]** / **[A-level]** | A-level Mathematics. AS content is the part printed in [square brackets] in the DfE document | DfE, *Mathematics AS and A level content* (April 2016, DFE-00706-2014) |
| **[FM]** | A-level Further Maths *compulsory core* (about 50% of the course) | DfE, *Further mathematics AS and A level content* (April 2016, DFE-00707-2014) |
| **[FM-opt]** | Appears only in some exam boards' optional Further Maths content (e.g. reduction formulae) | board specifications |
| **[Univ]** | Beyond school; can still be *read* by a keen A-level student | — |

Where a derivation uses tools from two levels, the tag gives the **higher** one. "Reading level" notes say when a box can be *followed* by a younger reader even though they could not produce it themselves.

### 0.2 Colour roles for diagrams (suggested; the illustrator can swap hexes)

| Role | Suggested colour | Use |
|---|---|---|
| True circle / true curve | deep blue `#1F4E9C`, 2 px | the object being measured |
| Inscribed polygon / lower bound / under-estimate | green `#2E8B57` | |
| Circumscribed polygon / upper bound / over-estimate | orange `#E07B00` | |
| The π quantity / key result | red `#C62828` | the number or length that *is* π |
| Construction lines | grey `#888888`, dashed 4-3 | compass arcs, perpendiculars |
| Comparison areas | same role colour at 25% opacity | |
| Labels | `#222222`; variables in italic serif | |

### 0.3 Reference values (all computed)

- π = 3.14159 26535 89793 23846 26433 83279 50288 41971 69399 37510 …
- π in hexadecimal = 3.243F6A88 85A308D3 13198A2E 03707344 A4093822 …
- τ = 2π = 6.283185307179586…; π² = 9.869604401…; √π = 1.77245385090552…
- 1 radian = 180°/π = 57.2957795131°
- 1/√(2π) = 0.398942280401433; π²/6 = 1.64493406684823; π⁴/90 = 1.08232323371114; 6/π² = 0.6079271018540267
- e^π = 23.1406926327793; π^e = 22.459157718361; π^π = 36.4621596072

---

# PART A: GEOMETRY

## G1. Why C/d is the same for every circle

**(a) Statement.** For every circle, circumference ÷ diameter is the same number, π. The *same* number also gives the area: A = πr². These are **two separate theorems**:
1. C ∝ d (similarity / scaling);
2. A = ½·r·C (Archimedes, *Measurement of a Circle*, Prop. 1).

Euclid XII.2 proves a third fact: "circles are to one another as the squares on their diameters" (A ∝ d²). He proves it by the method of exhaustion. Euclid never computes the constant.

**(b) Derivation.**
*Scaling argument* **[KS3 idea; GCSE-H to state precisely]**. Define the circumference as the limit of the perimeters of inscribed regular n-gons, $p_n(r)=2nr\sin(\pi/n)$. An enlargement with scale factor k multiplies every length by k, so $p_n(kr)=k\,p_n(r)$ for every n. Limits keep the factor, so $C(kr)=k\,C(r)$. Hence
$$\frac{C(r)}{2r}=\frac{C(kr)}{2kr}\quad\text{for all }k>0,$$
which says C/d is a constant. That constant is called π.

*Exhaustion (Euclid XII.2)* **[A-level reading]**. Similar polygons inscribed in two circles have areas in the ratio $d_1^2:d_2^2$ (XII.1). Doubling the number of sides removes **more than half** of the gap between polygon and circle each time. (Each new triangle is half of a rectangle that covers its circular segment.) So the gap can be made smaller than any given area (Euclid X.1). Now suppose $A_1/A_2 \neq d_1^2/d_2^2$, say $A_1/A_2 > d_1^2/d_2^2$. Choose a polygon so close to circle 1 that the inequality still holds for the polygon; this contradicts XII.1. The other inequality fails the same way. This "double reductio" is the model for every exhaustion proof.

*Archimedes, Prop. 1* **[GCSE-H]**. A regular polygon is n triangles with height = apothem h, so its area = ½ × perimeter × h. For polygons hugging the circle, the perimeter tends to C and h tends to r, so $A=\tfrac12 rC$. Then
$$A=\tfrac12 r\,(\pi\cdot 2r)=\pi r^2 \quad\text{with the same }\pi.$$

**(c) Diagram.** *Panel 1, "Same shape, same ratio":* three circles of radius 1, 1.5 and 2.25 (scale factor 1.5 each time), each with an inscribed regular hexagon (green). Under each circle draw a horizontal bar: three copies of its diameter (grey) plus a red sliver 0.14159 × d long. Label it "C = 3 diameters + a little bit (0.14159…)". *Panel 2, "Exhaustion":* a unit circle (blue) with an inscribed square, then an octagon, then a 16-gon (greens of increasing darkness). Shade the leftover gaps light red and label the gap areas from the table below.

**(d) Numbers (r = 1).** Gap = π − area of inscribed n-gon:

| n | polygon area | gap | gap ÷ previous gap |
|---|---|---|---|
| 4 | 2.0000000 | 1.14159 | — |
| 8 | 2.8284271 | 0.31317 | 0.274 |
| 16 | 3.0614675 | 0.08013 | 0.256 |
| 32 | 3.1214452 | 0.02015 | 0.251 |
| 64 | 3.1365485 | 0.00504 | 0.250 |

Each doubling removes about ¾ of the gap, comfortably "more than half", as Euclid needs.

**(e) Hook.** *The π in "C = πd" and the π in "A = πr²" are the same number. That is not obvious, and it is not a definition: Archimedes proved it about 2,250 years ago.*

**(f) Misconceptions.**
- "C/d is constant because people measured lots of circles." Measurement can suggest it but never prove it. The proof is similarity.
- "π is defined as 22/7." No: 22/7 is an approximation (see G3).
- "Euclid proved C = πd." Euclid XII.2 is about *areas* only, and Euclid gives no value.
- On a curved surface, C/d is **not** constant (see S5).

**(g) References.** T. L. Heath, *The Thirteen Books of Euclid's Elements*, vol. 3 (1908), Book XII Props 1–2. T. L. Heath, *The Works of Archimedes* (1897), *Measurement of a Circle* Prop. 1.

---

## G2. Circle area: rings into a triangle, slices into a "parallelogram"

**(a) Statement.** A = πr².

**(b) Derivations.**
*Rings* **[KS3 picture; A-level as an integral]**. Cut the disc into n thin rings of width r/n. Snip each ring and straighten it into an (almost) rectangular strip. Ring k runs from radius (k−1)r/n to kr/n, so its strip has length between $2\pi(k-1)r/n$ and $2\pi kr/n$. Stack the strips, shortest on top: they form a staircase hugging a right-angled triangle with base 2πr (the circumference) and height r. So
$$A=\tfrac12\cdot 2\pi r\cdot r=\pi r^2.$$
The staircase gives honest bounds:
$$\pi r^2\frac{n-1}{n}<A<\pi r^2\frac{n+1}{n}.$$
In calculus form, $A=\int_0^r 2\pi s\,ds=\pi r^2$. Note that $\frac{dA}{dr}=2\pi r=C$: *the rate at which area grows is the circumference.*

*Slices* **[KS3]**. Cut the disc into 2n equal sectors and lay them alternately tip-up and tip-down. The shape has height r, and its top and bottom edges are each half the circumference, πr. As n grows:
- the scalloped edges flatten (the bump height, or sagitta, is $r(1-\cos\frac{\pi}{2n})$ for 2n slices);
- the slanted ends straighten.

The shape tends to a rectangle r × πr, so A = πr².

**(c) Diagram.** *Rings:* a disc of radius 4 units with 8 rings of width 0.5, in a colour ramp from light (centre) to dark (edge). An arrow leads to 8 stacked strips. Measured along their mid-lines the strip lengths are 1.5708, 4.7124, 7.8540, 10.996, 14.137, 17.279, 20.420, 23.562 (= 2π × 0.25, 0.75, …, 3.75). Overlay the red triangle with base 2π·4 = 25.13 and height 4. *Slices:* three versions with 8, 16 and 32 sectors rearranged. Mark the top edge "half the circumference = πr" and the side "r".

**(d) Numbers.**

Ring bounds for r = 1:

| n rings | lower bound π(n−1)/n | upper bound π(n+1)/n |
|---|---|---|
| 4 | 2.3561945 | 3.9269908 |
| 10 | 2.8274334 | 3.4557519 |
| 100 | 3.1101767 | 3.1730086 |
| 1000 | 3.1384511 | 3.1447342 |

Slices for r = 1. If each curved arc is replaced by a straight chord, the area is that of the inscribed n-gon. The bump is r(1 − cos(π/n)); the slanted end leans by 180°/n.

| sectors n | straight-edge area | bump height | lean of the end |
|---|---|---|---|
| 8 | 2.8284271 | 0.07612 | 22.5° |
| 16 | 3.0614675 | 0.01921 | 11.25° |
| 32 | 3.1214452 | 0.00482 | 5.625° |
| 64 | 3.1365485 | 0.00120 | 2.8125° |
| 128 | 3.1403312 | 0.00030 | 1.406° |

**(e) Hook.** *Peel a circle like an onion, flatten the layers, and you get a triangle whose base is the circumference and whose height is the radius.*

**(f) Misconceptions.**
- "The slices make an *exact* parallelogram." They never do for any finite number of slices. The argument needs a limit; the bump and lean columns above show how fast it is approached.
- Confusing A = πr² with C = 2πr. Units help: area is length².

**(g) References.** Archimedes, *Measurement of a Circle* Prop. 1 (Heath 1897). S. Strogatz, *Infinite Powers* (2019), ch. 1.

---

## G3. Archimedes' polygon method (c. 250 BC)

**(a) Statement.** Take a circle of diameter 1. Let the inscribed regular n-gon have perimeter $p_n=n\sin(\pi/n)$ and the circumscribed one $P_n=n\tan(\pi/n)$; then $p_n<\pi<P_n$. Doubling the number of sides obeys
$$P_{2n}=\frac{2P_np_n}{P_n+p_n}\ \ (\text{harmonic mean}),\qquad p_{2n}=\sqrt{P_{2n}\,p_n}\ \ (\text{geometric mean}),$$
starting from the hexagon: $p_6=3$, $P_6=2\sqrt3$. Archimedes went to 96 sides and proved
$$3\tfrac{10}{71}<\pi<3\tfrac17,\qquad\text{i.e. }\ \tfrac{223}{71}<\pi<\tfrac{22}{7}.$$

**(b) Proof of the recurrences** **[A-level: trig identities, half-angle]**. Put θ = π/n.
$$\frac1{P_n}+\frac1{p_n}=\frac{\cos\theta+1}{n\sin\theta}=\frac{2\cos^2\frac\theta2}{2n\sin\frac\theta2\cos\frac\theta2}=\frac{\cot\frac\theta2}{n}=\frac{2}{2n\tan\frac\theta2}=\frac{2}{P_{2n}}.$$
$$P_{2n}\,p_n=2n\tan\tfrac\theta2\cdot 2n\sin\tfrac\theta2\cos\tfrac\theta2=\left(2n\sin\tfrac\theta2\right)^2=p_{2n}^2.$$
*What Archimedes actually did* **[GCSE-H reading]**. He had no trigonometry and no decimals. He worked with ratios of line segments and the angle-bisector theorem, which in modern terms says $\cot\frac\theta2=\cot\theta+\csc\theta$. He replaced every square root by a rational number, rounded in the "safe" direction, starting from $\frac{265}{153}<\sqrt3<\frac{1351}{780}$. His final ratios were perimeter : diameter $<14688:4673\tfrac12$ (which is < $3\tfrac17$) and $>6336:2017\tfrac14$ (which is > $3\tfrac{10}{71}$).

**(c) Diagram.** A circle of diameter 1 (radius 0.5) centred at the origin. Inscribed hexagon (green): vertices $0.5(\cos 60k°,\ \sin 60k°)$. Circumscribed hexagon (orange): vertices at radius $0.5/\cos30° = 0.57735$, angles 30° + 60k°. Repeat in a second panel with 12-gons. *Inset:* a number line from 3.10 to 3.22 with nested brackets [p_n, P_n] for n = 12, 24, 48, 96 closing in on a red tick at π. Put "22/7" and "223/71" as flags on the 96 bracket.

**(d) Numbers** (computed by the recurrence; identical to n·sin(π/n) and n·tan(π/n)):

| sides n | inscribed p_n | circumscribed P_n | width P_n − p_n |
|---|---|---|---|
| 6 | 3.00000000000000 | 3.46410161513775 | 0.464102 |
| 12 | 3.10582854123025 | 3.21539030917347 | 0.109562 |
| 24 | 3.13262861328124 | 3.15965994209750 | 0.0270313 |
| 48 | 3.13935020304687 | 3.14608621513143 | 0.00673601 |
| **96** | **3.14103195089051** | **3.14271459964537** | 0.00168265 |
| 192 | 3.14145247228546 | 3.14187304997982 | 0.000420578 |
| 3072 | 3.14159210599927 | 3.14159374877135 | 1.64 × 10⁻⁶ |

- The width shrinks by a factor of 4.236, 4.053, 4.013, 4.003, tending to 4. Each doubling gains about 0.6 of a decimal digit.
- Archimedes' bounds: 223/71 = 3.14084507 (π − 223/71 = 0.000748) and 22/7 = 3.14285714 (22/7 − π = 0.001264). They are slightly wider than the true 96-gon values because of his safe rounding.
- His intermediate values: 6336/2017¼ = 3.14090965; 14688/4673½ = 3.14282658.
- His √3 bounds: 265/153 = 1.73202614 < √3 = 1.73205081 < 1351/780 = 1.73205128.

**(e) Hooks.**
- *Archimedes trapped π in a gap narrower than 0.002, with no decimals, no algebra and no trigonometry.*
- *The average of his two bounds, 3.14185, is wrong only in the 4th decimal place.*

**(f) Misconceptions.**
- "Archimedes said π = 22/7." He proved π **< 22/7**; 22/7 is his *upper bound*.
- "Archimedes used harmonic and geometric means." That form is a modern restatement; he used geometry of line segments.
- "More sides = exact." Every polygon misses; only the limit is π.

**(g) References.** Heath, *The Works of Archimedes* (1897). G. Miel, "Of calculations past and present: the Archimedean algorithm", *Amer. Math. Monthly* 90 (1983) 17–35.

---

## G4. Liu Hui's area method and inequality (263 CE)

**(a) Statement.** Let $A_n$ be the area of the regular n-gon inscribed in a circle of radius r. Liu Hui's inequality:
$$A_{2n}<\pi r^2<A_{2n}+(A_{2n}-A_n).$$
He needed only Pythagoras. Area of the inscribed 2n-gon = ½ × r × (perimeter of the n-gon). The side doubles by
$$s_{2n}^2=\left(\tfrac{s_n}{2}\right)^2+\left(r-\sqrt{r^2-\tfrac{s_n^2}{4}}\right)^2,$$
which for r = 1 simplifies to $s_{2n}=\sqrt{2-\sqrt{4-s_n^2}}$.

**(b) Derivation** **[GCSE-H: Pythagoras and areas]**.
1. The 2n-gon splits into n kites, each with diagonals r (a radius) and $s_n$ (a side of the n-gon). So $A_{2n}=n\cdot\tfrac12 r s_n$.
2. The extra area $D_n=A_{2n}-A_n$ is n thin triangles. Each has base $s_n$ and height h, where h is the sagitta, the gap between chord and arc.
3. Each leftover circular segment fits inside the rectangle $s_n\times h$, which is *twice* its triangle. So $\pi r^2<A_n+2D_n=A_{2n}+D_n$.

**(c) Diagram.** A unit circle with an inscribed hexagon (dark green) and dodecagon (light green). A magnified sector shows: the kite (diagonals r and $s_6$, thin black); the small triangle $D$ (orange fill); the covering rectangle (orange dashed); and the circular segment (red hatch) sitting inside the rectangle.

**(d) Numbers (r = 1).** The inequality applied to n → 2n:

| n → 2n | lower bound A₂ₙ | upper bound 2A₂ₙ − Aₙ | width |
|---|---|---|---|
| 48 → 96 | 3.13935020305 | 3.14607179281 | 0.006722 |
| 96 → 192 | 3.14103195089 | 3.14271369873 | 0.001682 |
| 1536 → 3072 | 3.14159046323 | 3.14159703431 | 6.6 × 10⁻⁶ |

- Liu Hui's own figures used a circle of radius 10 units, with $A_{192}=314\frac{64}{625}$. They gave **3.141024 < π < 3.142704** (sourced: Wikipedia, "Liu Hui's π algorithm"; Lam & Ang 1986). I checked that 3.14 + 64/62500 = 3.141024 and 3.14 + 169/62500 = 3.142704.
- *His speed-up:* $A_{192}+\frac13 D_{192}$ = **3.14159253** (computed; error −1.2 × 10⁻⁷). Liu Hui rounded this to 3927/1250 = 3.1416. Adding ⅓ of the last difference works because each later difference is about ¼ of the previous one, and ¼ + ¹⁄₁₆ + … = ⅓.
- Zu Chongzhi (429–500) later proved 3.1415926 < π < 3.1415927 and gave 355/113 (the *milü*). His method is lost.

**(e) Hook.** *Liu Hui's "add a third of the last improvement" trick is an early example of what is now called Richardson extrapolation. From a 192-gon it beats the raw 3072-gon (error −1.2 × 10⁻⁷ against −2.2 × 10⁻⁶).*

**(f) Misconceptions.**
- "Chinese π values were copied from Greece." Liu Hui's area method is independent and different.
- 355/113 was not found in Europe until Adriaan Anthonisz (1585), as sourced in the Wikipedia article on Zu Chongzhi.

**(g) References.** Lam Lay Yong & Ang Tian Se, "Circle measurements in ancient China", *Historia Mathematica* 13 (1986) 325–340. Wikipedia, "Liu Hui's π algorithm".

---

## G5. Viète's product (1593)

**(a) Statement.**
$$\frac2\pi=\frac{\sqrt2}{2}\cdot\frac{\sqrt{2+\sqrt2}}{2}\cdot\frac{\sqrt{2+\sqrt{2+\sqrt2}}}{2}\cdots=\prod_{k=1}^\infty\cos\frac{\pi}{2^{k+1}}.$$

**(b) Derivation** **[A-level: double-angle formula and small-angle approximation]**. Apply $\sin x=2\sin\frac x2\cos\frac x2$ repeatedly:
$$\sin x=2^n\sin\frac{x}{2^n}\prod_{k=1}^n\cos\frac{x}{2^k}.$$
As n → ∞, $2^n\sin(x/2^n)\to x$ (because sin θ ≈ θ). So $\dfrac{\sin x}{x}=\prod_{k\ge1}\cos\dfrac{x}{2^k}$. Put x = π/2. Then $\cos\frac\pi4=\frac{\sqrt2}{2}$, and the half-angle formula $\cos\frac\theta2=\sqrt{\frac{1+\cos\theta}{2}}$ produces the nested roots.
*Geometric meaning:* each factor is the ratio of the areas of the inscribed $2^k$-gon and $2^{k+1}$-gon.

**(c) Diagram.** A "tower" of nested square roots typeset as growing radical signs. Beside it, a unit circle with an inscribed square (area 2), octagon (2.828) and 16-gon (3.061), each annotated with the running product.

**(d) Numbers.** Here 2 ÷ (product of k factors) = area of the inscribed $2^{k+2}$-gon (r = 1):

| factors k | 2/product | error |
|---|---|---|
| 1 | 2.82842712474619 | −0.3132 |
| 2 | 3.06146745892072 | −0.0801 |
| 5 | 3.14033115695475 | −0.00126 |
| 10 | 3.14159142151120 | −1.23 × 10⁻⁶ |
| 15 | 3.14159265238659 | −1.20 × 10⁻⁹ |

The error shrinks by a factor of 4 per factor, i.e. about 0.6 decimal digits each time.

**(e) Hook.** *Viète's formula is regarded as the first formula in European mathematics to represent an infinite process (Wikipedia, "Viète's formula", citing Maor).*

**(f) Misconception.** "Infinite formulas compute π quickly." This one is slow, about as slow as Archimedes' polygons, to which it is secretly equivalent.

**(g) References.** F. Viète, *Variorum de rebus mathematicis responsorum liber VIII* (1593). M. Kac, *Statistical Independence in Probability, Analysis and Number Theory* (1959), ch. 1.

---

## G6. Sphere, cylinder, cone, torus: Archimedes' hat-box theorem and Pappus

**(a) Statements.**
- Sphere: surface area $4\pi r^2$, volume $\frac43\pi r^3$.
- **Hat-box theorem** (Archimedes, *On the Sphere and Cylinder* I): fit a sphere snugly inside a cylinder. Cut both by two parallel planes a distance h apart (perpendicular to the axis). The band cut from the sphere has the **same area** as the band cut from the cylinder: $2\pi rh$.
- Sphere : circumscribed cylinder = **2 : 3** for volumes ($\frac43\pi r^3 : 2\pi r^3$) *and* for total surface areas ($4\pi r^2 : 6\pi r^2$, ends included).
- Cone: $V=\frac13\pi r^2h$; curved surface $\pi rl$ (l = slant height).
- Torus (tube radius r, centre-circle radius R), by Pappus' centroid theorem: $V=(\pi r^2)(2\pi R)=2\pi^2Rr^2$ and $A=(2\pi r)(2\pi R)=4\pi^2Rr$.

**(b) Derivations.**
*Volume by Cavalieri's principle* **[GCSE-H reading; A-level]**. Put a hemisphere of radius r next to a cylinder of radius r and height r with a cone (point down) removed. At height z:
- the hemisphere's cross-section is a disc of area $\pi(r^2-z^2)$;
- the cylinder-minus-cone cross-section is a ring of area $\pi r^2-\pi z^2$.

Equal slices at every height give equal volumes: hemisphere $=\pi r^3-\frac13\pi r^3=\frac23\pi r^3$, so the sphere is $\frac43\pi r^3$.

*Area from volume* **[A-level]**. A thin shell has volume ≈ area × thickness, so $A=\frac{dV}{dr}=4\pi r^2$.

*Hat-box* **[A-level reading; FM for the integral]**. At height z the sphere's band has radius $\rho=\sqrt{r^2-z^2}$, but it is tilted, so its slant width is $\delta s=\delta z\cdot r/\rho$. Its area is $2\pi\rho\,\delta s=2\pi r\,\delta z$: the shrinking radius exactly cancels the tilt. This is why Lambert's cylindrical equal-area map projection works.

*Cone* **[GCSE-H]**. Unroll the curved surface into a sector of radius l and arc length 2πr. Sector area $=\frac12\,l\cdot 2\pi r=\pi rl$.

*Torus* **[FM-opt / Univ]**. Pappus: volume = (area of the region) × (distance travelled by its centroid). I checked this by slicing: for R = 3, r = 1, the integral gives 59.217626 = 2π²·3·1 ✓.

**(c) Diagrams.**
1. "Archimedes' tomb": a sphere snugly inside a cylinder, in elevation (circle in a square) and in 3-D.
2. Cavalieri: hemisphere and cylinder-minus-cone side by side, cut by a red horizontal plane at height z, with the equal-area disc and ring shaded.
3. Hat-box: sphere in cylinder, with matching bands between z = 0.3r and z = 0.6r shaded on both and labelled "same area = 2πrh".

**(d) Numbers (r = 1).** Sphere V = 4.1887902 and cylinder V = 6.2831853 (ratio 0.6667). Sphere A = 12.566371 and cylinder total A = 18.849556 (ratio 0.6667). Torus (R = 3, r = 1): V = 59.217626, A = 118.43525.

**(e) Hook.** *Archimedes asked for a sphere inside a cylinder to be carved on his tomb. Cicero, as a Roman official in Sicily in 75 BC, found the overgrown tomb by spotting that carving (Cicero, Tusculan Disputations V.64–66).*

**(f) Misconceptions.**
- "4πr² is an approximation." It is exact: the surface is exactly 4 great-circle areas.
- "The 2 : 3 ratio is only for volume." It holds for surface area too, including the cylinder's ends.

**(g) References.** Archimedes, *On the Sphere and Cylinder* I (Heath 1897). Cicero, *Tusculan Disputations* V.

---

## G7. Ellipse: area πab, but no elementary formula for the perimeter

**(a) Statement.** An ellipse with semi-axes a ≥ b has **area = πab exactly**. Its perimeter is
$$P=\int_0^{2\pi}\sqrt{a^2\sin^2t+b^2\cos^2t}\,dt=4a\,E(e),\qquad e=\sqrt{1-b^2/a^2},$$
where E is the complete elliptic integral of the second kind. It has **no expression in elementary functions** (roots, logs, trig). It does have exact series, for example the Gauss–Kummer series with $h=\left(\frac{a-b}{a+b}\right)^2$:
$$P=\pi(a+b)\left(1+\frac{h}{4}+\frac{h^2}{64}+\frac{h^3}{256}+\frac{25h^4}{16384}+\cdots\right).$$
**Ramanujan's approximations (1914):**
$$\text{(I) } P\approx\pi\left[3(a+b)-\sqrt{(3a+b)(a+3b)}\right],\qquad \text{(II) } P\approx\pi(a+b)\left(1+\frac{3h}{10+\sqrt{4-3h}}\right).$$

**(b) Derivation of the area** **[GCSE-H idea; A-level as an integral]**. The ellipse is the unit circle stretched by a horizontally and by b vertically. Stretching multiplies every area by ab, so $A=\pi\cdot1^2\cdot ab$. As an integral: $A=4\int_0^a b\sqrt{1-x^2/a^2}\,dx$, and the substitution x = a sin θ gives πab.
*Why the perimeter is hard* **[Univ]**: the perimeter integral is not elementary (Liouville-type theory). It needs elliptic integrals, which can be computed very fast with the AGM (see A11).

**(c) Diagram.** An ellipse with a = 1, b = 0.5 (blue) inside a dashed grey unit circle, with vertical arrows showing the squash. Second panel: a log-scale chart of |relative error| against b/a for four formulas (colour by formula):
- π(a+b): orange;
- 2π√((a²+b²)/2): grey;
- Ramanujan I: green;
- Ramanujan II: red.

**(d) Numbers.** a = 1; exact P computed as 4E(e²) and checked by direct integration (b = 0.5 gives 4.84422411027384 both ways).

| b | exact P | Ramanujan I rel. err. | Ramanujan II rel. err. | π(a+b) rel. err. | 2π√((a²+b²)/2) rel. err. |
|---|---|---|---|---|---|
| 1 | 6.28318530717959 | 0 | 0 | 0 | 0 |
| 0.9 | 5.97316043252483 | −4.2 × 10⁻¹¹ | −3.7 × 10⁻¹⁸ | −0.069% | +0.069% |
| 0.75 | 5.52587304017738 | −1.7 × 10⁻⁸ | −8.3 × 10⁻¹⁴ | −0.51% | +0.50% |
| 0.5 | 4.84422411027384 | −2.8 × 10⁻⁶ | −4.6 × 10⁻¹⁰ | −2.7% | +2.5% |
| 0.25 | 4.28921088757842 | −1.07 × 10⁻⁴ | −2.5 × 10⁻⁷ | −8.4% | +6.8% |
| 0.1 | 4.06397418010090 | −8.4 × 10⁻⁴ | −1.16 × 10⁻⁵ | −15.0% | +9.9% |
| 0.01 | 4.00109832972265 | −0.34% | −0.024% | −20.7% | +11.1% |
| 0 (flat) | 4 | −0.42% | −0.040% | −21.5% | +11.1% |

**(e) Hook.** *A schoolchild can write down the area of an ellipse, but nobody can write its perimeter with ordinary functions. Ramanujan's guess is right to 1 part in 2 billion for an ellipse twice as wide as it is tall.* (Error 4.56 × 10⁻¹⁰ at b/a = ½.)

**(f) Misconceptions.**
- "Perimeter = π(a+b)": too small, by up to 21.5%.
- "Perimeter = 2π√((a²+b²)/2)": too big, by up to 11.1%.
- "There is no formula." There is no *elementary closed* formula; exact integrals and series exist.

**(g) References.** S. Ramanujan, "Modular equations and approximations to π", *Quart. J. Math.* 45 (1914) 350–372. G. Almkvist & B. Berndt, "Gauss, Landen, Ramanujan, the arithmetic-geometric mean, ellipses, π, and the Ladies Diary", *Amer. Math. Monthly* 95 (1988) 585–608.

---

## G8. Gauss circle problem: counting grid points

**(a) Statement.** Let N(r) be the number of integer points (m, n) with m² + n² ≤ r². Then N(r) = πr² + E(r), where:
- Gauss: |E(r)| is at most a constant × r;
- Hardy (1915): E(r) is **not** O(r^{1/2}). More precisely, $E(r)\neq o\big(r^{1/2}(\log r)^{1/4}\big)$;
- conjecture: $E(r)=O(r^{1/2+\varepsilon})$ for every ε > 0;
- best published bound: exponent 131/208 ≈ 0.6298 (Huxley, 2003). Later preprints claim small improvements.

**(b) Derivation of Gauss's bound** **[GCSE-H]**. Give each counted point its own unit square, centred on the point. The squares don't overlap, so their total area is N(r).
- Every such square lies inside the circle of radius $r+\frac{\sqrt2}2$ (half a diagonal further out).
- Every point within $r-\frac{\sqrt2}2$ of the origin lies in some square whose centre is counted.

So
$$\pi\left(r-\tfrac{\sqrt2}{2}\right)^2\le N(r)\le\pi\left(r+\tfrac{\sqrt2}{2}\right)^2\ \Longrightarrow\ |N(r)-\pi r^2|\le\sqrt2\,\pi r+\tfrac{\pi}{2}.$$
Dividing by r² gives N(r)/r² → π.

**(c) Diagram.** A grid from −6 to 6 on both axes; a blue circle of radius 5; the 81 lattice points inside as red dots, each with a pale unit square. Add dashed grey circles of radius 5 − 0.707 and 5 + 0.707 to show the sandwich.

**(d) Numbers** (exact counts):

| r | N(r) | πr² | E = N − πr² | N/r² |
|---|---|---|---|---|
| 1 | 5 | 3.142 | +1.858 | 5 |
| 5 | 81 | 78.540 | +2.460 | 3.24 |
| 10 | 317 | 314.159 | +2.841 | 3.17 |
| 100 | 31,417 | 31,415.927 | +1.073 | 3.1417 |
| 1000 | 3,141,549 | 3,141,592.654 | −43.654 | 3.141549 |
| 10⁴ | 314,159,053 | 314,159,265.359 | −212.36 | 3.14159053 |
| 10⁵ | 31,415,925,457 | 31,415,926,535.898 | −1078.9 | 3.1415925457 |
| 10⁶ | 3,141,592,649,625 | 3,141,592,653,589.793 | −3964.8 | 3.141592649625 |

At r = 1000, Gauss's guaranteed bound √2πr + π/2 = 4444.45, but the actual error is only 43.65. For r = 10⁶, N/r² differs from π by 4.0 × 10⁻⁹.

**(e) Hook.** *Draw a circle of radius 1000 on squared paper and count the crossing points inside: 3,141,549. π appears from pure counting.*

**(f) Misconceptions.**
- "The error shrinks." The absolute error grows (roughly like √r, with wild ups and downs and changes of sign). Only the *relative* error shrinks.
- "This is solved." The true size of E(r) is a famous open problem.

**(g) References.** G. H. Hardy, "On the expression of a number as the sum of two squares", *Quart. J. Math.* 46 (1915) 263–283. M. N. Huxley, "Exponential sums and lattice points III", *Proc. London Math. Soc.* 87 (2003) 591–609. B. Berndt, S. Kim & A. Zaharescu, "The circle problem of Gauss and the divisor problem of Dirichlet — still unsolved", *Amer. Math. Monthly* 125 (2018) 99–114.

---

## G9. Packing circles and spheres

**(a) Statement.**
- Equal circles in the plane: the densest packing is hexagonal, density $\dfrac{\pi}{2\sqrt3}=0.906899682$. Lagrange (1773) proved this for lattice packings; Thue and then L. Fejes Tóth (1940) proved it for all packings. Square packing gives π/4 = 0.785398.
- Equal spheres in space: the densest density is $\dfrac{\pi}{3\sqrt2}=\dfrac{\pi}{\sqrt{18}}=0.740480490$ (the greengrocer's pyramid, fcc or hcp). Gauss (1831) proved this for lattices. The Kepler conjecture for all packings was proved by Hales (*Annals of Mathematics* 2005), and a computer-checked formal proof was published in 2017. Simple cubic stacking gives π/6 = 0.523599.

**(b) Derivations** **[GCSE-H]**.
*Hexagonal:* the centres form equilateral triangles of side 2r. Each triangle (area √3 r²) contains three 60° sectors, i.e. half a disc:
$$\frac{\tfrac12\pi r^2}{\sqrt3\,r^2}=\frac{\pi}{2\sqrt3}.$$
*Face-centred cubic:* a cube of side a holds 8 × ⅛ + 6 × ½ = 4 spheres. They touch along a face diagonal, so 4r = a√2:
$$\frac{4\cdot\frac43\pi r^3}{(2\sqrt2\,r)^3}=\frac{16\pi/3}{16\sqrt2}=\frac{\pi}{3\sqrt2}.$$

**(c) Diagram.** Left: 16 coins in a square packing, with the unit square cell outlined (orange). Right: 16 coins in a hexagonal packing, with one equilateral triangle cell outlined and its three sectors shaded red. 3-D panel: an orange pyramid (fcc) with one cube cell and its face diagonal marked "4r".

**(d) Numbers.** π/(2√3) = 0.906899682117; π/4 = 0.7853981634; π/(3√2) = 0.740480489693; π/6 = 0.5235987756.

**(e) Hook.** *Every greengrocer stacks oranges the best possible way. Proving that nobody can do better took mathematicians from 1611 (Kepler) to 2017, and the final computer-checked proof appeared in a journal called Forum of Mathematics, Pi.* (Hales et al., *Forum Math. Pi* 5 (2017) e2.)

**(f) Misconceptions.**
- "Hexagonal packing in 3-D is unique." Fcc and hcp (and infinitely many hybrids) share the same density.
- "π here is a coincidence." It comes from the circle and sphere areas in the numerator.

**(g) References.** J. H. Conway & N. J. A. Sloane, *Sphere Packings, Lattices and Groups* (3rd ed., 1999). T. C. Hales, "A proof of the Kepler conjecture", *Ann. of Math.* 162 (2005) 1065–1185. T. C. Hales et al., "A formal proof of the Kepler conjecture", *Forum Math. Pi* 5 (2017) e2.

---

## G10. Why squaring the circle is impossible

**(a) Statement.** With straightedge and compasses alone, in finitely many steps, you **cannot** construct a square of the same area as a given circle (Lindemann, 1882).

**(b) Proof outline** **[A-level reading; Univ for full proof]**.
1. *Constructible numbers* (Wantzel 1837). Start from a unit length. Lines and circles meet at points whose coordinates come from the old ones by +, −, ×, ÷ and **square roots**, because intersecting a line or circle with a circle means solving at most a quadratic. So every constructible length lies in a tower of quadratic extensions $\mathbb{Q}\subset K_1\subset\cdots\subset K_m$, each of degree 2. In particular, every constructible number is **algebraic**: it is a root of a polynomial with integer coefficients, of degree a power of 2.
2. Squaring the unit circle means constructing a side of length √π. Squaring that gives π, so π would be constructible and hence algebraic.
3. **Lindemann (1882):** π is *transcendental* (not algebraic). He used the Lindemann–Weierstrass theorem: if α ≠ 0 is algebraic, then $e^{\alpha}$ is transcendental. Since $e^{i\pi}=-1$ is algebraic, iπ cannot be algebraic, so π isn't either.

So no construction exists.

**(c) Diagram.** A unit circle and a square of side √π = 1.7724539 (red), with "?" between them. Below, a ladder of fields: ℚ → ℚ(√2) → ℚ(√2, √(1+√2)) → … with rungs labelled "degree 2", and π drawn off the ladder entirely.

**(d) Numbers.** √π = 1.77245385090552 (side of the square equal in area to a unit circle).

**(e) Hook.** *"Squaring the circle" was already a joke in 414 BC: in Aristophanes' play The Birds, the astronomer Meton offers to do it. It took until 1882 to prove the joke right.*

**(f) Misconceptions.**
- **"It's impossible because π is irrational."** Wrong reason. √2 is irrational but easily constructible. What matters is that π is *transcendental*.
- "So you can't even get close." Approximate constructions can be as accurate as you like (G11).
- "It's impossible, full stop." It is possible with other tools, such as the quadratrix of Hippias or Archimedes' spiral; the impossibility is for straightedge and compasses only.
- "Indiana made π = 3.2 by law." Indiana House Bill 246 (1897) implied several inconsistent values. It passed the House but the Senate postponed it indefinitely, so it never became law.

**(g) References.** F. Lindemann, "Über die Zahl π", *Math. Ann.* 20 (1882) 213–225. P. Wantzel, *J. Math. Pures Appl.* 2 (1837) 366–372. I. Stewart, *Galois Theory* (any edition). D. Singmaster, "The legal values of pi", *Math. Intelligencer* 7(2) (1985) 69–72.

---

## G11. Approximate constructions: Kochański (1685) and Ramanujan (1913, 1914)

All three constructions below were **verified by coordinate geometry** (computed).

### Kochański (1685): π ≈ √(40/3 − 2√3) = 3.14153333870509 (error −5.93 × 10⁻⁵)

**Construction (r = 1).** Use centre O = (0, 0), top point A = (0, 1) and bottom point B = (0, −1).
1. Draw the tangent at A (the line y = 1).
2. Mark C on the tangent with ∠AOC = 30°, so AC = tan 30° = 1/√3 and C = (−0.57735, 1).
3. From C, step 3 radii along the tangent, past A, to D = (3 − 1/√3, 1) = (2.42265, 1).
4. Then BD ≈ π.

**Proof [GCSE-H: Pythagoras, exact trig]:**
$$BD^2=2^2+\left(3-\tfrac1{\sqrt3}\right)^2=4+9-2\sqrt3+\tfrac13=\tfrac{40}{3}-2\sqrt3=9.8692317182,$$
so BD = 3.14153333871.
**Diagram:** circle (blue), tangent (grey), the 30° angle at O, three equal red radius-lengths laid along the tangent, and BD in bold red.

### Ramanujan (1913): a square with area (355/113)·r²

**Construction** (paraphrasing Ramanujan, *J. Indian Math. Soc.* 5 (1913) 132): take a circle with centre O and diameter PR.
1. Bisect PO at H; let T be the point of trisection of OR nearer R.
2. Draw TQ perpendicular to PR, with Q on the circle. Place the chord RS = TQ.
3. Draw OM and TN parallel to RS, meeting PS at M and N.
4. Place the chord PK = PM. Draw the tangent PL = MN.
5. Join RL, RK and KL. Cut off RC = RH on RK. Draw CD parallel to KL, meeting RL at D.
6. Then RD² = (355/113)·r².

**Verification [GCSE-H reading: Pythagoras, similar triangles, angle in a semicircle]:**
- TQ² = 5/9, and PS² = 4 − 5/9 = 31/9 (because ∠PSR = 90°).
- PM = ½PS and PN = ⅚PS, so PM = √31/6 and MN = √31/9.
- RL² = 4 + 31/81 = 355/81 and RK² = 4 − 31/36 = 113/36.
- RD = RL·RC/RK with RC = 3/2, so
$$RD^2=\frac{355}{81}\cdot\frac{9}{4}\cdot\frac{36}{113}=\frac{355}{113}.$$

**SVG coordinates (r = 1, computed):**

| point | coordinates | point | coordinates |
|---|---|---|---|
| O | (0, 0) | M | (−0.138889, −0.345831) |
| P | (−1, 0) | N | (0.435185, −0.576384) |
| R | (1, 0) | K | (−0.569444, 0.822030) |
| H | (−0.5, 0) | L | (−1, −0.618640) |
| T | (0.666667, 0) | C | (−0.328768, 0.695971) |
| Q | (0.666667, 0.745356) | D | (−0.693298, −0.523771) |
| S | (0.722222, −0.691661) | | |

The result is RD² = 3.14159292035398 = 355/113. Ramanujan noted that for a circle of area 140,000 square miles, RD is too long by about an inch. My check: the relative error in the side is 4.25 × 10⁻⁸ and the side is 374.17 miles, which gives about 1.0 inch ✓.

### Ramanujan (1914): ⁴√(9² + 19²/22) = 3.14159265258265 (error −1.01 × 10⁻⁹)

**Construction** (from Ramanujan's 1914 paper): take a circle with diameter AB and centre O.
1. Let C be the midpoint of the arc ACB. Trisect AO at T.
2. On BC, cut off CM and then MN, each equal to AT.
3. Join AM and AN. On AN, cut off AP = AM.
4. Through P draw PQ parallel to MN, meeting AM at Q.
5. Through T draw TR parallel to OQ, meeting AQ at R.
6. Draw AS perpendicular to AO with AS = AR, and join OS.
7. Then the mean proportional of OS and OB, √(OS·OB), is about one sixth of the circumference.

**Computed coordinates (r = 1):** A(−1, 0), B(1, 0), C(0, 1), T(−0.666667, 0), M(0.235702, 0.764298), N(0.471405, 0.528595), P(0.367406, 0.491235), Q(0.148363, 0.710277), R(−0.617212, 0.236759), S(−1, −0.450090).
Then √(OS·OB) = 1.04719755086088, against π/3 = 1.04719755119660; 3·√(OS·OB) = 3.14159265258265 ✓.

**Hook.** *Ramanujan's 1914 ruler-and-compass construction is accurate to 1 part in 3 billion. For a circle as big as the Earth (8000-mile diameter) it gets the circumference wrong by about half an inch.* (Computed: 0.51 inch. The one-sixth segment itself is out by 0.085 inch.)

**Misconception.** These do **not** contradict G10. They are approximations, not exact constructions.

**References.** A. A. Kochański, *Acta Eruditorum* (1685). S. Ramanujan, "Squaring the circle", *J. Indian Math. Soc.* 5 (1913) 132. Ramanujan (1914), op. cit. (G7).

---

## G12. Radians, arc length and sector area

**(a) Statement.** The angle θ in radians is arc length ÷ radius, θ = s/r. A full turn is 2π rad. Arc length is s = rθ and sector area is A = ½r²θ. One radian = 180°/π = 57.2957795131°.

**(b) Derivation.** **[GCSE-F/H]** In degrees: an arc is the fraction θ°/360 of the circle, so $s=\frac{\theta}{360}\cdot2\pi r$ and $A=\frac{\theta}{360}\cdot\pi r^2$.
**[A-level]** In radians the fraction is θ/(2π), so s = rθ and A = ½r²θ. The 360 and the π cancel out.
*Why radians matter* **[A-level]**: $\lim_{h\to0}\frac{\sin h}{h}=1$ only when h is in radians. So $\frac{d}{dx}\sin x=\cos x$ in radians, while in degrees $\frac{d}{dx}\sin(x^\circ)=\frac{\pi}{180}\cos(x^\circ)$.

**(c) Diagram.** A circle with a radius drawn (red). Copy that red length six times around the rim, end to end: six "one-radian" arcs, each labelled 57.3°. The leftover gap is 0.2832 rad = 16.23°; label it "2π − 6". Inset: a sector of angle θ with s and A marked.

**(d) Numbers.** 2π = 6.283185307; 6 rad = 343.77468°; 2π − 6 = 0.28318531 rad = 16.2253°.

**(e) Hook.** *Bend the radius around the edge of its circle: it fits six times, with 16° to spare. That "6.28 radii" is 2π.*

**(f) Misconceptions.**
- "π = 180°." π *radians* = 180°; π itself is just a number.
- "Radians are a unit like degrees." A radian is a ratio of two lengths (m/m), and the SI treats it as dimensionless.
- "s = rθ works in degrees." It needs radians.

**(g) References.** BIPM, *The International System of Units* (SI Brochure, 9th ed., 2019) on the radian. DfE A-level content E1.

---

## G13. The unit circle

**(a) Statement.** The point at angle θ (anticlockwise from the positive x-axis) on the circle x² + y² = 1 is (cos θ, sin θ). This *defines* sine and cosine for every angle. It follows that cos²θ + sin²θ = 1 (Pythagoras) and that both functions have period 2π.

**(b) Derivation** **[GCSE-H: graphs of trig functions in degrees; A-level E1/E3 in radians]**. Drop a perpendicular from the point to the x-axis: the right-angled triangle has hypotenuse 1, so its legs are cos θ and sin θ. Exact values come from the half-square (45°) and the half-equilateral triangle (30°, 60°).

**(c) Diagram.** The unit circle with points every 30° and 45°, each labelled with both degree and radian measures (π/6, π/4, π/3, π/2, …) and exact coordinates, e.g. (√3/2, 1/2). On the right, "unroll" the y-coordinate into the sine graph over 0 to 2π, with dotted horizontal connectors.

**(d) Numbers.** π/6 = 0.5235987756, π/4 = 0.7853981634, π/2 = 1.5707963268.

**(e) Hook.** *Sine and cosine are just the shadow of a point running round a circle, and so is every wave in Part E.*

**(f) Misconception.** "sin and cos only work in right-angled triangles (0–90°)." The unit circle defines them for every angle.

**(g) References.** DfE GCSE content (Algebra 12; Geometry 20–21). DfE A-level content (E1, E3).

---

# PART B: ANALYSIS

## A1. The Madhava–Leibniz series, and Madhava's end corrections

**(a) Statement.**
$$\frac{\pi}{4}=1-\frac13+\frac15-\frac17+\cdots=\sum_{k=0}^{\infty}\frac{(-1)^k}{2k+1}.$$
It was found by Madhava of Sangamagrama (Kerala, c. 1340–1425; recorded in Nilakantha's *Tantrasangraha* and the *Yuktibhāṣā*), then by Gregory (1671, arctan series) and Leibniz (1673–74).

**(b) Derivation** **[A-level for the geometric series and integration; FM for arctan]**. A *finite* geometric series with ratio −x² gives the exact identity
$$\frac{1}{1+x^2}=\sum_{k=0}^{n-1}(-1)^kx^{2k}+\frac{(-1)^nx^{2n}}{1+x^2}.$$
Integrate from 0 to 1 and use $\int_0^1\frac{dx}{1+x^2}=\arctan1=\frac\pi4$:
$$\frac\pi4=\underbrace{\sum_{k=0}^{n-1}\frac{(-1)^k}{2k+1}}_{S_n}+R_n,\qquad |R_n|=\int_0^1\frac{x^{2n}}{1+x^2}dx\le\int_0^1x^{2n}dx=\frac{1}{2n+1}\to0.$$
*Madhava's correction.* Stop after n terms and add $(-1)^n f(n)$, where
$$f_1(n)=\frac{1}{4n},\qquad f_2(n)=\frac{n}{4n^2+1},\qquad f_3(n)=\frac{n^2+1}{4n^3+5n}.$$
These are successive continued-fraction approximations to the exact remainder. Historically they were stated in terms of the next even number q = 2n, e.g. $f_2=\frac{q/2}{q^2+1}$.

**(c) Diagram.**
- Panel 1: the curve y = 1/(1+x²) on [0, 1] in blue, with the area under it shaded red and labelled "= π/4 = 0.785…". Overlay the polynomial partial sums 1, 1 − x², 1 − x² + x⁴, alternating green (below) and orange (above).
- Panel 2: a zig-zag plot of $4S_n$ for n = 1…30 bouncing either side of a red horizontal line at π. Add a second, almost flat trace for "with Madhava's correction".

**(d) Numbers** (computed, $4S_n$ = 4 × (sum of first n terms)):

| n | 4Sₙ | error | error with f₁ | error with f₂ | error with f₃ |
|---|---|---|---|---|---|
| 1 | 4.00000000000 | +0.858 | −0.142 | +0.0584 | −0.0305 |
| 5 | 3.33968253968 | +0.198 | −1.9 × 10⁻³ | +7.0 × 10⁻⁵ | −5.4 × 10⁻⁶ |
| 10 | 3.04183961893 | −0.0998 | +2.5 × 10⁻⁴ | −2.4 × 10⁻⁶ | +5.2 × 10⁻⁸ |
| 19 | 3.19418790923 | +0.0526 | −3.6 × 10⁻⁵ | +1.0 × 10⁻⁷ | −6.1 × 10⁻¹⁰ |
| 50 | 3.12159465259 | −0.0200 | +2.0 × 10⁻⁶ | −8.0 × 10⁻¹⁰ | +7.2 × 10⁻¹³ |
| 100 | 3.13159290356 | −0.0100 | +2.5 × 10⁻⁷ | −2.5 × 10⁻¹¹ | +5.6 × 10⁻¹⁵ |
| 1000 | 3.14059265384 | −0.0010 | +2.5 × 10⁻¹⁰ | −2.5 × 10⁻¹⁶ | +5.6 × 10⁻²² |

- Without correction you need about 10ᵏ terms for k decimals.
- With f₃, just **50 terms give 12 correct decimals**.

*The 500,000-term surprise (computed):*
```
4 × S(500,000) = 3.141590653589793240462643...
π              = 3.141592653589793238462643...
```
Almost every digit is right. The "wrong" digits are isolated, because the error is $\frac{2}{N}-\frac{2}{N^3}+\frac{10}{N^5}-\cdots$ with N = 10⁶; the coefficients are 2 × the Euler numbers 1, 1, 5, 61, …
With 5,000,000 terms you get 3.14159245358979323846464338328…

**(e) Hooks.**
- *Half a million terms of this series give a number that agrees with π everywhere except a handful of isolated digits.*
- *An Indian astronomer found the series, and a way to speed it up, about 300 years before Leibniz.*

**(f) Misconceptions.**
- "Leibniz discovered it." Madhava's school had it about 250–300 years earlier, and Gregory had the arctan series in 1671.
- "The series is useless." Raw, yes; with Madhava's corrections it is excellent.

**(g) References.** R. Roy, "The discovery of the series formula for π by Leibniz, Gregory and Nilakantha", *Math. Magazine* 63 (1990) 291–306. K. Plofker, *Mathematics in India* (2009). J. M. Borwein, P. B. Borwein & K. Dilcher, "Pi, Euler numbers, and asymptotic expansions", *Amer. Math. Monthly* 96 (1989) 681–687.

---

## A2. Machin's formula (1706)

**(a) Statement.** $$\frac\pi4=4\arctan\frac15-\arctan\frac1{239}.$$

**(b) Two proofs.**
*Via tan addition* **[A-level]**. Let $\alpha=\arctan\frac15$. Then
$$\tan2\alpha=\frac{2/5}{1-1/25}=\frac{5}{12},\qquad \tan4\alpha=\frac{10/12}{1-25/144}=\frac{120}{119},$$
$$\tan\left(4\alpha-\tfrac\pi4\right)=\frac{\frac{120}{119}-1}{1+\frac{120}{119}}=\frac{1}{239}.$$
*Via complex numbers* **[FM: arguments of products]**. Arguments add when complex numbers multiply. Compute $(5+i)^2=24+10i$ and $(5+i)^4=476+480i$. Then
$$\frac{476+480i}{239+i}=\frac{(476+480i)(239-i)}{239^2+1}=\frac{114244+114244i}{57122}=2+2i,$$
whose argument is π/4. So $4\arg(5+i)-\arg(239+i)=\frac\pi4$. (Computed and confirmed.)

**(c) Diagram.** An Argand diagram: the arrow 5 + i at 11.309932°, then four copies end to end (45.23973°), then subtract the tiny angle of 239 + i (0.2397299°), landing exactly on the red 45° line through 2 + 2i.

**(d) Numbers.** n terms of each arctan series:

| terms | value | correct decimals |
|---|---|---|
| 1 | 3.18326359832636 | 1 |
| 2 | 3.14059702932606 | 3 |
| 3 | 3.14162102932503 | 4 |
| 5 | 3.14159268240440 | 7 |
| 10 | 3.14159265358979170 | 14 |
| 20 | 3.141592653589793238462643 (error 8 × 10⁻³⁰) | 29 |

Each term adds about log₁₀25 ≈ 1.4 decimals.

**(e) Hook.** *John Machin worked out 100 decimals by hand. The 1706 book by William Jones that published them is the first known use of the symbol π for the circle ratio.*

**(f) Misconception.** "Euler invented the symbol π." William Jones used it in 1706; Euler popularised it from the 1730s.

**(g) References.** W. Jones, *Synopsis Palmariorum Matheseos* (London, 1706), pp. 243, 263. I. Tweddle, "John Machin and Robert Simson on inverse-tangent series for π", *Arch. Hist. Exact Sci.* 42 (1991) 1–14.

---

## A3. Euler's arctan formulas and his accelerated series

**(a) Statements** (all checked to 60 digits):
$$\frac\pi4=\arctan\frac12+\arctan\frac13=2\arctan\frac13+\arctan\frac17=5\arctan\frac17+2\arctan\frac3{79}.$$
Euler's accelerated series:
$$\arctan x=\sum_{n\ge0}\frac{2^{2n}(n!)^2}{(2n+1)!}\,\frac{x^{2n+1}}{(1+x^2)^{n+1}}.$$
Størmer (1899) showed there are exactly four two-term formulas of the form m·arctan(1/x) + n·arctan(1/y) = kπ/4. All four were known to Machin (Tweddle 1991).

**(b) Proofs.**
*Tan addition* **[A-level]**: $\frac{\frac12+\frac13}{1-\frac16}=1$.
*Grid proof with no algebra* **[KS3/GCSE]**. Plot A = (0, 0), B = (2, 1), C = (1, 3) on squared paper.
- AB = BC = √5, and BA·BC = (−2)(−1) + (−1)(2) = 0, so triangle ABC is right-angled and isosceles, and ∠BAC = 45°.
- AB makes angle arctan ½ with the horizontal; AC makes angle arctan ⅓ with the vertical.
- So arctan ½ + 45° + arctan ⅓ = 90°.

**(c) Diagram.** A 4 × 4 grid with triangle ABC: AB green, AC orange, the right angle at B marked, and the 45° at A in red. Label the two small angles "arctan ½" (against the x-axis) and "arctan ⅓" (against the y-axis).

**(d) Numbers.** 5·arctan(1/7) + 2·arctan(3/79) with N terms of Euler's series each: N = 2 gives 3.14098 (3 decimals), N = 5 gives 3.1415926502 (8), N = 10 gives 3.14159265358979323 (17).

**(e) Hook.** *A triangle drawn on squared paper proves that arctan ½ + arctan ⅓ = 45°.*

**(g) References.** E. Sandifer, "Estimating π", *How Euler Did It* (MAA, Feb 2009): Euler reportedly computed 20 digits in an hour with the 7/79 formula. L. Euler, *Institutiones calculi differentialis* (1755). C. Størmer, *Bull. Soc. Math. France* 27 (1899) 160–170.

---

## A4. Wallis's product (1656) and Brouncker's continued fraction

**(a) Statements.**
$$\frac\pi2=\prod_{n=1}^\infty\frac{2n}{2n-1}\cdot\frac{2n}{2n+1}=\frac21\cdot\frac23\cdot\frac43\cdot\frac45\cdot\frac65\cdot\frac67\cdots,\qquad \frac4\pi=1+\cfrac{1^2}{2+\cfrac{3^2}{2+\cfrac{5^2}{2+\cdots}}}.$$

**(b) Derivation** **[FM-opt: reduction formula; Univ]**. Let $I_n=\int_0^{\pi/2}\sin^nx\,dx$. Integration by parts gives $I_n=\frac{n-1}{n}I_{n-2}$, with $I_0=\frac\pi2$ and $I_1=1$. Hence
$$I_{2m}=\frac\pi2\prod_{k=1}^m\frac{2k-1}{2k},\qquad I_{2m+1}=\prod_{k=1}^m\frac{2k}{2k+1}.$$
Since 0 ≤ sin x ≤ 1, we have $I_{2m+1}\le I_{2m}\le I_{2m-1}$. Also $I_{2m-1}/I_{2m+1}=\frac{2m+1}{2m}\to1$, so $I_{2m}/I_{2m+1}\to1$, and this ratio rearranges to Wallis's product.
(Wallis himself found it by bold "interpolation", not by this proof.)
*Brouncker:* the n-th convergent of the continued fraction equals the reciprocal of a Leibniz partial sum. I checked $1/\text{cf}_N=S_{N+1}$ for N = 0…5 to 60 digits. Euler later showed that any series can be rewritten as a continued fraction this way.

**(c) Diagram.** A "staircase" plot of the partial products, rising towards a red line at π/2 = 1.5708, with the factors 2/1, 2/3, 4/3, 4/5, … written on the steps (green when they push up, orange when they pull down). Typeset Brouncker's fraction as a cascading staircase.

**(d) Numbers.** 2 × (product of the first n pairs):

| n | value | error | error × n |
|---|---|---|---|
| 1 | 2.66666666666667 | −0.4749 | −0.475 |
| 10 | 3.06770380664350 | −0.0739 | −0.739 |
| 100 | 3.13378749062816 | −0.00780 | −0.781 |
| 1000 | 3.14080774603039 | −0.000785 | −0.785 |
| 10000 | 3.14151411868192 | −0.0000785 | −0.785 |

So error × n → −π/4 = −0.785: you need 10× the terms for each new digit. Brouncker's convergents 4/value: 4, 2.6667, 3.4667, 2.8952, 3.3397, …; after 999 levels, 3.14059265384 (identical to 4 × 1000 Leibniz terms).

**(e) Hook.** *The same product turns up in the hydrogen atom (S3).*

**(f) Misconception.** "Infinite products converge quickly." 10,000 pairs give only 4 correct decimals.

**(g) References.** J. Wallis, *Arithmetica Infinitorum* (1656); J. Stedall's English translation (2004).

---

## A5. The Basel problem: Σ 1/n² = π²/6

**(a) Statement.** $$1+\frac14+\frac19+\frac1{16}+\cdots=\frac{\pi^2}{6}=1.64493406684823\ldots$$
Posed by Pietro Mengoli in 1650 and solved by Euler in 1734–35. The name comes from Basel, home of the Bernoullis, who had tried and failed.

**(b1) Euler's heuristic** **[A-level reading]**. sin x has zeros at 0, ±π, ±2π, …, so "like a polynomial"
$$\frac{\sin x}{x}=\left(1-\frac{x^2}{\pi^2}\right)\left(1-\frac{x^2}{4\pi^2}\right)\left(1-\frac{x^2}{9\pi^2}\right)\cdots.$$
The x² coefficient on the right is $-\sum\frac1{n^2\pi^2}$. On the left, from the Maclaurin series $1-\frac{x^2}{6}+\cdots$, it is $-\frac16$. So $\sum\frac1{n^2}=\frac{\pi^2}{6}$. *The gap:* treating sin as an infinite polynomial needs justification (Weierstrass, 1876).

**(b2) A rigorous proof** **[FM: de Moivre (B8), relations between roots and coefficients (D1)]**. This is the "cot²" proof, usually traced to Cauchy's *Cours d'analyse* (1821); see *Proofs from THE BOOK*, ch. "Three times π²/6".
1. For 0 < x < π/2, sin x < x < tan x, so $\cot^2x<\frac1{x^2}<1+\cot^2x$.
2. de Moivre: $\cos nx+i\sin nx=(\cos x+i\sin x)^n$. Take imaginary parts and divide by $\sin^nx$:
$$\frac{\sin nx}{\sin^nx}=\binom n1\cot^{n-1}x-\binom n3\cot^{n-3}x+\binom n5\cot^{n-5}x-\cdots$$
3. Let n = 2m + 1 and $x_k=\frac{k\pi}{2m+1}$ for k = 1, …, m. Then sin(n x_k) = 0, so the m distinct numbers $t_k=\cot^2x_k$ are the roots of $\binom{n}{1}t^m-\binom n3t^{m-1}+\cdots=0$. Their sum is
$$\sum_{k=1}^m\cot^2\frac{k\pi}{2m+1}=\frac{\binom{2m+1}{3}}{\binom{2m+1}{1}}=\frac{m(2m-1)}{3}.$$
4. Sum step 1 over $x_k$:
$$\frac{m(2m-1)}{3}<\frac{(2m+1)^2}{\pi^2}\sum_{k=1}^m\frac1{k^2}<\frac{m(2m-1)}{3}+m.$$
Multiply by $\pi^2/(2m+1)^2$ and let m → ∞: both ends tend to π²/6. ∎

**(c) Diagram.** Squares of side 1, ½, ⅓, ¼, … packed into a rectangle of width 1 and height 1.645, filling it exactly in the limit. Their total area is π²/6. Second panel: the graph of sin x/x with zeros at ±π, ±2π, ±3π marked as red dots, labelled "Euler's 'infinite polynomial'".

**(d) Numbers.** Partial sums $S_N=\sum_{n\le N}1/n^2$:

| N | S_N | √(6S_N) | π²/6 − S_N |
|---|---|---|---|
| 1 | 1.00000000000 | 2.4494897 | 0.6449 |
| 10 | 1.54976773117 | 3.0493616 | 0.0952 |
| 100 | 1.63498390018 | 3.1320765 | 0.00995 |
| 1000 | 1.64393456668 | 3.1406381 | 0.000999 |
| 100000 | 1.64492406690 | 3.1415831 | 0.0000100 |

The error is about 1/N. The identity in step 3 was checked numerically: m = 5 gives 15 and m = 50 gives 1650 ✓.

**(e) Hook.** *Add up the areas of squares of side 1, ½, ⅓, ¼, … and you get exactly π²/6. A circle number comes out of squares.*

**(f) Misconceptions.**
- "Euler proved it rigorously in 1735." His first argument was a brilliant heuristic.
- "1/n → 0, so Σ 1/n converges too." The harmonic series diverges; Σ 1/n² converges.

**(g) References.** M. Aigner & G. Ziegler, *Proofs from THE BOOK*. L. Euler, "De summis serierum reciprocarum" (E41, 1735). T. Apostol, "A proof that Euler missed", *Math. Intelligencer* 5(3) (1983) 59–60 (a double-integral proof, [Univ]).

---

## A6. ζ(4) = π⁴/90

**(a) Statement.** $\sum 1/n^4=\pi^4/90=1.08232323371114$.

**(b) Derivations.**
*Euler-style* **[A-level reading]**. The x⁴ coefficient of sin x/x is 1/120, so $\sum_{m<n}\frac{1}{m^2n^2}=\frac{\pi^4}{120}$. Then
$$\zeta(4)=\Big(\sum\tfrac1{n^2}\Big)^2-2\sum_{m<n}\tfrac1{m^2n^2}=\frac{\pi^4}{36}-\frac{\pi^4}{60}=\frac{\pi^4}{90}.$$
*Rigorous* **[Univ]**. Use the Fourier series $x^2=\frac{\pi^2}3+4\sum\frac{(-1)^n}{n^2}\cos nx$ on (−π, π) and Parseval:
$$\frac1\pi\int_{-\pi}^{\pi}x^4dx=\frac{2\pi^4}5=\frac{2\pi^4}{9}+16\,\zeta(4)\ \Rightarrow\ \zeta(4)=\frac{\pi^4}{90}.$$

**(d) Numbers.** $(90\sum_{n\le N}n^{-4})^{1/4}$ = 3.0801 (N = 1), 3.1401612 (N = 5), 3.1413846 (N = 10), 3.1415924153 (N = 100).

**(e) Hook.** *ζ(4) sits inside the formula for how brightly hot objects glow: the Stefan–Boltzmann constant (P8).*

**(g) References.** As A5. Also T. W. Körner, *Fourier Analysis* (1988).

---

## A7. The Gaussian integral, by the polar-coordinates trick

**(a) Statement.** $$\int_{-\infty}^{\infty}e^{-x^2}dx=\sqrt\pi=1.7724538509055160273\ldots$$

**(b) Derivation** **[Univ; FM can follow it (improper integrals E1, polar coordinates G)]**.
$$I^2=\int_{-\infty}^{\infty}\!\int_{-\infty}^{\infty}e^{-(x^2+y^2)}\,dx\,dy=\int_0^{2\pi}\!\!\int_0^\infty e^{-r^2}\,r\,dr\,d\theta=2\pi\cdot\frac12=\pi.$$
*Why π appears:* the 2-D bell $e^{-(x^2+y^2)}$ is perfectly round. Cut it into thin rings: a ring of radius r has length 2πr. That **2π is the circle's circumference**, and the extra factor r makes $e^{-r^2}r$ easy to integrate.

**(c) Diagram.** A 3-D bell surface z = e^{−(x²+y²)}, cut into thin cylindrical shells. One shell at radius r, thickness dr and height e^{−r²} is highlighted red, labelled "volume ≈ 2πr·e^{−r²}·dr".

**(d) Numbers.** Numerical quadrature 1.7724538509055160273 = √π to 20 digits ✓. Also Γ(½)² = π ✓.

**(e) Hook.** *e^{−x²} has no formula for its integral, yet the area under the whole curve is exactly √π, because the 3-D version of the bell is round.*

**(f) Misconception.** "No antiderivative means no exact answer." Definite integrals can be exact even when indefinite ones are not elementary.

**(g) References.** Any university calculus text (e.g. J. Stewart, *Calculus*). K. Conrad, "The Gaussian integral" (expository note, Univ. of Connecticut).

---

## A8. Stirling's formula

**(a) Statement.** $n!\sim\sqrt{2\pi n}\,(n/e)^n$, meaning the ratio tends to 1. More precisely, ratio ≈ 1 + 1/(12n).

**(b) Sketch** **[Univ]**. Write $n!=\int_0^\infty x^ne^{-x}dx$. The integrand peaks at x = n, and near the peak $x^ne^{-x}\approx n^ne^{-n}e^{-(x-n)^2/(2n)}$. The Gaussian integral (A7) then gives the factor $\sqrt{2\pi n}$. Alternatively, comparing ln n! with ∫ ln x dx gives everything except the constant, and Wallis's product identifies the constant as √(2π).

**(d) Numbers.**

| n | n! | Stirling | ratio | 1 + 1/(12n) |
|---|---|---|---|---|
| 1 | 1 | 0.922137 | 1.0844376 | 1.0833333 |
| 5 | 120 | 118.019168 | 1.0167840 | 1.0166667 |
| 10 | 3,628,800 | 3,598,695.62 | 1.0083654 | 1.0083333 |
| 100 | 9.33262154 × 10¹⁵⁷ | 9.32484763 × 10¹⁵⁷ | 1.0008337 | 1.0008333 |
| 1000 | 4.02387260 × 10²⁵⁶⁷ | 4.02353729 × 10²⁵⁶⁷ | 1.0000833 | 1.0000833 |

**(e) Hook.** *100! has 158 digits. A formula with π and e in it gets the whole thing to within 0.08%.*

**(g) References.** A. de Moivre, *Miscellanea Analytica* (1730); J. Stirling, *Methodus Differentialis* (1730).

---

## A9. Euler's formula, e^{iπ} + 1 = 0, and roots of unity

**(a) Statements.**
- $e^{i\theta}=\cos\theta+i\sin\theta$, so $e^{i\pi}=-1$.
- The n-th roots of unity are $z_k=e^{2\pi ik/n}$ (k = 0, …, n−1). They are the vertices of a regular n-gon on the unit circle.
- $\sum_k z_k=0$, and $\prod_{k=1}^{n-1}|1-z_k|=n$: the product of the n − 1 chords from one vertex equals n.

**(b) Derivations** **[FM: B9 and B10; Maclaurin series D6]**.
- Split $\sum\frac{(i\theta)^n}{n!}$ into real (even n) and imaginary (odd n) parts to get the cos and sin series.
- *Compound-interest picture:* $(1+\frac{i\pi}{n})^n\to e^{i\pi}$. Multiplying by $1+\frac{i\pi}{n}$ rotates by about π/n and stretches very slightly, so n steps make a half-turn.
- *Chord product:* $z^n-1=\prod(z-z_k)$, so $\prod_{k\ge1}(z-z_k)=1+z+\cdots+z^{n-1}$. Put z = 1 to get n.

**(c) Diagram.** An Argand diagram with the polygonal paths 1 → (1 + iπ/n) → (1 + iπ/n)² → … for n = 4 (orange), 10 (green) and 100 (blue), spiralling from 1 towards −1 (red dot). Second panel: a regular heptagon on the unit circle with the six chords from vertex 1 drawn and labelled "product = 7".

**(d) Numbers.** $(1+i\pi/n)^n$:

| n | real part | imaginary part |
|---|---|---|
| 1 | 1 | 3.1415927 |
| 2 | −1.4674011 | 3.1415927 |
| 4 | −2.3205974 | 1.2037004 |
| 10 | −1.5933623 | 0.1560636 |
| 100 | −1.0505598 | 0.0010852 |
| 1000 | −1.0049470 | 1.04 × 10⁻⁵ |
| 10⁶ | −1.0000049 | 1.03 × 10⁻¹¹ |

Chord products for n = 3, 5, 7 and 12 come out as 3, 5, 7 and 12 (computed to 20 digits). The sums of the roots are 0 to about 10⁻²⁰ (rounding level).

**(e) Hooks.**
- *e^{iπ} = −1 just says "turn half-way round".*
- *The six diagonals and sides from one corner of a regular 7-gon of radius 1 multiply to exactly 7.*

**(f) Misconception.** "e^{iπ} = −1 is mystical." It is the statement that rotating by π radians, i.e. 180°, sends 1 to −1.

**(g) References.** T. Needham, *Visual Complex Analysis* (1997). DfE FM content B8–B11.

---

## A10. Fourier series of a square wave gives the Leibniz series

**(a) Statement.** Let f(x) = +1 on (0, π) and −1 on (−π, 0), extended periodically. Then
$$f(x)=\frac4\pi\left(\sin x+\frac{\sin3x}{3}+\frac{\sin5x}{5}+\cdots\right).$$
At x = π/2 this gives $1=\frac4\pi(1-\frac13+\frac15-\cdots)$, which is Leibniz's series.
*Gibbs phenomenon:* near each jump the partial sums overshoot to $\frac2\pi\mathrm{Si}(\pi)=1.17897974447$, about 8.95% of the jump of 2. The overshoot never dies away; it just gets narrower.

**(b) Derivation** **[Univ; FM students can do the integral]**. f is odd, so only sine terms appear:
$$b_n=\frac2\pi\int_0^\pi\sin nx\,dx=\frac{2(1-\cos n\pi)}{n\pi}=\begin{cases}\frac4{n\pi}&n\text{ odd}\\0&n\text{ even.}\end{cases}$$

**(c) Diagram.** A square wave in grey over (−2π, 2π). Overlay the partial sums with 1, 3 and 10 terms (light-to-dark blue). A zoom box at x = 0⁺ shows the overshoot peak at 1.179 (red), with a dashed line at 1.

**(d) Numbers.** Partial sums at x = π/2: 1.2732395 (1 term), 0.8488264 (2), 1.1034743 (3), 0.9682476 (10), 0.9968170 (100). Peak values $S_N(\pi/2N)$: 1.17981402 (N = 10), 1.17898808 (100), 1.17897983 (1000), tending to 1.17897974.

**(e) Hook.** *Add up smooth sine waves and you can build a wave with perfectly flat tops and vertical cliffs. Read off its middle, and out falls 1 − ⅓ + ⅕ − … = π/4.*

**(f) Misconception.** "More terms remove the overshoot." The overshoot narrows but its height tends to 1.179, not 1.

**(g) References.** T. W. Körner, *Fourier Analysis* (1988).

---

## A11. The AGM and the Gauss–Legendre (Salamin–Brent) algorithm

**(a) Statement.** Set $a_0=1$, $b_0=1/\sqrt2$, $t_0=\frac14$, $p_0=1$. Repeat:
$$a_{n+1}=\frac{a_n+b_n}2,\quad b_{n+1}=\sqrt{a_nb_n},\quad t_{n+1}=t_n-p_n(a_n-a_{n+1})^2,\quad p_{n+1}=2p_n.$$
Then $\pi\approx\frac{(a_{n+1}+b_{n+1})^2}{4t_{n+1}}$. The error is roughly squared at each step, so the number of correct digits roughly **doubles**.

**(b) Background** **[Univ]**. Gauss found that the arithmetic-geometric mean AGM(a, b) computes complete elliptic integrals: $\int_0^{\pi/2}\frac{d\theta}{\sqrt{a^2\cos^2\theta+b^2\sin^2\theta}}=\frac{\pi}{2\,\mathrm{AGM}(a,b)}$. Combine this with Legendre's relation between elliptic integrals and you get the algorithm. It was published independently by Salamin and by Brent in 1976.

**(c) Diagram.**
- Two sequences a_n (orange, decreasing) and b_n (green, increasing) squeezing together on a number line.
- A bar chart of "correct decimals after each iteration": bars of 2, 8, 18, 40, 83, 170, 344, 693, 1392, 2789, on a log scale so the doubling shows as a straight line.

**(d) Numbers** (computed at 6000-digit precision):

| iteration | value | correct decimals |
|---|---|---|
| 1 | 3.14057925052217 | 2 |
| 2 | 3.14159264621354 | 8 |
| 3 | 3.14159265358979323827 | 18 |
| 4 | … | 40 |
| 5 | … | 83 |
| 6 | … | 170 |
| 7 | … | 344 |
| 8 | … | 693 |
| 9 | … | 1392 |
| 10 | … | 2789 |

**(e) Hook.** *Ten rounds of "average, then geometric-mean" give π to 2,789 decimal places.*

**(f) Misconception.** "Fast π algorithms are infinite series." This one is an *iteration* with quadratic convergence, a completely different kind of speed.

**(g) References.** E. Salamin, "Computation of π using arithmetic-geometric mean", *Math. Comp.* 30 (1976) 565–570. R. P. Brent, "Fast multiple-precision evaluation of elementary functions", *J. ACM* 23 (1976) 242–251. J. M. & P. B. Borwein, *Pi and the AGM* (Wiley, 1987).

---

## A12. Ramanujan's 1914 series and the Chudnovsky series

**(a) Statements.**
$$\frac1\pi=\frac{2\sqrt2}{9801}\sum_{k=0}^\infty\frac{(4k)!\,(1103+26390k)}{(k!)^4\,396^{4k}}\qquad\text{(Ramanujan 1914)},$$
$$\frac1\pi=12\sum_{k=0}^\infty\frac{(-1)^k(6k)!\,(13591409+545140134k)}{(3k)!\,(k!)^3\,640320^{3k+3/2}}\qquad\text{(D. \& G. Chudnovsky 1988)}.$$
Digits per term (from the ratio of successive terms):
- Ramanujan: $\log_{10}(396^4/256)=7.98$;
- Chudnovsky: $\log_{10}(640320^3/1728)=14.18$.

**(b) Background** **[Univ]**. Both come from the theory of modular functions ("complex multiplication"). The strange numbers are near-integers:
- $e^{\pi\sqrt{58}}=24591257751.9999998222\ldots=396^4-104-1.78\times10^{-7}$, with 9801 = 99² and 396 = 4 × 99;
- $e^{\pi\sqrt{163}}=262537412640768743.99999999999925\ldots=640320^3+744-7.4993\times10^{-13}$.

Ramanujan gave no proof; the Borweins proved his series in 1987.

**(c) Diagram.** A "digits per term" race: two staircases on the same axes. Ramanujan's terms (green) climb about 8 digits per step; Chudnovsky's (red) climb about 14.

**(d) Numbers.** Partial sums of the terms k = 0 … N−1:

| terms N | Ramanujan: value | correct decimals | Chudnovsky: correct decimals |
|---|---|---|---|
| 1 | 3.14159273001331 | 7 | 13 |
| 2 | 3.141592653589793878 | 15 | 27 |
| 3 | — | 23 | 41 |
| 4 | — | 31 | 56 |
| 7 | — | 55 | 98 |

(Chudnovsky, 1 term: 3.14159265358973420766…)
All recent π world records (Bellard's 2.7 trillion digits in 2009–10 and every y-cruncher record since) have used the Chudnovsky series; earlier records in the 1980s–2000s used the AGM (A11) or Machin-type formulas. The current record is **314 trillion digits** (Kevin O'Brien, Divyansh Jain and Brian Beeler of StorageReview; completed 19 Nov 2025, announced 11 Dec 2025), computed with y-cruncher (source: numberworld.org record table, checked Dec 2026).

**(e) Hooks.**
- *One term of Ramanujan's series already gives π to 7 decimals; each further term adds about 8 more.*
- *Record-setters play with π: the 2016 record was 22,459,157,718,361 digits, which is π^e × 10¹² rounded down (π^e = 22.459157718361…). The 2019 record was 31,415,926,535,897 digits.*
- *e^{π√163} misses a whole number by less than a trillionth.*

**(f) Misconception.** "Ramanujan proved his formulas." Many, including this one, were proved decades later.

**(g) References.** Ramanujan (1914), op. cit. D. V. & G. V. Chudnovsky, "Approximations and complex multiplication according to Ramanujan", in *Ramanujan Revisited* (Academic Press, 1988). Borwein & Borwein (1987).

---

## A13. The BBP formula: hexadecimal digits of π, one at a time

**(a) Statement** (Bailey, Borwein and Plouffe; found by computer search in 1995, published 1997):
$$\pi=\sum_{k=0}^\infty\frac1{16^k}\left(\frac4{8k+1}-\frac2{8k+4}-\frac1{8k+5}-\frac1{8k+6}\right).$$
Consequence: you can compute the n-th **hexadecimal** (or binary) digit of π **without computing the earlier digits**, using little memory.

**(b) Proof sketch** **[Univ; FM can follow the geometric-series step]**.
- For 1 ≤ j ≤ 8, expand $\frac1{1-x^8}$ as a geometric series:
$$\int_0^{1/\sqrt2}\frac{x^{j-1}}{1-x^8}dx=\frac{1}{2^{j/2}}\sum_{k\ge0}\frac{1}{16^k(8k+j)}.$$
- So the BBP sum equals $\int_0^{1/\sqrt2}\frac{4\sqrt2-8x^3-4\sqrt2x^4-8x^5}{1-x^8}dx$. Substituting $y=\sqrt2x$ turns this into
$$\int_0^1\frac{16(y-1)}{y^4-2y^3+4y-4}\,dy=\pi$$
(checked numerically: 3.1415926535897932385).

*Digit extraction:* the n-th hex digit onward is the fractional part of $16^{n-1}\pi$. In $\sum_k\frac{16^{n-1-k}}{8k+j}$, the terms with k < n − 1 only matter modulo 1, so replace $16^{n-1-k}$ by $16^{n-1-k}\bmod(8k+j)$, which fast modular exponentiation computes cheaply. The tail with k ≥ n − 1 is tiny.

**(c) Diagram.** A long paper tape of hex digits "3.243F6A8885A308D3…" running off the page. A magnifying glass hovers over a window labelled "position 1,000,000: 2 6 C 6 5 E 5 2". An arrow labelled "BBP" jumps straight there, skipping the dotted middle.

**(d) Numbers.** My own BBP implementation (Python), each result checked against a full hex expansion of π:

| hex positions after the point | digits | time |
|---|---|---|
| 1–8 | 243F6A88 | < 0.01 s |
| 1,000–1,007 | 349F1C09 | < 0.01 s |
| 10,000–10,007 | 68AC8FCF | 0.02 s |
| 100,000–100,007 | 535EA16C | 0.2 s |
| **1,000,000–1,000,007** | **26C65E52** | 2.5 s |

**(e) Hook.** *You can find the millionth hexadecimal digit of π (it's 2) without knowing any of the 999,999 before it.*

**(f) Misconceptions.**
- "BBP gives decimal digits." It works in base 16 (and base 2). No formula of this type is known for base 10.
- "BBP is the fastest way to get *all* digits." For a full computation the Chudnovsky series wins; BBP is used to *check* records.

**(g) References.** D. Bailey, P. Borwein & S. Plouffe, "On the rapid computation of various polylogarithmic constants", *Math. Comp.* 66 (1997) 903–913.

---

## A14. Spigot algorithms

**(a) Statement.** The digits can be "dripped out" one at a time, using only integer arithmetic, from the mixed-radix expansion
$$\pi=2+\frac13\left(2+\frac25\left(2+\frac37\left(2+\frac49(2+\cdots)\right)\right)\right),$$
which is the same as $\frac\pi2=\sum_{k\ge0}\frac{k!}{(2k+1)!!}=1+\frac13+\frac{1\cdot2}{3\cdot5}+\cdots$. This is Euler's rearrangement of the Leibniz series.
- Rabinowitz and Wagon (1995): a fixed-size array; it needs a "predigit" buffer to handle runs of 9s.
- Gibbons (2006): "unbounded", it keeps going forever.

**(b) Idea** **[A-level reading]**. In ordinary decimals, multiplying by 10 and carrying gives the next digit. Here the "place values" are 1/3, 2/5, 3/7, …: multiply every cell by 10, carry from right to left (cell i holds a remainder modulo 2i + 1), and the integer that comes out at the left is the next digit.

**(c) Diagram.** A row of boxes labelled ×1/3, ×2/5, ×3/7, … with carry arrows flowing right-to-left, and a tap at the left end dripping 3, 1, 4, 1, 5, …. Make one drop a held-back "9 9 9 9 9 9" in a little bucket labelled "wait! (the Feynman point)".

**(d) Numbers.** My implementations of both algorithms reproduced the first 1000 digits exactly. The nested form truncated at 60 levels gives 3.141592653589793.

**(e) Hook.** *A spigot can't safely print a 9 until it knows the next digit isn't going to "carry". At decimal place 762, where π has six 9s in a row, it must hold its breath for six digits.*

**(g) References.** S. Rabinowitz & S. Wagon, "A spigot algorithm for the digits of π", *Amer. Math. Monthly* 102 (1995) 195–203. J. Gibbons, "Unbounded spigot algorithms for the digits of pi", *Amer. Math. Monthly* 113 (2006) 318–328.

---

# PART C: NUMBER THEORY AND PROBABILITY

## N1. π is irrational: Niven's one-page proof (1947)

**(a) Statement.** π cannot be written as a/b with a, b whole numbers. The first proof was by Lambert (read in 1761, published 1768), using a continued fraction for tan x. Niven's 1947 proof needs only A-level calculus plus some stamina.

**(b) Proof** **[FM: repeated differentiation, integration by parts, proof by contradiction (A-level A1)]**.
Suppose $\pi=a/b$ with a, b positive integers. For a positive integer n (to be chosen later), define
$$f(x)=\frac{x^n(a-bx)^n}{n!},\qquad F(x)=f(x)-f''(x)+f^{(4)}(x)-\cdots+(-1)^nf^{(2n)}(x).$$
1. **f and all its derivatives are integers at 0.** Expanding, $f(x)=\frac1{n!}\sum_{j=n}^{2n}c_jx^j$ with integer $c_j$. So $f^{(j)}(0)=0$ for j < n, and $f^{(j)}(0)=\frac{j!}{n!}c_j\in\mathbb Z$ for n ≤ j ≤ 2n. Also f is a polynomial of degree 2n, so $f^{(j)}=0$ for j > 2n.
2. **The same holds at π.** Since π = a/b, $f(\pi-x)=f(x)$, so $f^{(j)}(\pi)=(-1)^jf^{(j)}(0)\in\mathbb Z$. Hence F(0) and F(π) are integers.
3. **The key identity.** Since $f^{(2n+2)}=0$, we have $F''+F=f$, and so
$$\frac{d}{dx}\big[F'(x)\sin x-F(x)\cos x\big]=F''(x)\sin x+F(x)\sin x=f(x)\sin x.$$
Therefore
$$\int_0^\pi f(x)\sin x\,dx=F(\pi)+F(0)\quad\text{is an integer.}$$
4. **But it's strictly between 0 and 1.** For 0 < x < π we have $0<f(x)\sin x<\frac{\pi^na^n}{n!}$. So
$$0<\int_0^\pi f(x)\sin x\,dx<\frac{\pi^{n+1}a^n}{n!}\to0\quad(n\to\infty),$$
because n! grows faster than any $C^n$. Choose n so large that the right-hand side is less than 1. Then an integer lies strictly between 0 and 1: a contradiction. ∎

**(c) Diagram.** The "shrinking bump": graphs of $x^n(\pi-x)^n/n!$ on [0, π] for n = 1, 3, 5, 10 (blue, getting lighter). The heights fall dramatically: the moral is "a positive integer can't hide under a curve this small".

**(d) Numbers.** Height of the bump $x^n(\pi-x)^n/n!$ (at x = π/2) and the area under $f(x)\sin x$:

| n | peak height | ∫₀^π f(x) sin x dx |
|---|---|---|
| 1 | 2.4674 | 4.0000 |
| 3 | 2.5036 | 3.1295 |
| 5 | 0.76211 | 0.80389 |
| 10 | 0.0023048 | 0.0018545 |
| 20 | 2.88 × 10⁻¹¹ | 1.71 × 10⁻¹¹ |

(The bump first grows, then collapses because n! wins.)

**(e) Hook.** *A one-page proof, published in 1947, shows that no fraction, however big its numbers, can ever equal π exactly.*

**(f) Misconceptions.**
- "Irrational means the digits look random." It only means the decimal never becomes periodic. Patterns such as 999999 can and do occur.
- "22/7 = π." No; see N3.

**(g) References.** I. Niven, "A simple proof that π is irrational", *Bull. Amer. Math. Soc.* 53 (1947) 509. J. H. Lambert, *Mémoires de l'Académie royale des sciences de Berlin* 17 (1761; publ. 1768) 265–322.

---

## N2. Transcendence, and what is still unknown (π + e, π·e, …)

**(a) Statements.**
- **π is transcendental** (Lindemann 1882): it is not a root of any non-zero polynomial with integer coefficients. For comparison, e was proved transcendental by Hermite in 1873.
- *Consequences:*
  - the circle can't be squared (G10);
  - π², √π and every non-zero algebraic multiple of π, such as π/√2, are transcendental too;
  - no equation like π³ − 7π + 2 = 0 can hold.
- *Known:* $e^\pi=23.1406926327793\ldots$ is transcendental (Gelfond 1929; it equals $(-1)^{-i}$). $\pi+e^{\pi}$ is transcendental, because π and e^π are algebraically independent (Nesterenko 1996).
- *Unknown (as of 2026):* whether π + e, π·e, π/e or π^e = 22.459157718361… are even **irrational**.
- At least one of π + e and π·e is transcendental. Proof [A-level]: if both were algebraic, then π and e would be the roots of $x^2-(\pi+e)x+\pi e=0$, a quadratic with algebraic coefficients, making π algebraic. Contradiction.
- Nobody knows whether $\pi^{\pi^{\pi^\pi}}$ is an integer. It has about 6.66 × 10¹⁷ digits before the decimal point (computed: $\pi^{\pi^\pi}=1.34016\times10^{18}$, times log₁₀π).

**(b) Explanation** **[A-level reading]**. Algebraic numbers include all fractions, surds and roots of polynomials. "Transcendental" means "beyond algebra". Almost all real numbers are transcendental (Cantor: the algebraic numbers are countable), yet proving it for any particular number is hard.

**(c) Diagram.** A Venn-style "map of numbers": integers ⊂ rationals ⊂ algebraic numbers (with √2 and the golden ratio φ inside), and outside them the transcendentals (π, e, e^π). π + e and πe sit on the boundary with question marks.

**(e) Hook.** *We know π and e are both transcendental, but nobody can prove that π + e isn't a plain fraction.*

**(f) Misconception.** "Transcendental = irrational." Every transcendental number is irrational, but not conversely: √2 is irrational and algebraic.

**(g) References.** Lindemann (1882), op. cit. Yu. V. Nesterenko, "Modular functions and transcendence questions", *Sbornik Math.* 187 (1996) 1319–1348. A. Baker, *Transcendental Number Theory* (1975).

---

## N3. Continued fraction and best rational approximations (why 355/113 is so good)

**(a) Statement.**
$$\pi=[3;7,15,1,292,1,1,1,2,1,3,1,14,2,1,1,2,2,2,2,1,84,2,1,1,15,3,13,1,4,\ldots]$$
(first 30 partial quotients, computed). The convergents are 3, 22/7, 333/106, **355/113**, 103993/33102, 104348/33215, …
Every convergent p/q is a **best approximation**: no fraction with a smaller denominator is closer to π. The error satisfies
$$\left|\pi-\frac{p_n}{q_n}\right|<\frac{1}{a_{n+1}q_n^2}.$$

**(b) Derivation** **[A-level reading; FM-stretch]**.
- *Algorithm:* take the whole-number part, subtract it, flip what's left, and repeat. For example, π = 3 + 0.14159…, 1/0.14159… = 7.0625…, so a₁ = 7, and so on.
- *Why 355/113 is so good:* the next partial quotient is unusually large, a₄ = 292. The bound gives an error below 1/(292 × 113²) = 2.682 × 10⁻⁷; the actual error is 2.668 × 10⁻⁷.
- Large partial quotients are rare: by the Gauss–Kuzmin law, for "typical" numbers about 0.5% of partial quotients are ≥ 292.

**(c) Diagram.** A sequence of number-line zooms centred on π (red):
- zoom 1: 3 and 22/7;
- zoom 2: 333/106 and 22/7;
- zoom 3: 355/113, sitting almost on top of π, with the gap labelled "0.000000267".

Also typeset the continued fraction as a cascade, with the 292 shown in red and oversized.

**(d) Numbers** (computed):

| convergent | value | error | error × q² | next partial quotient |
|---|---|---|---|---|
| 3/1 | 3 | −0.1416 | 0.1416 | 7 |
| 22/7 | 3.14285714285714 | +1.26 × 10⁻³ | 0.0620 | 15 |
| 333/106 | 3.14150943396226 | −8.32 × 10⁻⁵ | 0.935 | 1 |
| **355/113** | **3.14159292035398** | **+2.67 × 10⁻⁷** | **0.00341** | **292** |
| 103993/33102 | 3.14159265301190 | −5.78 × 10⁻¹⁰ | 0.633 | 1 |
| 104348/33215 | 3.14159265392142 | +3.32 × 10⁻¹⁰ | 0.366 | 1 |
| 5419351/1725033 | 3.14159265358982 | +2.21 × 10⁻¹⁴ | 0.0659 | 14 |

*Record-setting fractions*, i.e. fractions closer to π than every fraction with a smaller denominator (computed by brute force up to denominator 33,102):
- 3/1, 13/4, 16/5, 19/6, **22/7**;
- 179/57, 201/64, 223/71, …, 333/106, **355/113**;
- then nothing until **52163/16604** (error 2.662 × 10⁻⁷, only 0.21% better than 355/113), and so on up to 103993/33102.

**(e) Hooks.**
- *To beat 355/113 you need a denominator of at least 16,604, and even then you only win by 0.2%.*
- *355/113 is right to 6 decimal places using just six digits, 113355. Zu Chongzhi knew it about 1,500 years ago.*

**(f) Misconceptions.**
- "22/7 is the best fraction for π." It is the best with denominator under 57; 179/57 is closer.
- "Archimedes used 355/113." That was Zu Chongzhi (5th century); in Europe, Anthonisz (1585).

**(g) References.** A. Ya. Khinchin, *Continued Fractions* (1964). G. H. Hardy & E. M. Wright, *An Introduction to the Theory of Numbers*, ch. X.

---

## N4. The irrationality measure of π

**(a) Statement.** The irrationality measure μ(x) is the supremum of the exponents μ for which
$$0<\left|x-\frac pq\right|<\frac{1}{q^{\mu}}$$
has infinitely many solutions in fractions p/q.
- Rationals have μ = 1. Every irrational has μ ≥ 2 (Dirichlet).
- Algebraic irrationals have μ = 2 (Roth 1955, Fields Medal 1958). Almost every real number, and also e, has μ = 2.
- **For π:**
  - Mahler (1953): μ ≤ 42;
  - Salikhov (2008): μ ≤ 7.6063;
  - **Zeilberger & Zudilin (2020): μ(π) ≤ 7.103205334137…**, the best *refereed* bound;
  - a September 2026 arXiv preprint (Yufei Bai, arXiv:2609.11276) claims μ(π) ≤ 7.101862832357, not yet refereed as of Dec 2026.
- Conjecture: μ(π) = 2.

**(b) Explanation** **[A-level reading]**. The measure says how well a number can be approximated by fractions *relative to the size of the denominator*. Liouville's numbers, such as Σ10^{−k!}, are approximated absurdly well (μ = ∞). The bound μ(π) ≤ 7.103… says π is *not* like that: for large q, |π − p/q| > 1/q^{7.11}.

**(c) Diagram.** A scatter plot of the "effective exponent" −log|π − p/q| / log q for the convergents of π (computed: 22/7 → 3.43, 333/106 → 2.01, 355/113 → 3.20, 103993/33102 → 2.04, 104348/33215 → 2.10, 208341/66317 → 2.06, 312689/99532 → 2.11, 833719/265381 → 2.04, 1146408/364913 → 2.12, 4272943/1360120 → 2.02, 5419351/1725033 → 2.19). Draw a red horizontal line at 2 (conjectured) and an orange one at 7.10 (proved bound). The points hug 2.

**(e) Hook.** *Mathematicians believe π is "badly approximable" in the ordinary way (exponent 2), but the best they can prove is exponent 7.1.*

**(g) References.** D. Zeilberger & W. Zudilin, "The irrationality measure of π is at most 7.103205334137…", *Moscow J. Combin. Number Theory* 9 (2020) 407–419. V. Kh. Salikhov, "On the irrationality measure of π", *Russian Math. Surveys* 63 (2008) 570–572. K. Mahler, "On the approximation of π", *Indag. Math.* 15 (1953) 30–42. Y. Bai, arXiv:2609.11276 (2026, preprint).

---

## N5. Is π normal? Digit statistics, the Feynman point, and your birthday

**(a) Definitions and state of knowledge.**
- A number is **simply normal in base b** if each digit appears with limiting frequency 1/b.
- It is **normal in base b** if every block of k digits appears with frequency $b^{-k}$, for every k.
- It is **absolutely normal** if it is normal in every base.
- *Known:* almost all real numbers are absolutely normal (Borel 1909). Champernowne's 0.123456789101112… is normal in base 10 (1933).
- *Unknown:* whether π is normal in **any** base. It is not even known that any particular digit, say 7, appears infinitely often. Since π is irrational, at least two digits must appear infinitely often, but which two is unknown.
- Bailey and Crandall (2001) showed that base-2 normality of π would follow from a plausible hypothesis about a chaotic sequence linked to the BBP formula.

**(b) The statistics** **[GCSE-F frequency; A-level hypothesis testing for chi-square reading]**. Test against "each digit equally likely" with Pearson's
$$\chi^2=\sum_{d=0}^{9}\frac{(O_d-E)^2}{E},\qquad E=N/10,$$
on 9 degrees of freedom. (Chi-square tests are not in the DfE A-level core; boards vary.)

**(c) Diagrams.**
- A bar chart of the 10 digit counts in the first million decimals, with a red line at 100,000. The y-axis must *not* start at zero (say 99,000–101,000), and this must be labelled clearly; otherwise the bars look identical.
- A "π walk" or a 1000×1000 pixel grid coloured by digit (a visual "noise").
- A strip of digits 750–775 with the six 9s at 762–767 highlighted red.

**(d) Numbers (computed from 1,000,000 decimals; the leading 3 is not counted):**

| N decimals | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | χ² | p-value |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 100 | 8 | 8 | 12 | 11 | 10 | 8 | 9 | 8 | 12 | 14 | 4.20 | 0.90 |
| 1,000 | 93 | 116 | 103 | 102 | 93 | 97 | 94 | 95 | 101 | 106 | 4.74 | 0.86 |
| 10,000 | 968 | 1026 | 1021 | 974 | 1012 | 1046 | 1021 | 970 | 948 | 1014 | 9.32 | 0.41 |
| 100,000 | 9999 | 10137 | 9908 | 10025 | 9971 | 10026 | 10029 | 10025 | 9978 | 9902 | 4.09 | 0.91 |
| **1,000,000** | 99959 | 99758 | 100026 | 100229 | 100230 | 100359 | 99548 | 99800 | 99985 | 100106 | **5.51** | **0.79** |

The 5% critical value for 9 degrees of freedom is 16.92. No sample is anywhere near it: the digits look exactly as uniform as a fair 10-sided die.

*Notable strings (positions = decimal place where the string starts):*
- **Feynman point:** six 9s at decimal places **762–767**, preceded by …134 and followed by 8. This is also the first run of four and of five equal digits. The next six 9s start at 193,034.
- Runs of six equal digits in the first million: 9s at 762 and 193,034; 8s at 222,299; 5s at 244,453; 6s at 252,499; 5s at 253,209; 1s at 255,945; 7s at 399,579; 5s at 419,997; 7s at 452,071; 4s at 828,499; 2s at 963,024. The longest run is **seven 3s at 710,100**. There is no "000000".
- "314159" reappears at decimal place **176,451** (once only in the first million). "123456" does **not** appear in the first million.
- "140315" (Pi Day 2015, 14/03/15) starts at decimal place 85,866.

*Birthday chance.* For a given 6-digit string, the chance it appears somewhere in the first N decimals is about $1-e^{-N/10^6}$ (a Poisson approximation that ignores small self-overlap effects):
- 50% needs N ≈ 693,000;
- 99% needs N ≈ 4.6 million.

Empirical check (computed): of the 36,600 possible DDMMYY strings (366 day-months × 100 years),

| first N decimals | DDMMYY dates found | fraction | theory 1 − e^{−N/10⁶} |
|---|---|---|---|
| 10,000 | 355 | 0.97% | 1.00% |
| 100,000 | 3,528 | 9.64% | 9.52% |
| 500,000 | 14,397 | 39.3% | 39.3% |
| 1,000,000 | 23,035 | **62.9%** | 63.2% |

Of all 10⁶ six-digit strings, 631,548 (63.2%) occur in the first million decimals. Eight-digit DDMMYYYY strings (years 1900–2029) occur only 0.94% of the time (447 of 47,580; theory 1.0%).

**(e) Hooks.**
- *The chance that a given six-digit string turns up as early as place 762 is about 0.08%* (computed 1 − e^{−757/10⁶} = 0.076%). *The chance that some six-in-a-row of a single digit turns up that early is about 0.75%.*
- *There's a 63% chance your DDMMYY birthday is somewhere in the first million digits of π.*

**(f) Misconceptions.**
- **"π contains every finite sequence (your PIN, the works of Shakespeare)."** Unproven. It would follow from normality, which is unproven.
- "π's digits are random." They are completely determined; they merely *pass* statistical tests for randomness.
- "Irrational ⇒ normal." False: 0.101001000100001… is irrational and not normal.
- **The Feynman story:** there is no reliable record of Feynman saying this. The earliest known source is Douglas Hofstadter, *Metamagical Themas* (1985), describing *his own* teenage ambition to recite to the six 9s and say "and so on!". Biographer James Gleick reportedly knew of no such Feynman remark (Wikipedia, "Six nines in pi").

**(g) References.** S. Wagon, "Is π normal?", *Math. Intelligencer* 7(3) (1985) 65–67. D. H. Bailey & R. E. Crandall, "On the random character of fundamental constant expansions", *Experimental Math.* 10 (2001) 175–190. D. Hofstadter, *Metamagical Themas* (1985). J. Arndt & C. Haenel, *Pi – Unleashed* (2001).

---

## N6. Two random integers are coprime with probability 6/π²

**(a) Statement.** Choose a, b from {1, …, N}. The probability that gcd(a, b) = 1 tends to
$$\frac{6}{\pi^2}=0.6079271\ldots\qquad(N\to\infty).$$

**(b) Derivation.**
*Heuristic* **[A-level reading]**:
1. For a prime p, P(p divides both) = 1/p², so P(p does not divide both) = 1 − 1/p².
2. Treat different primes as independent:
$$P=\prod_p\left(1-\frac1{p^2}\right).$$
3. *Euler product:* each factor $\frac1{1-p^{-2}}=1+p^{-2}+p^{-4}+\cdots$. Multiplying over all primes and using unique prime factorisation produces every $1/n^2$ exactly once:
$$\prod_p\frac1{1-p^{-2}}=\sum_n\frac1{n^2}=\frac{\pi^2}6.$$
So P = 6/π².

*Rigorous* **[Univ]**: count with inclusion–exclusion (Möbius function):
$$\#\{a,b\le N:\gcd=1\}=\sum_d\mu(d)\lfloor N/d\rfloor^2\sim N^2/\zeta(2).$$

**(c) Diagram.** A 40 × 40 grid of squares (a, b), dark blue if coprime and pale if not. Rays and gaps appear: the rows and columns of 2, 3, … are pale-striped. Explain the striping: everything in a row with an even a and an even b is pale.

**(d) Numbers** (exact counts of ordered pairs):

| N | coprime pairs | fraction | √(6/fraction) |
|---|---|---|---|
| 10 | 63 | 0.63000000 | 3.0860670 |
| 100 | 6,087 | 0.60870000 | 3.1395975 |
| 1,000 | 608,383 | 0.60838300 | 3.1404153 |
| 10,000 | 60,794,971 | 0.60794971 | 3.1415342 |
| 100,000 | 6,079,301,507 | 0.60793015 | 3.1415848 |
| 1,000,000 | 607,927,104,783 | 0.60792710 | **3.1415926460** |

Partial Euler products $\prod_{p\le P}(1-p^{-2})$: 0.75 (P = 2), 0.6667 (3), 0.64 (5), 0.6269 (7), 0.6090 (97), 0.6080 (997).

**(e) Hook.** *Count which pairs of numbers up to a million share no common factor and you can work out π to 7 decimal places: 3.1415926.*

**(f) Misconception.** "Pick a random whole number" has no meaning on its own: there is no uniform distribution on all integers. The statement is about the limit of finite ranges.

**(g) References.** Hardy & Wright, *An Introduction to the Theory of Numbers*, Thm 332. E. Cesàro (1881) proved the result (as noted in Wikipedia, "Coprime integers").

---

## N7. Buffon's needle (1777), and Lazzarini's suspicious 1901 result

**(a) Statement.** Drop a needle of length ℓ onto a floor ruled with parallel lines a distance d apart, with ℓ ≤ d. Then
$$P(\text{needle crosses a line})=\frac{2\ell}{\pi d}.$$

**(b) Derivations.**
*Calculus* **[A-level: integration of sin, uniform distributions]**. Let x be the distance from the needle's centre to the nearest line, uniform on [0, d/2], and θ the acute angle to the lines, uniform on [0, π/2]. The needle crosses iff $x\le\frac\ell2\sin\theta$. So
$$P=\frac{\int_0^{\pi/2}\frac\ell2\sin\theta\,d\theta}{\frac d2\cdot\frac\pi2}=\frac{\ell/2}{\pi d/4}=\frac{2\ell}{\pi d}.$$
*Barbier's "noodle" proof (1860)* **[KS3/GCSE reading; no calculus]**.
1. Bend the needle into any shape (a "noodle"). By linearity of expectation, the *expected number* of crossings is proportional to its length L: E = cL.
2. A circle of diameter d always crosses exactly twice, and its length is πd. So 2 = c·πd, giving c = 2/(πd).
3. For a straight needle with ℓ ≤ d, there is at most one crossing, so P = E = 2ℓ/(πd).

**(c) Diagram.**
- Floorboards (horizontal lines d apart) with 20 needles scattered: crossing ones red, others grey.
- Inset: one needle with x and θ marked.
- Barbier inset: a wiggly noodle and a circle of diameter d touching two lines.

**(d) Lazzarini (1901)** (numbers recomputed). He reported ℓ/d = 5/6, 3,408 tosses and 1,808 crossings, giving
$$\pi\approx\frac{2\cdot\frac56\cdot3408}{1808}=\frac{355}{113}=3.1415929\ldots$$
which is accurate to 2.7 × 10⁻⁷. Why it's suspicious:
- 3408 = 16 × 213 and 1808 = 16 × 113. With ℓ/d = 5/6, the estimate is (5/3)·n/X, and it equals 355/113 exactly when n/X = 213/113.
- The expected number of crossings in 3,408 tosses is 1808.0002, with standard deviation 29.1. So the chance of hitting X = 1808 exactly is 1.37%. One crossing either way would have given 3.14333 (X = 1807) or 3.13986 (X = 1809), errors of about 0.0017.
- An honest experiment of this size has a typical error (standard deviation) of **0.051** in its π estimate. Getting a typical error as small as 2.7 × 10⁻⁷ would need about **1.2 × 10¹⁴ tosses**.
- Conclusion (Badger 1994): almost certainly he chose when to stop, or the numbers, to land on 355/113.

**(e) Hook.** *To match Lazzarini's accuracy honestly you would need about a hundred trillion needle drops. He claimed it with 3,408.*

**(f) Misconception.** "Buffon's needle is a good way to calculate π." It is a lovely *proof* that π governs randomness, but a terrible *method*: the error shrinks only like 1/√N.

**(g) References.** G.-L. Leclerc, Comte de Buffon, *Essai d'arithmétique morale* (1777). M. Lazzarini, *Periodico di Matematica* 4 (1901) 140–143. L. Badger, "Lazzarini's lucky approximation of π", *Math. Magazine* 67 (1994) 83–91. J.-É. Barbier, *J. Math. Pures Appl.* 5 (1860) 273–286.

---

## N8. Monte Carlo darts: error ∝ 1/√N

**(a) Statement.** Throw N random points into the unit square and count the fraction inside the quarter-circle x² + y² ≤ 1. Then 4 × fraction → π. The standard error is
$$\sigma=\frac{\sqrt{\pi(4-\pi)}}{\sqrt N}=\frac{1.6422}{\sqrt N}.$$

**(b) Derivation** **[A-level: binomial distribution]**. Each dart lands inside with probability p = π/4, so the hit count is Binomial(N, p). The estimate 4X/N has variance $16\,p(1-p)/N=\pi(4-\pi)/N$.

**(c) Diagram.** A unit square with a quarter circle (blue) and 1000 dots: inside red, outside grey. Beside it, a log–log plot of error against N with the slope −½ line (orange) and the actual RMS errors (dots).

**(d) Numbers.**
One run (seed 314159):

| N | estimate | error | theory σ |
|---|---|---|---|
| 10² | 3.200000 | +0.058 | 0.164 |
| 10³ | 3.208000 | +0.066 | 0.052 |
| 10⁴ | 3.127200 | −0.014 | 0.016 |
| 10⁵ | 3.151000 | +0.0094 | 0.0052 |
| 10⁶ | 3.141604 | +0.000011 (lucky) | 0.0016 |
| 10⁷ | 3.141192 | −0.00040 | 0.00052 |
| 10⁸ | 3.141934 | +0.00034 | 0.00016 |

RMS error over 200 runs each (seed 2718):

| N | RMS error | theory | RMS × √N |
|---|---|---|---|
| 10² | 0.176 | 0.164 | 1.76 |
| 10³ | 0.0496 | 0.0519 | 1.57 |
| 10⁴ | 0.0167 | 0.0164 | 1.67 |
| 10⁵ | 0.00544 | 0.00519 | 1.72 |
| 10⁶ | 0.00170 | 0.00164 | 1.70 |

**(e) Hook.** *Each extra correct decimal of π costs 100 times as many darts.*

**(f) Misconception.** "A million darts gave 3.14160, so the method is accurate to 5 decimals." That run was lucky; the typical error at N = 10⁶ is 0.0016.

**(g) References.** N. Metropolis & S. Ulam, "The Monte Carlo method", *J. Amer. Statist. Assoc.* 44 (1949) 335–341.

---

## N9. The normal distribution's 1/√(2π)

**(a) Statement.** The standard normal density is $\varphi(x)=\frac{1}{\sqrt{2\pi}}e^{-x^2/2}$. Its peak height is $1/\sqrt{2\pi}=0.398942280401433$.

**(b) Derivation** **[Univ; A-level students use φ but don't derive it]**. Put x = √2·t in A7: $\int e^{-x^2/2}dx=\sqrt2\int e^{-t^2}dt=\sqrt{2\pi}$. The constant makes the total area exactly 1.

**(c) Diagram.** A bell curve with the peak labelled "1/√(2π) = 0.3989", and ±1, ±2, ±3 standard deviations shaded.

**(e) Hook.** *Every bell curve in A-level statistics has π hidden in its height.*

**(f) Misconception.** "π appears because the curve is round." The 1-D curve isn't round. π comes from the 2-D version, which is (A7).

**(g) References.** DfE A-level content N2. Any probability text, e.g. G. Grimmett & D. Welsh, *Probability: An Introduction*.

---

# PART D: SURPRISES

## S1. π in the Mandelbrot set (Dave Boll, 1991)

**(a) Statement.** Iterate $z_{n+1}=z_n^2+c$ from $z_0=0$, and let N(c) be the first n with |z_n| > 2.
- At the "neck" between the main cardioid and the period-2 disc, take $c=-\frac34+\varepsilon i$. Then **ε·N(ε) → π** as ε → 0.
- At the cusp, take $c=\frac14+\varepsilon$ (ε > 0 real). Then **√ε·N(ε) → π**.

**(b) Why, for the cusp** **[A-level: separable differential equation; FM: ∫dx/(a²+x²)]**. Put w = z − ½. Then $w_{n+1}=w_n+w_n^2+\varepsilon$. When ε is tiny, the steps are tiny, so treat n as continuous: $\frac{dw}{dn}=w^2+\varepsilon$. Separate variables:
$$n=\int\frac{dw}{w^2+\varepsilon}=\frac1{\sqrt\varepsilon}\arctan\frac{w}{\sqrt\varepsilon}.$$
As w goes from about −½ (the start) to +∞ (escape), the arctan sweeps from almost −π/2 to π/2, a total of π. So $N\approx\pi/\sqrt\varepsilon$. The π is the half-turn of an arctan, in other words a circle hiding in the dynamics. The −¾ case is similar but needs more work [Univ] (Klebanoff 2001).

**(c) Diagram.** The Mandelbrot set (black on white) with two zoom windows:
1. at −0.75 (the pinch), with a vertical red dotted line of points −0.75 + εi coming down into the pinch;
2. at +0.25 (the cusp), with points approaching along the real axis.

Beside each, print the table, with the digits of π "growing" down the N column.

**(d) Numbers** (computed; the smallest ε values were re-run in 200-bit arithmetic to remove rounding error):

| ε | N for c = −¾ + εi | ε·N | N for c = ¼ + ε (ε as shown) | √ε·N |
|---|---|---|---|---|
| 1 | 3 | 3.0 | 2 (ε = 1) | 2.0 |
| 0.1 | 33 | 3.3 | 30 (ε = 10⁻²) | 3.0 |
| 0.01 | 315 | 3.15 | 312 (ε = 10⁻⁴) | 3.12 |
| 0.001 | 3,143 | 3.143 | 3,140 (ε = 10⁻⁶) | 3.140 |
| 10⁻⁴ | 31,417 | 3.1417 | 31,414 (ε = 10⁻⁸) | 3.1414 |
| 10⁻⁵ | 314,160 | 3.14160 | 314,157 (ε = 10⁻¹⁰) | 3.14157 |
| 10⁻⁶ | 3,141,593 | 3.141593 | 3,141,591 (ε = 10⁻¹²) | 3.141591 |
| 10⁻⁷ | 31,415,927 | 3.1415927 | 31,415,925 (ε = 10⁻¹⁴) | 3.1415925 |

(Ordinary double-precision arithmetic gives the wrong count for c = ¼ + 10⁻¹² (3,141,625), a warning for anyone repeating this on a spreadsheet.)

**(e) Hook.** *Zoom into the Mandelbrot set's narrowest neck and count how long points take to escape: the counts spell out 3, 31, 314, 3141, 31415, …*

**(f) Misconception.** "This is a coincidence of the picture." It is not: π enters through the arctan (half a turn) in the slow passage past a fixed point.

**(g) References.** A. Klebanoff, "π in the Mandelbrot set", *Fractals* 9 (2001) 393–402. D. Boll, posting to sci.math (1991).

---

## S2. Colliding blocks count the digits of π (Galperin 2003)

**(a) Statement.** A small block (mass m) sits between a wall and a big block (mass M = 100ᵏ·m) sliding towards it. All collisions (block–block and block–wall) are perfectly elastic, and there is no friction. The total number of collisions is
$$N=\left\lceil\frac{\pi}{\theta}\right\rceil-1,\qquad\theta=\arctan\sqrt{m/M},$$
which gives the first k + 1 digits of π: 3, 31, 314, 3141, …

**(b) Derivation via a circle in "phase space"** **[A-level Maths/Physics: momentum, energy; GCSE-H circle theorem]**.
1. Use rescaled velocities $x=\sqrt m\,v_1$, $y=\sqrt M\,v_2$. Kinetic energy conservation, $\frac12mv_1^2+\frac12Mv_2^2=E$, becomes $x^2+y^2=2E$: **a circle**.
2. Momentum conservation in a block–block collision, $\sqrt m\,x+\sqrt M\,y=\text{const}$, means a jump along a line of fixed slope $-\sqrt{m/M}$.
3. A wall bounce flips $v_1$, i.e. x → −x: a vertical jump.
4. So the state zig-zags between points on the circle. By the **inscribed angle theorem** (angle at the circumference = half the angle at the centre), each pair of jumps advances the point by an arc of angle 2θ, where tan θ = √(m/M).
5. It stops when there is no room left for another arc: after N = ⌈π/θ⌉ − 1 collisions.
6. With M/m = 100ᵏ, θ = arctan(10⁻ᵏ) ≈ 10⁻ᵏ, so N ≈ π × 10ᵏ.

*Caveat:* N equals the first k + 1 digits of π provided the digits of π right after position k are not a very long string of 9s. Galperin noted this; nobody has proved that no such string ever occurs.

**(c) Diagram.** Two panels.
- *Left:* a wall, a small block "1 kg" and a big block "100 kg" with arrows; a tally "31".
- *Right:* a circle in the (x, y) plane with the zig-zag path. Vertical red segments are wall bounces; slanted blue segments have slope −1/10 for M/m = 100. Mark the equal arcs of 2θ at the centre. For M/m = 100 there are 31 segments.

**(d) Numbers** (simulated: exact fractions up to 100³, floating point beyond; all agree with the formula):

| M/m | collisions |
|---|---|
| 1 | 3 |
| 100 | 31 |
| 100² | 314 |
| 100³ | 3,141 |
| 100⁴ | 31,415 |
| 100⁵ | 314,159 |
| 100⁶ | 3,141,592 |
| 100⁷ | 31,415,926 |

**(e) Hook.** *Slide a 100-kg block at a 1-kg block in front of a wall and count the clacks: 31. Make it 10,000 kg: 314. Physics is counting the digits of π.*

**(f) Misconception.** "It always gives the digits of π." Only if π never has a long run of 9s in the wrong place, which is believed but unproven.

**(g) References.** G. Galperin, "Playing pool with π (the number π from a billiard point of view)", *Regular and Chaotic Dynamics* 8 (2003) 375–394. Popularised by 3Blue1Brown (YouTube, 2019).

---

## S3. Wallis's product inside the hydrogen atom (Friedmann & Hagen 2015)

**(a) Statement.** Estimate the energy of a hydrogen atom state with angular momentum quantum number l by the *variational method*, using a Gaussian-shaped trial wavefunction $r^le^{-\alpha r^2}$. The ratio of this estimate to the exact energy $E=-\frac{1}{2(l+1)^2}$ (atomic units) is
$$\frac{E_{\text{var}}}{E_{\text{exact}}}=\frac{\Gamma(l+2)^2}{(l+\tfrac32)\,\Gamma(l+\tfrac32)^2}.$$
As l → ∞ the trial function becomes exact and the ratio tends to 1. Writing the Gammas out (with n = l + 1), this limit **is** Wallis's product:
$$\pi=\lim_{n\to\infty}\frac{16^n(n!)^4}{(n+\frac12)\,((2n)!)^2}\iff\frac\pi2=\prod\frac{(2k)^2}{(2k-1)(2k+1)}.$$

**(b) Derivation** **[Univ; A-level students can follow the idea]**. I re-derived it with sympy:
1. Minimise $\langle T\rangle+\langle V\rangle$ over α.
2. For l = 0, $E_{\text{var}}=-\frac{4}{3\pi}$ (against the exact −½), a ratio of $\frac{8}{3\pi}=0.8488$.
3. For l = 1, 2, 3, 4, 5 the ratios are $\frac{128}{45\pi}=0.9054$, $\frac{512}{175\pi}=0.9313$, $\frac{32768}{11025\pi}=0.9461$, $\frac{131072}{43659\pi}=0.9556$, $\frac{2097152}{693693\pi}=0.9623$.

Each ratio is a rational number divided by π, i.e. π times a partial Wallis product, creeping up to 1.

**(c) Diagram.** Left: radial probability curves (exact hydrogen, blue; Gaussian trial, orange) for l = 0 and l = 5, showing the fit improving. Right: the ratio E_var/E_exact against l, rising towards 1, each point labelled with its fraction-over-π.

**(e) Hook.** *Two physicists doing a routine quantum calculation on the hydrogen atom found John Wallis's 1656 formula for π falling out.*

**(f) Misconception.** "The hydrogen atom 'contains' π in some mystical way." The π comes from Gaussian integrals (A7) in the trial function; the Wallis product appears in the limit of large angular momentum.

**(g) References.** T. Friedmann & C. R. Hagen, "Quantum mechanical derivation of the Wallis formula for π", *J. Math. Phys.* 56 (2015) 112101.

---

## S4. The "π = 4" staircase paradox, and why it fails

**(a) Statement of the paradox.** Draw a circle of diameter 1 inside a square of side 1 (perimeter 4). "Fold in" the corners repeatedly so the staircase hugs the circle. Every staircase has perimeter exactly 4, and the staircases get as close to the circle as you like. "So π = 4."
**Resolution:** length is **not continuous** under this kind of convergence. A curve can converge to the circle *in position* while its *direction* never does: the staircase is always horizontal or vertical, while the circle's tangent turns smoothly. Arc length is defined by inscribed polygons, whose vertices lie *on* the curve, measured with straight-line (Pythagorean) lengths.

**(b) Explanation** **[GCSE-H: Pythagoras; A-level: arc length idea]**. On each small step, the staircase uses $|\Delta x|+|\Delta y|$ while the circle uses $\approx\sqrt{\Delta x^2+\Delta y^2}$. The ratio of the two never tends to 1 (except where the circle is horizontal or vertical); at 45° it is √2. Summing $|\Delta x|+|\Delta y|$ around the circle always gives 4 × diameter, whatever the step size. Summing the Pythagorean lengths of chords through the *same* points converges to π.

**(c) Diagram.** Four panels: the square, then staircases with 2, 4 and 16 steps per quadrant hugging the circle (orange), each labelled "perimeter = 4". Last panel: zoom on one step, showing the staircase corner (orange) against the chord (green) and the arc (blue), with "√2 ≈ 1.414 × shorter" at 45°.

**(d) Numbers** (r = ½). Staircase with N steps per quadrant, built through points on the circle:

| N | max distance from circle | perimeter of staircase | perimeter of chords through same points |
|---|---|---|---|
| 2 | 0.1124 | 4 | 3.0614675 |
| 4 | 0.0817 | 4 | 3.1214452 |
| 16 | 0.0238 | 4 | 3.1403312 |
| 256 | 0.00153 | 4 | 3.1415877 |
| 1024 | 0.00038 | 4 | 3.14159235 |

(Distances are half of those computed for r = 1.)

**(e) Hook.** *A staircase can get as close to a circle as you like and still be 27% too long.* (4/π = 1.273.)

**(f) Misconception.** "If shapes get closer, their perimeters get closer." False in general: you need the directions (derivatives) to converge too.

**(g) References.** Any analysis text on arc length (e.g. T. Apostol, *Mathematical Analysis*). For a popular account, see the "π = 4" troll-proof discussions; for school use, emphasise the chord definition.

---

## S5. π in other geometries

**(a) Statements.** C/d is constant only in flat (Euclidean) geometry. Here r is the radius measured *within* the surface.
- **Sphere of radius R** (curvature +1/R²): $C=2\pi R\sin(r/R)$, so C/(2r) < π.
- **Hyperbolic plane** (curvature −1): $C=2\pi\sinh r$ and area $=2\pi(\cosh r-1)$, so C/(2r) > π and grows without bound.
- **Taxicab geometry** (distance |Δx| + |Δy|): the "circle" is a diamond, and C/d = 4.
- **The Lᵖ plane** (distance $(|\Delta x|^p+|\Delta y|^p)^{1/p}$): the unit "circle" is $|x|^p+|y|^p=1$. Measure its perimeter in the same metric and let $\pi_p$ = perimeter/2. Then **π_p ≥ π with equality only at p = 2**, π₁ = π_∞ = 4, and $\pi_p=\pi_q$ when 1/p + 1/q = 1.

**(b) Derivations.**
*Sphere* **[A-level: trig]**. A circle of geodesic radius r about the North Pole lies at latitude angle r/R from the pole. Its actual (flat) radius is R sin(r/R), so C = 2πR sin(r/R). Since sin t < t, the ratio C/(2r) is less than π.
*Hyperbolic* **[Univ]**: replace sin by sinh. *Taxicab* **[KS3/GCSE]**: the points at taxicab distance 1 from O form a square rotated 45° with corners (±1, 0) and (0, ±1). Its taxicab perimeter is 4 × 2 = 8 and its diameter is 2.
*Lᵖ* **[Univ]**: $\pi_p=4\int_0^{2^{-1/p}}\left(1+|y'|^p\right)^{1/p}dx$ with $y=(1-x^p)^{1/p}$ (using the 8-fold symmetry).

**(c) Diagrams.**
1. A globe with a circle about the North Pole (red) and its radius drawn along a meridian (blue). Label the equator "C = 2πR, radius (along the surface) = πR/2, so C/d = 2".
2. A Poincaré disc (Escher-style tiling suggestion) with concentric hyperbolic circles, labelled with C/(2r).
3. A taxicab diamond on a grid.
4. A family of Lᵖ unit circles (p = 1 diamond, 1.5, 2 circle, 4, ∞ square), with a graph of π_p against p (log scale for p) showing the minimum at p = 2.

**(d) Numbers.**

*Sphere, R = 1:*

| r | C = 2π sin r | C/(2r) |
|---|---|---|
| 0.01 | 0.062830806 | 3.141540294 |
| 0.1 | 0.62727186 | 3.136359283 |
| 0.5 | 3.0123195 | 3.012319500 |
| π/4 | 4.4428829 | 2.828427125 (= 2√2) |
| 1 | 5.2871181 | 2.643559064 |
| π/2 (equator) | 6.2831853 | **2.000000000** |
| 2 | 5.7132842 | 1.428321058 |
| 3 | 0.88668316 | 0.147780527 |

*On Earth* (R = 6371 km):
- a circle of radius 1 km has C/(2r) = 3.14159264069, falling short of 2πr by 2.6 × 10⁻⁸ km (2.6 cm);
- radius 100 km: C/(2r) = 3.141464, about 26 m short;
- radius 1000 km: C/(2r) = 3.128709, 25.8 km short.

*Hyperbolic (curvature −1):*

| r | C = 2π sinh r | C/(2r) | area/r² |
|---|---|---|---|
| 0.01 | 0.0628329 | 3.141645014 | 3.1416188 |
| 0.1 | 0.62936625 | 3.14683126 | 3.1442115 |
| 1 | 7.3840069 | 3.692003436 | 3.4122763 |
| 2 | 22.788236 | 5.697059006 | 4.3388468 |
| 5 | 466.23252 | 46.62325224 | 18.399667 |
| 10 | 69198.183 | 3459.909149 | 691.919 |

In the Poincaré disc model, a circle of Euclidean radius ρ about the centre has hyperbolic radius 2 artanh ρ:
- ρ = 0.5 → r = 1.0986, C/(2r) = 3.81;
- ρ = 0.9 → r = 2.944, C/(2r) = 10.1;
- ρ = 0.99 → r = 5.293, C/(2r) = 59.1.

This is why Escher's fish in *Circle Limit* I–IV (1958–60) shrink towards the rim: there is "more room" near the edge than Euclidean eyes expect.

*Lᵖ circles:*

| p | π_p | | p | π_p |
|---|---|---|---|---|
| 1 | 4 | | 2.25 | 3.15513471638 |
| 1.1 | 3.75708436728 | | 3 | 3.25976799306 |
| 1.25 | 3.49845680805 | | 4 | 3.39693482363 |
| 1.5 | 3.25976799306 | | 5 | 3.49845680805 |
| 1.8 | 3.15513471638 | | 10 | 3.73396080922 |
| **2** | **3.14159265359** | | 100 | 3.97237164389 |
| ∞ | 4 | | | |

Pairs (1.5, 3), (1.25, 5) and (1.8, 2.25) agree, as conjugate exponents should. Near the minimum: π_{1.9} = 3.14464, π_{2.1} = 3.14409.

**(e) Hooks.**
- *On a globe, a circle around the North Pole through the equator has C/d = 2, not π.*
- *In the world of Escher's Circle Limit prints, C/d is bigger than π and grows without limit.*
- *Of all the ways to measure distance with an Lᵖ ruler, ordinary Euclidean distance gives the smallest possible "π".*

**(f) Misconceptions.**
- "π would be different in a different universe." π is a fixed number. What changes is whether *physical* circles have C/d = π. On curved surfaces, or in curved spacetime, they don't.
- "Taxicab π = 4 proves the staircase (S4)." That's a different metric, not a different π.

**(g) References.** J. Keller & R. Vakil, "π_p, the value of π in ℓ_p", *Amer. Math. Monthly* 116 (2009) 931–935. C. L. Adler & J. Tanton, "π is the minimum value for Pi", *College Math. J.* 31 (2000) 102–106. H. S. M. Coxeter, "The non-Euclidean symmetry of Escher's picture 'Circle Limit III'", *Leonardo* 12 (1979) 19–25. E. F. Krause, *Taxicab Geometry* (1975).

---

## S6. π versus τ

**(a) Statement.** τ = 2π = 6.283185307179586… is the ratio of circumference to *radius*. "π is wrong!" (Palais 2001); *The Tau Manifesto* (Hartl 2010). Tau Day is 28 June.

**(b) The case each way** **[KS3–A-level]**.
- *For τ:* a full turn is τ radians, so a quarter turn is τ/4. Also C = τr, $e^{i\tau}=1$, the period of sin and cos is τ, and the normal density is $\frac{1}{\sqrt{\tau}}e^{-x^2/2}$.
- *For π:* A = πr², $e^{i\pi}=-1$, Σ1/n² = π²/6, the Gaussian integral is √π, and the sphere volume is $\frac43\pi r^3$.
- *Neutral:* A = ½τr² matches the other "½ × constant × square" formulas (½mv², ½kx²).

**(c) Diagram.** A pie chart of a full turn labelled "τ", with a quarter slice labelled τ/4 next to its π-version "π/2". A two-column table of formulas, π-friendly (blue) against τ-friendly (red).

**(e) Hook.** *Some mathematicians argue that we picked the wrong circle constant 300 years ago.*

**(f) Misconception.** "τ is a different number with different properties." It's just 2π. The debate is about notation and teaching, not mathematics.

**(g) References.** R. Palais, "π is wrong!", *Math. Intelligencer* 23(3) (2001) 7–8. M. Hartl, *The Tau Manifesto* (2010, tauday.com).

---

# PART E: PHYSICS (why π appears, each time)

**One idea covers most of this part.** π enters physics in three ways:
1. **Rotation and oscillation.** One full cycle is 2π radians (P1–P4, P6).
2. **Spreading in 3-D.** A sphere has area 4πr², so anything spreading out evenly from a point gets diluted by 4πr² (P5, P7, P8, P9).
3. **Gaussian integrals or counting round regions** (P6, P8).

Physics boxes should say which of the three is at work.

## P1. The pendulum: T = 2π√(L/g), and the exact period via the AGM

**(a) Statement.**
- For small swings, $T_0=2\pi\sqrt{L/g}$.
- For amplitude θ₀ the exact period is
$$T=\frac{T_0}{\mathrm{AGM}\!\left(1,\cos\frac{\theta_0}{2}\right)}=\frac{2}{\pi}K\!\left(\sin\tfrac{\theta_0}2\right)T_0,$$
where K is the complete elliptic integral of the first kind and the AGM is the arithmetic-geometric mean (A11).

**(b) Derivation.**
*Small angles* **[A-level Maths E2 and FM I7; A-level Physics SHM]**:
1. The torque equation is $\ddot\theta=-\frac gL\sin\theta\approx-\frac gL\theta$ (using sin θ ≈ θ in radians).
2. The solution is $\theta=\theta_0\cos\omega t$ with $\omega=\sqrt{g/L}$.
3. *Why 2π:* the motion is the shadow of a point going round a circle at angular speed ω (the "phase circle"). One swing there-and-back is one full turn of that point, 2π radians, so $T=2\pi/\omega$.

*Exact period* **[Univ]**:
- Energy conservation gives $T=4\sqrt{\frac{L}{2g}}\int_0^{\theta_0}\frac{d\theta}{\sqrt{\cos\theta-\cos\theta_0}}$.
- The substitution $\sin\frac\theta2=\sin\frac{\theta_0}{2}\sin\phi$ turns this into $4\sqrt{L/g}\,K(k)$ with $k=\sin\frac{\theta_0}2$.
- Gauss's AGM formula (A11) then gives the AGM form.

**(c) Diagram.**
- A pendulum with the swing arc, and beside it a circle whose rotating radius (red) casts a shadow (blue) that moves exactly like the bob. This is "SHM = circular motion seen edge-on".
- Second panel: a graph of T/T₀ against amplitude (0–180°), with the small-angle line at 1 and the approximation 1 + θ₀²/16 dashed.

**(d) Numbers** (computed by the AGM, by 2K/π, and checked by direct numerical integration at 90°):

| amplitude θ₀ | T/T₀ exact | 1 + θ₀²/16 |
|---|---|---|
| 1° | 1.000019039 | 1.000019 |
| 5° | 1.000476172 | 1.000476 |
| 10° | 1.001907188 | 1.001904 |
| 20° | 1.007669026 | 1.007615 |
| 30° | 1.017408798 | 1.017135 |
| 45° | 1.039973343 | 1.038553 |
| 60° | 1.073182007 | 1.068539 |
| 90° | 1.180340599 | 1.154213 |
| 120° | 1.372880501 | 1.274156 |
| 150° | 1.762203730 | 1.428368 |
| 170° | 2.439362720 | 1.550215 |
| 179° | 3.901065160 | 1.610015 |

AGM steps for 90°:

| step | a_n | b_n |
|---|---|---|
| 0 | 1 | 0.7071067811865475 |
| 1 | 0.8535533905932738 | 0.8408964152537145 |
| 2 | 0.8472249029234942 | 0.8472012667468915 |
| 3 | 0.8472130848351928 | 0.8472130847527654 |
| 4 | 0.8472130847939791 | 0.8472130847939791 |

The limit is 0.8472130847939791, so T/T₀ = 1/0.8472130848 = 1.1803406.

Further checks with standard gravity g = 9.80665 m s⁻²:
- a 1 m pendulum has T₀ = 2.0064093 s;
- the "seconds pendulum" (T₀ = 2 s, so each swing takes 1 s) has length g/π² = 0.99362139 m.

**(e) Hooks.**
- *A pendulum 1 metre long ticks almost exactly once a second. That's why g ≈ π² in SI units (9.80665 against 9.869604): in the 1790s the seconds pendulum was one of the candidate definitions of the metre.*
- *Swing a pendulum out to 90° and it runs 18% slow compared with the textbook formula.*

**(f) Misconceptions.**
- "T = 2π√(L/g) is exact." It is the small-angle limit; at 20° it is already 0.77% out.
- "The 2π is there because the bob moves in a circle." It moves on an arc. The 2π belongs to the *phase*: a full cycle is a full turn.

**(g) References.** DfE A-level Physics content (DFE-00356-2014), "oscillations: simple harmonic motion". Almkvist & Berndt (1988), op. cit. (G7).

---

## P2. Circular motion: ω = 2πf

**(a) Statement.** For uniform circular motion with period T and frequency f = 1/T:
$$\omega=\frac{2\pi}{T}=2\pi f\ \ \text{(rad/s)},\qquad v=\omega r=\frac{2\pi r}{T},\qquad a=\frac{v^2}{r}=\omega^2r.$$

**(b) Derivation** **[GCSE-F idea: speed = distance/time; A-level Physics: radian measure, a = v²/r]**. One revolution covers 2π radians, and the arc length is 2πr. Divide by the time for one revolution. The π is simply the circle.

**(c) Diagram.** A wheel with a marked point, the velocity vector tangent to the wheel (blue) and the acceleration vector pointing to the centre (red), labelled "angle swept per second = 2πf".

**(d) Numbers.** Earth's orbital speed is 2π × 1 au / sidereal year = 2π × 149,597,870,700 m / (365.256363 × 86,400 s) = **29,784.7 m s⁻¹** (computed), about 107,000 km/h.

**(e) Hook.** *Sitting still, you are moving round the Sun at nearly 30 km per second: one circumference, 2π au, every year.*

**(f) Misconception.** Mixing up f (cycles per second, Hz) and ω (radians per second): they differ by a factor of 2π.

**(g) References.** DfE A-level Physics content, "circular motion". DfE A-level Maths content E1 (radians).

---

## P3. Kepler's third law for a circular orbit: T² = 4π²a³/(GM)

**(a) Statement.** For a small body in a circular orbit of radius a about a mass M:
$$T^2=\frac{4\pi^2}{GM}\,a^3.$$
For an elliptical orbit, use the semi-major axis a and replace M by M + m.

**(b) Derivation** **[A-level Maths/Physics]**. Gravity supplies the centripetal force:
$$\frac{GMm}{a^2}=m\omega^2a=m\left(\frac{2\pi}{T}\right)^2a\ \Longrightarrow\ T^2=\frac{4\pi^2a^3}{GM}.$$
The 4π² is the (2π)² from "one orbit = 2π radians".

**(c) Diagram.** The Sun and four planets on circular orbits, plus a log–log plot of T against a for the eight planets: a straight line of slope 3/2. Annotate one orbit with "2π a" along its length.

**(d) Numbers.** With GM_⊙ = 1.32712440041 × 10²⁰ m³ s⁻² (JPL ephemeris value; IAU 2015 nominal value 1.3271244 × 10²⁰) and a = 1 au = 149,597,870,700 m (exact by definition), T = 31,558,196 s = **365.2569 days** (computed). The measured sidereal year is 365.25636 days; the tiny difference comes from Earth's own mass and its slightly elliptical orbit.

**(e) Hook.** *Kepler found T² ∝ a³ by staring at Tycho's data for years. Newton's law plus a 2π for "once round" gives the constant: 4π²/GM.*

**(f) Misconception.** "Kepler's third law is exact for any orbit with M alone." Strictly it is $T^2=4\pi^2a^3/(G(M+m))$.

**(g) References.** IAU 2015 Resolution B3 (nominal solar parameters). Any A-level Physics text (gravitational fields).

---

## P4. Waves: k = 2π/λ, ω = 2πf

**(a) Statement.** A travelling sine wave is $y=A\sin(kx-\omega t)$ with wavenumber $k=2\pi/\lambda$ and angular frequency $\omega=2\pi f$. Its speed is $v=f\lambda=\omega/k$.

**(b) Derivation** **[A-level Maths: periodicity of sin is 2π; A-level Physics: waves]**. sin repeats every 2π radians. For the wave to repeat every λ in space, we need $k\lambda=2\pi$; to repeat every period T in time, we need $\omega T=2\pi$.

**(c) Diagram.** One wavelength of a sine wave, with a "phase wheel" above it turning one full revolution (2π) as you move one λ along.

**(d) Numbers.** Green light at λ = 500 nm has k = 2π/λ = 1.25664 × 10⁷ rad m⁻¹ (computed).

**(e) Hook.** *Every wave carries a hidden circle: moving one wavelength along a wave turns its "phase wheel" exactly once.*

**(f) Misconception.** "k is the number of waves per metre." That is 1/λ (the spectroscopists' wavenumber). k counts *radians* per metre, 2π times as many.

**(g) References.** DfE A-level Physics content, "waves". R. P. Feynman et al., *The Feynman Lectures on Physics*, vol. I (chapters on waves).

---

## P5. Coulomb's law, Gauss's law, and why 4π; μ₀ before and after 2019

**(a) Statements.**
- Coulomb's law in SI: $F=\dfrac{1}{4\pi\varepsilon_0}\dfrac{q_1q_2}{r^2}$. Gauss's law: $\oint\mathbf E\cdot d\mathbf A=Q/\varepsilon_0$, i.e. $\nabla\cdot\mathbf E=\rho/\varepsilon_0$.
- Newtonian gravity: $g=GM/r^2$, with $\oint\mathbf g\cdot d\mathbf A=-4\pi GM$.
- SI electromagnetic constants:
  - **Before 20 May 2019**, $\mu_0=4\pi\times10^{-7}$ N A⁻² *exactly*, by the old definition of the ampere.
  - **Since the 2019 SI redefinition** (with e, h, c and k fixed exactly), μ₀ is a *measured* quantity, tied to the fine-structure constant: $\mu_0=2\alpha h/(e^2c)$.
  - CODATA 2022: **μ₀ = 1.25663706127(20) × 10⁻⁶ N A⁻²**, so $\mu_0/(4\pi\times10^{-7})=0.99999999987(16)$.
  - The old exact value was 4π × 10⁻⁷ = 1.25663706144 × 10⁻⁶.

**(b) Why 4π** **[A-level Physics: fields; GCSE-F: area of a sphere]**.
1. Field lines from a point charge spread out evenly over spheres. A sphere of radius r has area 4πr².
2. Gauss's law (total "flux" = Q/ε₀) says the field on that sphere is $E=\frac{Q}{\varepsilon_0\cdot4\pi r^2}$. Hence the 1/r² *and* the 4π together.
3. **"Rationalised" units** (Heaviside, 1880s) deliberately put the 4π into Coulomb's law so that it *disappears* from Maxwell's equations (∇·E = ρ/ε₀), where the more fundamental physics lives.
4. In the older Gaussian (cgs) system it is the other way round: $F=q_1q_2/r^2$ but $\nabla\cdot\mathbf E=4\pi\rho$.

The 4π never goes away; you only choose where to put it.

**(c) Diagram.** A point charge (red) at the centre of two transparent concentric spheres of radius r and 2r, with the same number of field lines piercing each. Label "area 4πr²" and "area 4π(2r)² = 4× bigger, so field ¼ as strong".

**(d) Numbers** (computed from CODATA 2022 α = 7.2973525643 × 10⁻³ and the exact SI constants):
- μ₀ = 2αh/(e²c) = 1.25663706126 × 10⁻⁶. (My last digit differs from CODATA's 1.25663706127 only because I used α to 11 significant figures.)
- ε₀ = 1/(μ₀c²) = 8.85418781884 × 10⁻¹² F m⁻¹.
- 1/(4πε₀) = 8.98755178613 × 10⁹ N m² C⁻².

**(e) Hook.** *The 4π in Coulomb's law is the surface area of a sphere, the same 4πr² that Archimedes found.*

**(f) Misconceptions.**
- "μ₀ = 4π × 10⁻⁷ exactly." True only before 20 May 2019. Today it is measured, and agrees with 4π × 10⁻⁷ to about 1 part in 10¹⁰.
- "The 4π is a fundamental mystery." It is a bookkeeping choice about where to put the sphere's area.

**(g) References.** CODATA 2022: P. J. Mohr et al., *Rev. Mod. Phys.* 97 (2025) 025002 and NIST SP 961. BIPM, *SI Brochure*, 9th ed. (2019). J. D. Jackson, *Classical Electrodynamics*, appendix on units.

---

## P6. ħ = h/2π and Heisenberg's Δx·Δp ≥ ħ/2

**(a) Statements.**
- $\hbar=h/2\pi=1.054571817\ldots\times10^{-34}$ J s. This is exact in the SI because h = 6.62607015 × 10⁻³⁴ J s exactly; computed: 1.05457181765 × 10⁻³⁴.
- Heisenberg: $\Delta x\,\Delta p\ge\hbar/2$.

**(b) Why 2π** **[A-level Physics: photons, E = hf; Univ]**.
- Planck's h links energy to *frequency in cycles per second*: E = hf.
- Physicists usually use angular frequency ω = 2πf (radians per second), so E = ħω and likewise p = ħk.
- The uncertainty relation comes from Fourier analysis: a wave packet confined to width Δx needs a spread of wavenumbers Δk ≥ 1/(2Δx) (with equality for a Gaussian, A7). Multiplying by ħ gives the momentum spread. The π enters through 2π radians per cycle, and through the Gaussian.

**(c) Diagram.** Two wave packets: a narrow one (short Δx) built from many wavelengths (wide Δk, shown as a broad spectrum bar) and a wide one built from few. A seesaw icon: "squeeze one, the other spreads".

**(d) Numbers.** An electron confined to Δx = 0.1 nm (about an atom's size) has Δp ≥ ħ/(2Δx) = 5.27 × 10⁻²⁵ kg m s⁻¹. With mₑ = 9.1093837139 × 10⁻³¹ kg, that is Δv ≥ 5.79 × 10⁵ m s⁻¹ (computed).

**(e) Hook.** *"h-bar" is just Planck's constant shared out over the 2π radians of one turn.*

**(f) Misconceptions.**
- "The uncertainty principle is about clumsy measurements." It is a property of waves (Fourier analysis).
- "ħ is a different constant from h." Same physics, counted per radian rather than per cycle.

**(g) References.** CODATA 2022 (above). D. J. Griffiths, *Introduction to Quantum Mechanics*.

---

## P7. Einstein's field equations: 8πG/c⁴

**(a) Statement.**
$$G_{\mu\nu}+\Lambda g_{\mu\nu}=\frac{8\pi G}{c^4}T_{\mu\nu},\qquad \frac{8\pi G}{c^4}=2.07665\times10^{-43}\ \mathrm{N^{-1}}\ \text{(computed with CODATA }G=6.67430\times10^{-11})$$

**(b) Why 8π** **[Univ; A-level reading]**. The coefficient is fixed by demanding that weak, slow gravity reproduces Newton's law.
1. Newton in Gauss's-law form is $\nabla^2\Phi=4\pi G\rho$. The 4π is the sphere's area, as in P5.
2. In Einstein's theory, for weak fields $g_{00}\approx-(1+2\Phi/c^2)$, and the 00-component of the field equations reduces to $\nabla^2\Phi=\frac{\kappa c^4}{2}\rho$.
3. Matching the two forces $\kappa=8\pi G/c^4$. The extra factor 2 comes from the "2Φ" in the metric.

**(c) Diagram.** The classic rubber-sheet picture, but annotated with a sphere around the mass and "4πr²" on its surface, an arrow "× 2 (from geometry)" and the result "8π".

**(d) Numbers.** 8πG/c⁴ = 2.07665 × 10⁻⁴³ s² m⁻¹ kg⁻¹ (= 1/N). It is tiny, which is why spacetime is so stiff: it takes a star to bend it noticeably.

**(e) Hook.** *Einstein's equation for the shape of the universe contains the same 4π as the surface of an orange, doubled.*

**(f) Misconception.** "The 8π comes from some deep circle in spacetime." It is inherited from Newton's 4πG via Gauss's law.

**(g) References.** S. Carroll, *Spacetime and Geometry* (2004), ch. 4. B. Schutz, *A First Course in General Relativity*.

---

## P8. The Stefan–Boltzmann constant: σ = 2π⁵k⁴/(15c²h³)

**(a) Statement.** A black body radiates power per unit area σT⁴, with
$$\sigma=\frac{2\pi^5k^4}{15c^2h^3}=5.670374419\ldots\times10^{-8}\ \mathrm{W\,m^{-2}\,K^{-4}}.$$
Since 2019 this is **exact** in the SI, because k, h and c are all defined exactly. Computed: 5.67037441918 × 10⁻⁸.

**(b) Where the five π's come from** **[Univ; A-level Physics students can follow the outline]**.
1. *Counting modes:* standing waves in a box with frequency below ν fill a ball in "frequency space". The shell between ν and ν + dν has volume 4πν²dν, which with 2 polarisations gives $\frac{8\pi\nu^2}{c^3}d\nu$ modes per unit volume. That is a sphere's area again.
2. *Planck's average energy per mode*, integrated over all frequencies: $\int_0^\infty\frac{x^3}{e^x-1}dx=\frac{\pi^4}{15}=6\zeta(4)$ (computed: 6.49393940226683 both ways). That is ζ(4) from A6.
3. *Escaping through a surface:* averaging cos θ over a hemisphere of directions gives flux = (c/4) × energy density.

Put together: $u=\frac{8\pi^5k^4}{15h^3c^3}T^4$ and $\sigma=\frac c4\cdot\frac{8\pi^5k^4}{15h^3c^3}=\frac{2\pi^5k^4}{15c^2h^3}$.

**(c) Diagram.** Three linked boxes: (1) a sphere in frequency space ("4πν²"); (2) the Planck curve with the area under it labelled "π⁴/15"; (3) a hemisphere of rays leaving a hot surface ("÷4").

**(e) Hook.** *How brightly the Sun shines depends on π⁵: one π from counting light waves in a sphere and four from adding up 1/n⁴, the sum Euler solved.*

**(f) Misconception.** "σ is a measured constant." Since 2019 it is calculated exactly from defined constants.

**(g) References.** CODATA 2022 (lists σ as exact). M. Planck, *The Theory of Heat Radiation* (1914 transl.). Any statistical-mechanics text (e.g. F. Reif).

---

## P9. Stokes' drag: F = 6πηrv

**(a) Statement.** A small sphere of radius r moving slowly (Reynolds number ≪ 1) through a fluid of viscosity η feels drag F = 6πηrv (Stokes 1851).

**(b) Why 6π** **[Univ; A-level Physics reading]**. Solve the slow-flow (Stokes) equations around the sphere and add up the forces over its surface (area 4πr²):
- the **pressure** difference front-to-back contributes 2πηrv;
- the **viscous shear** (friction) contributes 4πηrv;
- total 6πηrv.

The π comes from integrating over the sphere.

**(c) Diagram.** A sphere in a flow with streamlines; front and back shaded for pressure (blue/red), and small tangential arrows around the surface for shear. Show a pie: "⅓ pressure, ⅔ friction".

**(d) Numbers** (computed; η_air = 1.81 × 10⁻⁵ Pa s at about 20 °C, ρ_air = 1.2 kg m⁻³, g = 9.81 m s⁻²). A water droplet of radius 10 μm (fog or cloud) reaches terminal speed $v=\frac{2(\rho_w-\rho_a)gr^2}{9\eta}$ = **0.0120 m s⁻¹** (1.2 cm per second). The Reynolds number is 0.016, so Stokes' law applies. Check: drag 6πηrv = 4.10 × 10⁻¹¹ N equals weight minus buoyancy, 4.10 × 10⁻¹¹ N ✓.

**(e) Hooks.**
- *Clouds float because Stokes' 6π makes tiny droplets fall at only about a centimetre per second.*
- *Millikan's oil-drop experiment used Stokes' law to find the size of each drop, a key step in measuring the electron's charge.*

**(f) Misconception.** "F = 6πηrv works for footballs." It holds only at very low Reynolds number (tiny, slow objects or very viscous fluids).

**(g) References.** G. G. Stokes, "On the effect of the internal friction of fluids on the motion of pendulums", *Trans. Camb. Phil. Soc.* 9 (1851) 8–106. G. K. Batchelor, *An Introduction to Fluid Dynamics* (1967), chapter on flow at small Reynolds number.

---

## P10. Eratosthenes measures the Earth (c. 240 BC)

**(a) Statement.** At noon on midsummer's day the Sun was (reportedly) overhead at Syene (Aswan), while at Alexandria a vertical gnomon cast a shadow at 1/50 of a full circle (7.2°). Taking Alexandria–Syene as 5000 stadia gives a circumference of 50 × 5000 = **250,000 stadia** (a later figure is 252,000).

**(b) Derivation** **[KS3/GCSE-F: alternate angles, arc length as a fraction of the circumference]**. The Sun's rays are parallel. The shadow angle at Alexandria equals the angle at Earth's centre between the two towns (alternate angles). The arc is to the circumference as 7.2° is to 360°, i.e. 1/50.

**(c) Diagram.** A cross-section of the Earth with two radii (Syene and Alexandria) meeting at the centre at 7.2° (red). Parallel yellow sunrays; a vertical well at Syene with no shadow; a gnomon at Alexandria with a 7.2° shadow. The arc is labelled "5000 stadia".

**(d) Numbers.** The answer depends on the unknown length of his stadion (computed):

| stadion | 250,000 stadia | 252,000 stadia |
|---|---|---|
| 157.5 m | 39,375 km | 39,690 km |
| 166.7 m | 41,675 km | 42,008 km |
| 176.4 m | 44,100 km | 44,453 km |
| 185 m | 46,250 km | 46,620 km |

The modern meridian circumference is 40,007.86 km and the equatorial circumference 40,075.02 km (computed from WGS84). Depending on the stadion, his error lies between about −1.6% and +15.6%.

**(e) Hook.** *With a stick, a shadow and 1/50 of a circle, Eratosthenes measured the whole planet about 2,250 years ago.*

**(f) Misconceptions.**
- "He was accurate to 1%." That depends entirely on which stadion you assume, and nobody knows which he used.
- In addition, Syene is not exactly on the Tropic nor due south of Alexandria. The method is brilliant; the precision claim is not established.

**(g) References.** Cleomedes, *On the Circular Motions of the Celestial Bodies* I.7 (our main ancient source). J. Dutka, "Eratosthenes' measurement of the Earth reconsidered", *Arch. Hist. Exact Sci.* 46 (1993) 55–66.

---

## P11. How many digits of π does anyone need? (NASA JPL's "15 decimals")

**(a) Statement.** JPL's highest-accuracy interplanetary navigation uses π to 15 decimals: 3.141592653589793 (Marc Rayman, JPL, 2016; updated 4 March 2026). The error in that value is π − 3.141592653589793 = **2.3846 × 10⁻¹⁶** (computed; rounding and truncation agree here because the 16th decimal is 2).

**(b) The calculation** **[KS3/GCSE-F: C = 2πr and error = 2r × error in π; standard form]**. If π is replaced by π̃, the circumference error is $\Delta C=2r\,|\pi-\tilde\pi|$.

**(c) Diagram.**
- A huge circle centred on Earth, passing through Voyager 1. Beside it, a magnified "error" bar the width of a fingertip (1.2 cm).
- Second panel: the observable universe as a circle, with a hydrogen atom drawn at the "error" scale.

**(d) Numbers (all recomputed):**

| radius | circumference | error with 15 decimals |
|---|---|---|
| Voyager 1, **1 light-day** = 2.5902068 × 10¹³ m (reached 18 Nov 2026 per NASA; 16.09 billion miles; 173.14 au) | 1.627475 × 10¹⁴ m | **1.24 cm (0.49 in)** |
| JPL 2016 text: 12.5 billion miles | 1.26398 × 10¹⁴ m | 0.96 cm (0.38 in) |
| JPL 2026 text: 20 billion miles (rounded up) | 2.02236 × 10¹⁴ m | 1.53 cm (0.60 in) |
| Earth, equatorial radius 6,378,137 m | 40,075,017 m | 3.0 × 10⁻⁹ m (3 nm, molecule-sized) |

*Observable universe to the width of a hydrogen atom.* Take the comoving radius 46 × 10⁹ light-years = 4.35 × 10²⁶ m, circumference 2.73 × 10²⁷ m, and a hydrogen atom of width 2a₀ = 1.058 × 10⁻¹⁰ m (CODATA 2022 Bohr radius a₀ = 5.29177210544 × 10⁻¹¹ m).

| decimals of π | error (rounded π) | error (truncated π) |
|---|---|---|
| 35 | 3.6 × 10⁻⁹ m | 3.6 × 10⁻⁹ m |
| 36 | 1.7 × 10⁻¹⁰ m (bigger than the atom) | 1.7 × 10⁻¹⁰ m |
| **37** | **2.5 × 10⁻¹² m** ✓ | **8.5 × 10⁻¹¹ m** ✓ |
| 38 | 2.5 × 10⁻¹² m | 6.2 × 10⁻¹² m |

So **37 decimals** are needed and enough, whichever way you round. This agrees with JPL. With R = 46.5 × 10⁹ ly the answer is still 37.

**(e) Hook.** *Thirty-seven decimal places of π would give the circumference of the observable universe to within the width of one hydrogen atom. The record calculation has 314 trillion.*

**(f) Misconception and erratum.** The widely quoted 2016 JPL figure says 15 decimals give "1.5 inches" of error for a circle of radius 12.5 billion miles. The true error is **0.38 inch (0.96 cm)**. The 1.5-inch figure matches the crude bound "error < 10⁻¹⁵" (25 × 10⁹ miles × 10⁻¹⁵ = 1.58 inches), not the actual error of 2.4 × 10⁻¹⁶. JPL's 2026 update (radius rounded to 20 billion miles, error "about 1.5 cm") is correct; I recomputed 1.53 cm.

**(g) References.** M. Rayman, "How many decimals of pi do we really need?", NASA/JPL Edu (2016; updated 4 March 2026). The 2016 wording is as quoted by Daring Fireball, 18 March 2016. NASA Science, "Voyager 1: what is a light-day?" (Nov 2026).

---

# PART F: CURRICULUM MAP (England): which tag goes on which box

**Sources (all DfE, checked against the PDFs on gov.uk in Dec 2026):**
1. *Mathematics programmes of study: key stage 3*, Sept 2013 (DFE-00179-2013).
2. *GCSE mathematics: subject content and assessment objectives*, Nov 2013 (DFE-00233-2013). Standard type = all students; *underlined* = assessed on both tiers; **bold** = Higher tier only. Item numbers below follow the DfE section order; exam boards label them N8, G17 and so on.
3. *Mathematics AS and A level content*, April 2016 (DFE-00706-2014). AS content is printed in [square brackets].
4. *Further mathematics AS and A level content*, April 2016 (DFE-00707-2014). Sections A–I are the compulsory core (about 50%); the rest is board options.
5. *GCE AS and A level subject content for biology, chemistry, physics and psychology*, April 2014 (DFE-00356-2014), physics appendix (for physics boxes).
6. Primary context: *Mathematics programmes of study: key stages 1 and 2* (Year 6: "illustrate and name parts of circles, including radius, diameter and circumference and know that the diameter is twice the radius").

## F1. Where the π-related content sits

| Topic in this book | KS3 | GCSE | A-level Maths | Further Maths core | Exact DfE wording / code |
|---|---|---|---|---|---|
| Circle vocabulary (radius, diameter, circumference) | ✓ | ✓ | | | Y6; KS3 "derive and illustrate properties of … circles"; GCSE Geometry 9 (tangent, arc, sector, segment underlined) |
| C = 2πr = πd, A = πr² | ✓ | ✓ (both tiers) | | | KS3 "perimeters of 2-D shapes (including circles), areas of circles and composite shapes"; GCSE Geometry 17 ("know the formulae") |
| Exact answers in terms of π | | ✓ (both tiers, underlined) | | | GCSE Number 8: "calculate exactly with fractions, **surds** and multiples of π" |
| Cylinders (prisms) | ✓ | ✓ | | | KS3 "volume of … prisms (including cylinders)"; GCSE Geometry 16 |
| Sphere, cone, pyramid surface area and volume | properties only | ✓ (both tiers, underlined; formulae given in the exam) | | volumes of revolution (E2) | GCSE Geometry 17; appendix: 4πr², ⁴⁄₃πr³, πrl, ⅓πr²h "can be given in the exam" |
| Arc length and sector area (degrees) | | ✓ (both tiers, underlined) | | | GCSE Geometry 18 |
| Arc length and sector area in **radians** | | | ✓ (A-level, not AS) | | A-level E1 "work with radian measure, including use for arc length and area of sector" |
| Circle theorems (used in S2 and G11) | | **Higher** | [AS] used in circle geometry | | GCSE Geometry 10 (bold); A-level C2 |
| Equation of a circle | | **Higher** (centre origin) | [AS] (x−a)²+(y−b)²=r² | | GCSE Algebra 16 (bold); A-level C2 |
| Trig graphs and the unit circle | | **Higher** (degrees) | [AS] graphs; radians and exact values (A-level) | | GCSE Algebra 12 (bold); A-level E3 |
| Small-angle approximations sin θ ≈ θ | | | ✓ | | A-level E2 |
| d/dx sin x from first principles | | | ✓ | | A-level G1 |
| Similarity (C/d constant, G1) | ✓ | ✓; area/volume ratios **Higher** | | | KS3 "construct similar shapes by enlargement"; GCSE Geometry 19 |
| Pythagoras (Liu Hui, Kochański, Ramanujan constructions) | ✓ | ✓ | | | KS3; GCSE Geometry 6, 20 |
| Constructions (straightedge and compasses) | ✓ | ✓ | | | KS3 "standard ruler and compass constructions"; GCSE Geometry 2 |
| Surds; rationals vs irrationals | "distinguish between exact representations of roots and their decimal approximations"; "appreciate the infinite nature of the sets of integers, real and rational numbers" | **Higher** surds | [AS] B2 surds; **proof of irrationality of √2** (A-level A1) | proof by induction (A1) | Niven's proof (N1) builds on A-level A1 "proof by contradiction (including proof of the irrationality of √2 …)" |
| Sequences; geometric series | ✓ | ✓ (geometric progressions underlined) | sum to infinity, |r| < 1 (D5); sigma notation (D3) | method of differences (D4) | used in A1, A13 |
| Binomial expansion for rational n | | | ✓ (D1) | | Wallis and Stirling context |
| Iteration x_{n+1} = f(x_n) | | **Higher** ("general iterative processes") | ✓ (D2, I2) | | Mandelbrot (S1), AGM (A11) |
| Integration, by parts and substitution | | | ✓ H5 (reduction formulae **excluded**) | improper integrals (E1); ∫(a²+x²)⁻¹ (E6) | Leibniz series (A1) at FM; Wallis via reduction formula = FM-opt |
| Inverse trig functions | | | [definitions] E4 | differentiate (E5) | arctan in A1–A3 |
| Trapezium rule | | | ✓ I3 | | numerical π from ∫4/(1+x²) |
| Complex numbers, de Moivre, e^{iθ}, roots of unity | | | | ✓ B5–B11 | Machin (A2), Basel proof (A5), Euler's formula (A9) |
| Maclaurin series | | | | ✓ D5–D6 | A9 |
| Polar coordinates; area enclosed by a polar curve | | | | ✓ G1–G3 | Gaussian integral (A7) as a stretch |
| Hyperbolic functions | | | | ✓ H1–H5 | hyperbolic circles (S5) |
| Simple harmonic motion ẍ = −ω²x | | | | ✓ I7 | pendulum (P1) |
| Probability from experiments, relative frequency | ✓ | ✓ (empirical samples tend to theory, underlined) | | | GCSE Probability 5 (Buffon, Monte Carlo) |
| Binomial and Normal distributions | | | ✓ [N1]; Normal N2 | | Monte Carlo error (N8), 1/√(2π) (N9) |
| Hypothesis testing | | | ✓ O1–O3 | | chi-square (N5) is *not* in the DfE A-level core; boards vary |
| Circular motion, radians, ω; SHM; inverse-square fields; photons | | | A-level **Physics**: "radian measure of angle and angular velocity", "F = mv²/r = mrω²", "a = −ω²x … x = A cos ωt", "inverse square field for point (or spherical) masses / charges", "photon model" | | Physics content (DFE-00356-2014), items 39, 44, 45 |
| Continued fractions, transcendence, normality, BBP, ζ-functions, elliptic integrals | | | | | **[Univ]** (readable from A-level) |

## F2. Suggested tag for every topic in this file

| Topic | Tag(s) |
|---|---|
| G1 C/d constant | KS3 (idea) → GCSE-H (similarity) → A-level (exhaustion, reading) |
| G2 rings and slices | KS3 (pictures); A-level (integral) |
| G3 Archimedes' polygons | GCSE-H (numbers); A-level (trig proof of recurrences) |
| G4 Liu Hui | GCSE-H |
| G5 Viète | A-level |
| G6 sphere, cone, hat-box, torus | GCSE-F/H (formulae); A-level (dV/dr); FM/FM-opt (revolution, Pappus) |
| G7 ellipse | GCSE-H (area by stretch); Univ (perimeter) |
| G8 Gauss circle | GCSE-H (bound); Univ (exponents) |
| G9 packing | GCSE-H |
| G10 squaring the circle | A-level reading; Univ |
| G11 Kochański and Ramanujan constructions | GCSE-H |
| G12 radians | GCSE-F (degrees); A-level (radians) |
| G13 unit circle | GCSE-H; A-level |
| A1 Leibniz–Madhava | A-level (geometric series); FM (∫1/(1+x²)) |
| A2 Machin | A-level (tan addition); FM (complex) |
| A3 Euler arctan | KS3/GCSE (grid proof); A-level |
| A4 Wallis, Brouncker | FM-opt / Univ |
| A5 Basel | A-level reading (Euler); FM (cot² proof) |
| A6 ζ(4) | A-level reading; Univ |
| A7 Gaussian integral | Univ (FM-stretch) |
| A8 Stirling | Univ |
| A9 Euler's formula, roots of unity | FM |
| A10 Fourier square wave | Univ (FM-stretch) |
| A11 AGM | Univ (A-level can run it) |
| A12 Ramanujan and Chudnovsky | Univ (KS3 can admire it) |
| A13 BBP | Univ (FM can follow) |
| A14 spigots | A-level reading |
| N1 Niven | FM |
| N2 transcendence | A-level reading |
| N3 continued fractions | A-level reading |
| N4 irrationality measure | Univ |
| N5 normality and digit statistics | GCSE-F (frequencies); A-level reading (χ²) |
| N6 coprime 6/π² | A-level reading; Univ |
| N7 Buffon | KS3/GCSE (Barbier, experiment); A-level (integral) |
| N8 Monte Carlo | GCSE-F (experiment); A-level (binomial error) |
| N9 Normal constant | A-level (use); Univ (derivation) |
| S1 Mandelbrot | GCSE-F (the table); A-level/FM (cusp derivation) |
| S2 colliding blocks | A-level (phase circle); GCSE-H (inscribed angle) |
| S3 hydrogen–Wallis | Univ |
| S4 π = 4 staircase | GCSE-H |
| S5 other geometries | KS3 (taxicab); A-level (sphere); FM (sinh); Univ (Lᵖ) |
| S6 τ | KS3 |
| P1 pendulum | A-level Physics/Maths; FM (SHM); Univ (exact) |
| P2 circular motion | A-level Physics |
| P3 Kepler III | A-level Physics |
| P4 waves | A-level Physics |
| P5 Coulomb, Gauss, μ₀ | A-level Physics; GCSE (4πr²) |
| P6 ħ, Heisenberg | A-level Physics reading; Univ |
| P7 Einstein 8πG/c⁴ | Univ |
| P8 Stefan–Boltzmann | A-level Physics (use σ); Univ (derivation) |
| P9 Stokes | A-level Physics reading; Univ |
| P10 Eratosthenes | KS3/GCSE |
| P11 JPL decimals | KS3/GCSE |

---

# PART G: WHERE POPULAR BOOKS GET THE MATHS WRONG (errata checklist)

1. **"Archimedes showed π = 22/7."** He proved 223/71 < π < 22/7; 22/7 is an *upper bound* (G3).
2. **"22/7 is the best fraction for π."** It is the best with denominator below 57. But 355/113 is about 4,740 times more accurate (errors 1.26 × 10⁻³ against 2.67 × 10⁻⁷) (N3).
3. **"Squaring the circle is impossible because π is irrational."** The real reason is that π is *transcendental*; √2 is irrational but constructible (G10).
4. **"π's digits contain every possible sequence / your phone number / all of Shakespeare."** Unproven: it would follow from normality, which is open (N5).
5. **"π's digits are random."** They are fixed; they only *behave* randomly in tests (N5).
6. **"The Feynman point is where Feynman said he'd stop reciting."** There is no reliable source. The earliest is Hofstadter (1985), describing himself (N5).
7. **"Leibniz discovered the series."** Madhava, about 250–300 years earlier; Gregory had the arctan series in 1671 (A1).
8. **"Euler introduced the symbol π."** William Jones, 1706 (A2).
9. **"Indiana passed a law making π = 3.2."** The 1897 bill implied several values and never became law (G10).
10. **Ellipse perimeter = π(a+b), or "there is no formula."** The first is wrong by up to 21%. Exact non-elementary formulas exist (G7).
11. **"NASA: 15 decimals of π give 1.5 inches of error at Voyager's distance."** The 2016 figure was about 4× too big (true value 0.38 in). JPL's 2026 version is right (P11).
12. **"μ₀ = 4π × 10⁻⁷ exactly."** Not since 20 May 2019 (P5).
13. **"T = 2π√(L/g)" presented as exact.** It is only the small-angle limit (P1).
14. **"Eratosthenes was within 1% (or 2%)."** That depends on an unknown stadion length (P10).
15. **"The π = 4 proof is just a trick picture."** It is a genuine fact about limits: length is not continuous under uniform convergence (S4).
16. **"C/d = π for every circle."** Only in flat geometry; on a sphere it can be 2 (S5).
17. **"Lazzarini's needle experiment confirmed π to 6 decimals."** It is statistically implausible; almost certainly cooked (N7).
18. **"The colliding-block trick is proven to give π's digits forever."** It relies on π not containing very long runs of 9s, which is unproven (S2).
19. **"The π in A = πr² is a different π, or obviously the same."** It is the same, but that needs Archimedes' theorem A = ½rC (G1).
20. **"Euler rigorously solved the Basel problem in 1735."** His first argument was heuristic (A5).
21. **Rearranged pizza slices "make a parallelogram".** Only in the limit (G2).
22. **"Ramanujan proved his π series."** Proofs came much later (Borweins, 1987) (A12).
23. **"Machin found one formula."** He knew all four two-term arctan formulas (A3).
24. **"BBP finds decimal digits."** It works in base 16 and base 2 only (A13).
25. **"Transcendental just means irrational."** Transcendental is strictly stronger: √2 is irrational but algebraic (N2).

---

# PART H: TOP "WOW" ITEMS FOR SPREADS (all verified above)

1. **Colliding blocks clack out π:** mass ratio 100⁷ gives 31,415,926 collisions (S2, simulated).
2. **The Mandelbrot neck counts π:** at c = −¾ + 10⁻⁷i, escape takes 31,415,927 steps (S1).
3. **Half a million terms of 1 − ⅓ + ⅕ − … miss π only in isolated digits:** 3.14159**0**6535897932**40**4626… (A1).
4. **Coprime pairs up to a million give π = 3.1415926** (N6).
5. **Grid points inside a circle of radius 1000: 3,141,549** (G8).
6. **The millionth hexadecimal digit of π (2) can be computed without the others**, in seconds on a laptop (A13).
7. **355/113 isn't beaten until denominator 16,604** (N3).
8. **On a globe, the equator's C/d is 2; in Escher's hyperbolic world C/d can be any size above π; of all Lᵖ "rulers", the Euclidean one gives the smallest π** (S5).
9. **37 decimals give the universe's circumference to a hydrogen atom's width.** Voyager 1 (one light-day away since 18 Nov 2026) needs 15 decimals for 1.2 cm accuracy (P11).
10. **Wallis's 1656 product falls out of the hydrogen atom** (S3).

Runners-up:
- the Feynman point at 762, and the 63% chance your DDMMYY birthday is in the first million digits (N5);
- e^{π√163} misses an integer by 7.5 × 10⁻¹³ (A12);
- the 1 m pendulum ticks seconds because g ≈ π² (P1);
- Lazzarini's "too good" needle (N7);
- a triangle on squared paper proves arctan ½ + arctan ⅓ = 45° (A3);
- the Gibbs overshoot of 1.179 (A10).

---

## Appendix: scripts used (scratch, may be cleared)

`digits.py` (10⁶ decimals), `stats.py` and `bday.py` (N5), `archimedes.py` and `liuhui.py` (G3–G5), `ellipse.py` (G7), `gauss_circle.py` (G8), `approx.py` and `ramconstr.py` (G11), `series1.py`, `series2.py`, `basel.py`, `fourier_agm.py`, `gl.py`, `ramchud.py`, `bbp.py` and `spigot.py` (Part B), `cf.py`, `coprime.py`, `buffon.py` and `mc2.py` (Part C), `mandel*.py`, `blocks.py`, `hydrogen.py` and `geoms.py` (Part D), `pendulum.py`, `consts.py`, `jpl.py` and `misc*.py` (Part E). All are in `/tmp/claude-0/s/704676458263/scratchpad/math-agent/`.
