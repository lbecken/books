#!/usr/bin/env python3
"""Set PDF metadata, clean hierarchical PDF bookmarks, and TwoPageRight facing-spread defaults.

Usage: python3 pdfmeta.py <pdf_path> <title> <author> <subject> [outline_json]
"""
import json
import sys
import pikepdf

args = sys.argv[1:]
path = args[0]
title = args[1] if len(args) > 1 else ""
author = args[2] if len(args) > 2 else ""
subject = args[3] if len(args) > 3 else ""
outline_json = args[4] if len(args) > 4 else ""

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

    # Replace Chromium's raw flat heading outline with a crisp Part -> Chapter hierarchy
    if outline_json:
        with open(outline_json, "r", encoding="utf-8") as f:
            tree = json.load(f)
        with pdf.open_outline() as outline:
            outline.root.clear()
            for node in tree:
                item = pikepdf.OutlineItem(node["title"], node["page"] - 1)
                for child in node.get("children", []):
                    item.children.append(pikepdf.OutlineItem(child["title"], child["page"] - 1))
                outline.root.append(item)

    # Cover alone on page 1 (right), followed by facing two-page spreads (2-3, 4-5, 6-7...)
    pdf.Root.PageLayout = pikepdf.Name("/TwoPageRight")
    if "/Outlines" in pdf.Root:
        pdf.Root.PageMode = pikepdf.Name("/UseOutlines")
    pdf.Root.ViewerPreferences = pikepdf.Dictionary(DisplayDocTitle=True)
    pdf.save(path)

print(f"PDF metadata & clean bookmarks set: TwoPageRight facing spreads, title='{title}'")
