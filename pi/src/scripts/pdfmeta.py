"""Set PDF metadata and open the book in two-page (spread) view with the cover alone.

usage: python3 pdfmeta.py book.pdf "Title" "Author" "Subject"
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
    # Facing pages, cover on its own (page 1 is a right-hand page).
    pdf.Root.PageLayout = pikepdf.Name("/TwoPageRight")
    if "/Outlines" in pdf.Root:
        pdf.Root.PageMode = pikepdf.Name("/UseOutlines")
    pdf.Root.ViewerPreferences = pikepdf.Dictionary(DisplayDocTitle=True)
    pdf.save(path)
print("PDF metadata set: two-page view, title, language en-GB")
