# Chromium / Skia PDF Publishing Guide — Known Idiosyncrasies & Fixes

When building richly illustrated digital PDF books via **HTML/CSS → Headless Chromium (`page.pdf()`)**, Chromium's Skia PDF backend produces two subtle, high-impact defects that are invisible in HTML/PNG previews and even masked by forgiving readers like PDF Expert — yet immediately break the experience in **macOS Preview (Apple PDFKit)**, Google Drive PDF Viewer, Adobe Acrobat, and mobile readers.

This guide documents both idiosyncrasies discovered while building *Reserva* (`wine-book/`), along with the exact fixes and automated verification checks to reuse in every future book.

---

## Idiosyncrasy 1: Internal Links Fail in macOS Preview & Web/Mobile Readers

### Symptom
- Clicking Table of Contents rows, Part Opener chapter links, cross-references (`p. 42`), cards, or thumb tabs **silently does nothing in macOS Preview** (Apple PDFKit) and **Google Drive PDF Viewer**, even though the exact same links work in PDF Expert or Chrome's built-in viewer.

### Root Cause
Headless Chromium / Skia exports every HTML `<a href="#id">` anchor using **deprecated PDF 1.1 Named Destinations**:
- Each `/Link` annotation has `/Dest /anchor-name` (a PDF `Name` object, with **no `/A` action dictionary**).
- Targets are stored in the deprecated PDF 1.1 `/Catalog /Dests` dictionary (deprecated since PDF 1.2 in 1996) as:
  ```pdf
  /anchor-name [ <PageObj> /XYZ 0 841.91998 0 ]
  ```
- Two failures compound here:
  1. **Apple PDFKit / macOS Preview** and **Google Drive PDF Viewer** drop or fail to resolve PDF 1.1 `/Catalog /Dests` named indirections on `/Link` annotations.
  2. Chromium writes **`zoom = 0`** instead of `null` in `/XYZ 0 top 0`, which strict viewers either misinterpret or ignore.

### Required Fix (`src/scripts/pdfmeta.py`)
Post-process the Chromium PDF with **`pikepdf`** immediately after `page.pdf()`:
1. Collect all named destinations from both `/Catalog /Dests` (PDF 1.1) and `/Catalog /Names /Dests` (PDF 1.2 name tree).
2. For every internal `/Link` annotation across every page, resolve its target to the indirect `Page` object and **mutate the annotation in-place** (preserving `/StructTreeRoot /OBJR` accessibility references):
   - Delete `/Dest` (ISO 32000-1 forbids having both `/Dest` and `/A`).
   - Set an explicit ISO 32000-1 Go-To action with **`/XYZ 0 <page_top> null`**:
     ```python
     top_y = round(float(target_page_obj.get("/MediaBox", [0, 0, 595, 842])[3]), 2)
     if "/Dest" in annot:
         del annot["/Dest"]
     annot["/A"] = pikepdf.Dictionary(
         Type=pikepdf.Name("/Action"),
         S=pikepdf.Name("/GoTo"),
         D=pikepdf.Array([target_page_obj, pikepdf.Name("/XYZ"), 0, top_y, None]),
     )
     annot["/P"] = page.obj
     annot["/H"] = pikepdf.Name("/I")
     if "/Border" not in annot:
         annot["/Border"] = pikepdf.Array([0, 0, 0])
     ```
   - **Why `/XYZ 0 top null` instead of `/Fit`?**
     - `None` (PDF `null`) preserves the reader's current zoom level rather than jolting zoom on every click.
     - Maps 1-to-1 onto Apple PDFKit's `PDFActionGoTo` / `PDFDestination(page:at:)` AND works on Android 15 `PdfRenderer` API 35 (which ignores `/Fit` links and only parses `/GoTo` + `/XYZ`).
3. Build hierarchical sidebar bookmarks (`/Outlines`) with the exact same explicit `/A << /Type /Action /S /GoTo /D [PageObj /XYZ 0 top null] >>` action.
4. Remove the deprecated `/Catalog /Dests` dictionary once all links are rewritten.
5. **Hard build gate:** Assert inside `pdfmeta.py` that `0` `/Link` annotations retain `/Dest`, `0` targets are unresolved, and every `/GoTo` points to a valid page in `pdf.pages`. Never catch and downgrade `pdfmeta.py` errors to warnings in `build.cjs`.

### Reference Implementation
- [`rewrite_links_to_explicit_goto`](src/scripts/pdfmeta.py) & [`_build_outline_item`](src/scripts/pdfmeta.py) in `wine-book/src/scripts/pdfmeta.py`.

---

## Idiosyncrasy 2: Variable Fonts Export as Broken `/Type3` Fonts (Misaligned Text Selection & PDF Bloat)

### Symptom
- Selecting text in macOS Preview, PDF Expert, or Acrobat draws a **downward-shifted blue highlight box** that starts halfway down capital letters and bleeds down into the next line of text.
- The PDF contains **hundreds of duplicate `/Type3` font objects** (e.g., 444 `/Type3` fonts in *Reserva* before fixing) and is **~20–25% larger** than necessary.

### Root Cause
Headless Chromium / Skia **cannot embed OpenType Variable Fonts** (`fvar` / `gvar` tables — such as Google Fonts / Fontsource `*-opsz-*.woff2` or `*-wght-*.woff2`) as standard `/Type0` TrueType CIDFonts (`CIDFontType2`). Instead:
1. Skia falls back to generating **`/Type3` vector glyph fonts** (one per weight/size/glyph chunk) with:
   - An inverted `/FontMatrix [ s 0 0 -s 0 0 ]`
   - An upside-down `/FontBBox` (e.g., `[ 5, 244, 1254, -946 ]` where `lly > ury`)
   - **No `/Ascent` and no `/Descent`** in `/FontDescriptor`
   - Negative `/CapHeight` (e.g., `-700` or `-1490`)
2. Without valid `/Ascent`/`/Descent` and right-side-up `/FontBBox`, PDF viewers compute text selection rectangles from the inverted `/Type3` bounding box, pushing highlights far below the baseline.
3. Even on real `/Type0` CIDFonts, Skia has a minor quirk of emitting **negative `/CapHeight`** (e.g., `-730` instead of `+730`).

### Required Fix (`src/scripts/build_static_fonts.py` + `src/scripts/pdfmeta.py`)
**Rule for every future book: never feed variable `.woff2`/`.ttf` fonts directly into Chromium `page.pdf()`.** Use static font weights instead:
1. **Instantiate static `.woff2` weights** directly from your variable font sources with `fontTools.varLib.instancer.instantiateVariableFont` (preserves identical glyph outlines, kerning, and diacritics with zero layout drift):
   - Pin all axes (`wght`, `opsz`, etc.) for each distinct weight/style actually used in CSS.
   - Strip residual variation tables (`fvar`, `gvar`, `avar`, `STAT`, `MVAR`, `HVAR`, `VVAR`, `cvar`).
   - Set distinct PostScript & subfamily names (`nameID` 1, 2, 4, 6, 16, 17) so Skia assigns each weight its own clean `/BaseFont` subset.
   - **Sync `OS/2.usWeightClass`, `OS/2.fsSelection` (italic/bold/regular bits), AND `head.macStyle` (bit 0 = bold, bit 1 = italic)** — Apple CoreText / Preview validates that `fsSelection` and `macStyle` match.
2. **Map contiguous `font-weight` ranges in `fonts.css`** (e.g., `100 474` → 400, `475 549` → 500, `550 669` → 600, `670 774` → 700, `775 900` → 800) so intermediate CSS weights (`450`, `620`, `750`, `760`) map cleanly onto static files without synthetic faux-bolding.
3. **Normalize `/CapHeight` and audit font types in `pdfmeta.py`:**
   - Walk all page and Form XObject `/Resources /Font` dictionaries, flipping any negative `/CapHeight` to `abs(ch)`.
   - Log exact `Type0` vs `Type3` counts on every build; expect **0 `/Type3` body/heading/UI fonts** (at most a rare standalone symbol glyph if not present in the static font).

### Measured Impact on *Reserva* (132 Pages)
| Metric | Before (Variable Fonts) | After (Static Instantiated WOFF2s) |
|---|---|---|
| Embedded `/Type3` fonts | **444** | **1** (single decorative `★` symbol only; **0** text fonts) |
| Embedded `/Type0` CIDFonts | 19 | **41** (all body, heading, caption, mono weights) |
| Text selection boxes | Shifted ~40% down into next line | Crisp ascender-to-descender alignment |
| Final PDF size | 36.44 MB | **29.35 MB (-7.1 MB / -19.5%)** |
| Layout audit | 0 warnings | **0 warnings** (identical pagination & metrics) |

### Reference Implementation
- `wine-book/src/scripts/build_static_fonts.py`
- [`normalize_font_descriptors`](src/scripts/pdfmeta.py) in `wine-book/src/scripts/pdfmeta.py`
- `wine-book/src/styles/fonts.css`

---

## Pre-Release PDF Verification Checklist (For Every Future Book)

Run these checks after every final Chromium PDF build:

1. **Links & Bookmarks (`pikepdf` + Poppler):**
   - `0` `/Catalog /Dests` or `/Names /Dests` remaining.
   - `0` `/Link` annotations using `/Dest`; 100% of internal links use `/A << /Type /Action /S /GoTo /D [PageObj /XYZ 0 top null] >>`.
   - `0` out-of-bounds or zero-area `/Rect` boxes; `pdftohtml -xml` independently resolves target page numbers.
   - Every navigation surface that *looks* interactive (TOC rows, Part Opener indices, Quick Picker tables, photo cards, Part Key rows, "Explore Next" cards, outer thumb tabs, footer page numbers → Contents) is an actual `<a>` tag.
2. **Fonts & Text Selection (`pikepdf` + `pdftotext -bbox-layout`):**
   - All text fonts are `/Subtype /Type0` (`CIDFontType2`) with positive `/Ascent`, negative `/Descent`, positive `/CapHeight`, and right-side-up `/FontBBox`.
   - Overlay `pdftotext -bbox-layout` word rectangles onto a 240 DPI `pdftoppm` render of a dense text page to confirm selection boxes wrap cleanly from ascender to descender without bleeding into adjacent lines.
3. **Reader Reload Gotcha (macOS Preview):**
   - macOS Preview does **not** reliably reload an overwritten PDF in an open window — always close the old tab/window before opening a newly built PDF when verifying fixes.
