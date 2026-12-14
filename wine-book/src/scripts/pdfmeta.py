#!/usr/bin/env python3
"""Set PDF metadata and configure TwoPageRight facing-spread viewer defaults.

Usage: python3 pdfmeta.py <pdf_path> <title> <author> <subject>
"""
import sys
import pikepdf

path, title, author, subject = (sys.argv[1:] + ["", "", ""])[:4]

with pikepdf.open(path, allow_overwriting_input=True) as pdf:
    with pdf.open_metadata() as meta:
        meta["dc:title"] = title
        if author:
            meta["dc:creator"] = [author]
        if subject:
            meta["dc:description"] = subject
        meta["dc:language"] = ["en-GB"]
    pdf.docinfo["/Title"] = title
    if author:
        pdf.docinfo["/Author"] = author
    if subject:
        pdf.docinfo["/Subject"] = subject
    # Cover alone on page 1 (right), followed by facing two-page spreads (2-3, 4-5, 6-7...)
    pdf.Root.PageLayout = pikepdf.Name("/TwoPageRight")
    if "/Outlines" in pdf.Root:
        pdf.Root.PageMode = pikepdf.Name("/UseOutlines")
    pdf.Root.ViewerPreferences = pikepdf.Dictionary(DisplayDocTitle=True)
    pdf.save(path)

print(f"PDF metadata set: TwoPageRight facing spreads, title='{title}'")
