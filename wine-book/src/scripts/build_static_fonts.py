#!/usr/bin/env python3
"""Instantiate static WOFF2 font weights from our variable WOFF2 source fonts.

Why this exists:
Headless Chromium / Skia cannot embed OpenType Variable Fonts (fvar/gvar) as
TrueType /Type0 CIDFonts in PDF; instead it falls back to /Type3 vector glyph
fonts with inverted FontMatrix/FontBBox and missing /Ascent & /Descent metrics.
That causes macOS Preview, PDF Expert, and Adobe Acrobat to draw vertically
shifted text-selection highlight boxes (cutting across the middle of letters
and into the line below) and bloats the PDF with hundreds of /Type3 objects.

Instantiating static TrueType/WOFF2 instances directly from our exact variable
font files preserves identical glyph outlines, widths, kerning, and Portuguese
diacritics while letting Chromium embed every font cleanly as a true /Type0
CIDFontType2 with proper /Ascent, /Descent, and /FontBBox metrics.
"""
import os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

SRC_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "fonts"))
OUT_DIR = os.path.join(SRC_DIR, "static")
os.makedirs(OUT_DIR, exist_ok=True)

WEIGHT_NAMES = {
    400: "Regular",
    500: "Medium",
    600: "SemiBold",
    700: "Bold",
    750: "Bold750",
    800: "ExtraBold",
    900: "Black",
}

# (family_css, slug, src_prefix, style, weight, axis_values, weight_range_css)
SPECS = [
    # Fraunces (Display serif)
    ("Fraunces", "fraunces", "fraunces-{sub}-opsz-normal.woff2", "normal", 750, {"wght": 750, "opsz": 48}, "100 779"),
    ("Fraunces", "fraunces", "fraunces-{sub}-opsz-normal.woff2", "normal", 800, {"wght": 800, "opsz": 72}, "780 849"),
    ("Fraunces", "fraunces", "fraunces-{sub}-opsz-normal.woff2", "normal", 900, {"wght": 900, "opsz": 144}, "850 900"),
    ("Fraunces", "fraunces", "fraunces-{sub}-opsz-italic.woff2", "italic", 750, {"wght": 750, "opsz": 48}, "100 900"),

    # Literata (Body serif)
    ("Literata", "literata", "literata-{sub}-opsz-normal.woff2", "normal", 400, {"wght": 400, "opsz": 11}, "100 549"),
    ("Literata", "literata", "literata-{sub}-opsz-normal.woff2", "normal", 700, {"wght": 700, "opsz": 11}, "550 900"),
    ("Literata", "literata", "literata-{sub}-opsz-italic.woff2", "italic", 400, {"wght": 400, "opsz": 11}, "100 549"),
    ("Literata", "literata", "literata-{sub}-opsz-italic.woff2", "italic", 700, {"wght": 700, "opsz": 11}, "550 900"),

    # Inter (Sans body, captions, tables)
    ("Inter", "inter", "inter-{sub}-opsz-normal.woff2", "normal", 400, {"wght": 400, "opsz": 14}, "100 474"),
    ("Inter", "inter", "inter-{sub}-opsz-normal.woff2", "normal", 500, {"wght": 500, "opsz": 14}, "475 549"),
    ("Inter", "inter", "inter-{sub}-opsz-normal.woff2", "normal", 600, {"wght": 600, "opsz": 14}, "550 669"),
    ("Inter", "inter", "inter-{sub}-opsz-normal.woff2", "normal", 700, {"wght": 700, "opsz": 14}, "670 774"),
    ("Inter", "inter", "inter-{sub}-opsz-normal.woff2", "normal", 800, {"wght": 800, "opsz": 14}, "775 900"),
    ("Inter", "inter", "inter-{sub}-opsz-italic.woff2", "italic", 400, {"wght": 400, "opsz": 14}, "100 474"),
    ("Inter", "inter", "inter-{sub}-opsz-italic.woff2", "italic", 500, {"wght": 500, "opsz": 14}, "475 599"),
    ("Inter", "inter", "inter-{sub}-opsz-italic.woff2", "italic", 700, {"wght": 700, "opsz": 14}, "600 900"),

    # Inter Tight (Kickers, badges, headings, running chrome)
    ("Inter Tight", "inter-tight", "inter-tight-{sub}-wght-normal.woff2", "normal", 600, {"wght": 600}, "100 669"),
    ("Inter Tight", "inter-tight", "inter-tight-{sub}-wght-normal.woff2", "normal", 700, {"wght": 700}, "670 729"),
    ("Inter Tight", "inter-tight", "inter-tight-{sub}-wght-normal.woff2", "normal", 750, {"wght": 750}, "730 779"),
    ("Inter Tight", "inter-tight", "inter-tight-{sub}-wght-normal.woff2", "normal", 800, {"wght": 800}, "780 900"),
    ("Inter Tight", "inter-tight", "inter-tight-{sub}-wght-italic.woff2", "italic", 750, {"wght": 750}, "100 900"),
]

SUBSETS = [
    ("latin", "U+0000-00FF, U+0131, U+0152-0153, U+2000-206F, U+20AC, U+2122, U+2212"),
    ("latin-ext", "U+0100-02BA, U+1E00-1EFF, U+2020"),
]


def _set_name(name_table, name_id, value):
    for rec in list(name_table.names):
        if rec.nameID == name_id:
            name_table.setName(value, name_id, rec.platformID, rec.platEncID, rec.langID)


def build_static_instance(src_path, out_path, family, style, weight, axis_values):
    tt = TTFont(src_path)
    static_tt = instantiateVariableFont(tt, axis_values, inplace=False)

    # Strip any remaining variation metadata tables just in case
    for tag in ("fvar", "gvar", "avar", "STAT", "MVAR", "HVAR", "VVAR", "cvar"):
        if tag in static_tt:
            del static_tt[tag]

    # Set crisp static OS/2 weight and style flags
    os2 = static_tt["OS/2"]
    os2.usWeightClass = weight
    fs = os2.fsSelection
    # Clear ITALIC (0), BOLD (5), REGULAR (6)
    fs &= ~((1 << 0) | (1 << 5) | (1 << 6))
    is_italic = (style == "italic")
    is_bold = (weight >= 700)
    if is_italic:
        fs |= (1 << 0)
    if is_bold:
        fs |= (1 << 5)
    if not is_italic and not is_bold:
        fs |= (1 << 6)
    os2.fsSelection = fs

    # Sync head.macStyle (bit 0 = bold, bit 1 = italic) for Apple CoreText / Preview compliance
    head = static_tt["head"]
    ms = head.macStyle & ~((1 << 0) | (1 << 1))
    if is_bold:
        ms |= (1 << 0)
    if is_italic:
        ms |= (1 << 1)
    head.macStyle = ms

    # Update PostScript & full names so Skia gives every weight a distinct /Type0 BaseFont
    wname = WEIGHT_NAMES.get(weight, f"W{weight}")
    subfam = f"{wname} Italic" if is_italic and wname != "Regular" else ("Italic" if is_italic else wname)
    ps_fam = family.replace(" ", "")
    ps_sub = subfam.replace(" ", "")
    ps_name = f"{ps_fam}-{ps_sub}"
    full_name = f"{family} {subfam}"

    nt = static_tt["name"]
    _set_name(nt, 1, family)
    _set_name(nt, 2, subfam)
    _set_name(nt, 4, full_name)
    _set_name(nt, 6, ps_name)
    _set_name(nt, 16, family)
    _set_name(nt, 17, subfam)

    static_tt.flavor = "woff2"
    static_tt.save(out_path)
    return ps_name


def main():
    css_blocks = [
        "/* Self-hosted SIL Open Font License (OFL) STATIC font instances with full Portuguese diacritics */",
        "/* Static instances ensure Chromium/Skia embeds true /Type0 TrueType CIDFonts (zero /Type3 fallback) */",
        "",
    ]
    count = 0
    for family, slug, src_tpl, style, weight, axes, w_range in SPECS:
        for sub, urange in SUBSETS:
            src_path = os.path.join(SRC_DIR, src_tpl.format(sub=sub))
            out_name = f"{slug}-{sub}-{weight}-{style}.woff2"
            out_path = os.path.join(OUT_DIR, out_name)
            build_static_instance(src_path, out_path, family, style, weight, axes)
            count += 1
            css_blocks.append(
                f"@font-face {{\n"
                f"  font-family: '{family}';\n"
                f"  src: url(../fonts/static/{out_name}) format('woff2');\n"
                f"  font-style: {style}; font-weight: {w_range}; font-display: block;\n"
                f"  unicode-range: {urange};\n"
                f"}}"
            )
        css_blocks.append("")

    # Static JetBrains Mono (already static WOFF2s; cover full CSS weight ranges to prevent faux-bolding)
    css_blocks.extend([
        "@font-face {",
        "  font-family: 'JetBrains Mono';",
        "  src: url(../fonts/jetbrains-mono-latin-400-normal.woff2) format('woff2');",
        "  font-style: normal; font-weight: 100 449; font-display: block;",
        "}",
        "@font-face {",
        "  font-family: 'JetBrains Mono';",
        "  src: url(../fonts/jetbrains-mono-latin-500-normal.woff2) format('woff2');",
        "  font-style: normal; font-weight: 450 599; font-display: block;",
        "}",
        "@font-face {",
        "  font-family: 'JetBrains Mono';",
        "  src: url(../fonts/jetbrains-mono-latin-700-normal.woff2) format('woff2');",
        "  font-style: normal; font-weight: 600 900; font-display: block;",
        "}",
        "",
    ])

    fonts_css = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "styles", "fonts.css"))
    with open(fonts_css, "w", encoding="utf-8") as f:
        f.write("\n".join(css_blocks))

    print(f"Instantiated {count} static WOFF2 fonts -> {OUT_DIR}")
    print(f"Updated {fonts_css}")


if __name__ == "__main__":
    main()
