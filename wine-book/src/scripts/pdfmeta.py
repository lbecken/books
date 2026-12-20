#!/usr/bin/env python3
"""Set PDF metadata, clean hierarchical PDF bookmarks, universal GoTo internal links,
and TwoPageRight facing-spread defaults.

Usage: python3 pdfmeta.py <pdf_path> <title> <author> <subject> [outline_json]

Why link rewriting matters:
Chromium / Skia exports HTML <a href="#id"> anchors using deprecated PDF 1.1
named destinations (/Link /Dest /name -> /Catalog /Dests -> [PageObj /XYZ 0 H 0]).
Several major PDF viewers (Google Drive PDF preview, mobile viewers, and some
Apple PDFKit / web viewers) ignore PDF 1.1 /Catalog /Dests or /XYZ zoom=0 jumps.
Rewriting every internal /Link annotation in-place to an explicit ISO 32000
Go-To action (/A << /S /GoTo /D [PageObj /Fit] >>) makes every link work
universally across Adobe Acrobat, macOS Preview, Safari, Chrome, Edge, Firefox,
Google Drive, GitHub, and mobile readers while preserving /StructTreeRoot /OBJR.
"""
import json
import sys
import pikepdf


def _name_key(obj):
    """Normalize a PDF Name or String destination key to a plain string without leading '/'."""
    if isinstance(obj, pikepdf.Name):
        return str(obj).lstrip("/")
    if isinstance(obj, pikepdf.String):
        return str(obj)
    return str(obj).lstrip("/")


def _collect_name_tree(node, out):
    """Recursively collect key -> value entries from a PDF Name Tree (/Names /Dests)."""
    if "/Names" in node:
        arr = node["/Names"]
        for i in range(0, len(arr) - 1, 2):
            out[_name_key(arr[i])] = arr[i + 1]
    if "/Kids" in node:
        for kid in node["/Kids"]:
            _collect_name_tree(kid, out)


def _extract_target_page(dest_val, page_lookup, dest_map, pdf_pages, _depth=0):
    """Resolve a PDF destination (Name, String, Array, or Dict with /D) to a Page indirect object."""
    if _depth > 8 or dest_val is None:
        return None
    if isinstance(dest_val, (pikepdf.Name, pikepdf.String)):
        key = _name_key(dest_val)
        if key not in dest_map:
            return None
        return _extract_target_page(dest_map[key], page_lookup, dest_map, pdf_pages, _depth + 1)
    if isinstance(dest_val, pikepdf.Dictionary):
        if "/D" in dest_val:
            return _extract_target_page(dest_val["/D"], page_lookup, dest_map, pdf_pages, _depth + 1)
        return None
    if isinstance(dest_val, pikepdf.Array) and len(dest_val) >= 1:
        first = dest_val[0]
        if isinstance(first, int):
            if 0 <= first < len(pdf_pages):
                return pdf_pages[first].obj
            return None
        og = getattr(first, "objgen", None)
        if og in page_lookup:
            return page_lookup[og]
    return None


def rewrite_links_to_explicit_goto(pdf):
    """Convert every internal /Link annotation to an explicit /A << /S /GoTo /D [PageObj /Fit] >>."""
    page_lookup = {pg.obj.objgen: pg.obj for pg in pdf.pages}
    page_num_by_og = {pg.obj.objgen: idx + 1 for idx, pg in enumerate(pdf.pages)}

    # Collect named destinations from both PDF 1.1 (/Catalog /Dests) and PDF 1.2 (/Names /Dests)
    dest_map = {}
    if "/Dests" in pdf.Root:
        cat_dests = pdf.Root["/Dests"]
        for k, v in cat_dests.items():
            dest_map[_name_key(k)] = v
    if "/Names" in pdf.Root and "/Dests" in pdf.Root["/Names"]:
        _collect_name_tree(pdf.Root["/Names"]["/Dests"], dest_map)

    internal_rewritten = 0
    external_preserved = 0
    unresolved = []

    for page_idx, page in enumerate(pdf.pages):
        annots = page.get("/Annots", None)
        if not annots:
            continue
        for annot in annots:
            if annot.get("/Subtype") != pikepdf.Name("/Link"):
                continue

            # Preserve external URI links untouched
            action = annot.get("/A", None)
            if action is not None and action.get("/S") == pikepdf.Name("/URI"):
                external_preserved += 1
                continue

            raw_dest = None
            if "/Dest" in annot:
                raw_dest = annot["/Dest"]
            elif action is not None and action.get("/S") == pikepdf.Name("/GoTo"):
                raw_dest = action.get("/D", None)

            if raw_dest is None:
                unresolved.append((page_idx + 1, "missing /Dest and /A"))
                continue

            target_page_obj = _extract_target_page(raw_dest, page_lookup, dest_map, pdf.pages)
            if target_page_obj is None:
                unresolved.append((page_idx + 1, f"unresolved target {raw_dest!r}"))
                continue

            # Mutate annotation in-place so /StructTreeRoot /OBJR pointers stay intact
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
            internal_rewritten += 1

    if unresolved:
        sample = "; ".join(f"p{p}: {msg}" for p, msg in unresolved[:10])
        raise RuntimeError(f"Unresolved PDF link annotations ({len(unresolved)}): {sample}")

    # Remove deprecated PDF 1.1 /Catalog /Dests (and /Names /Dests) once all links are explicit GoTo
    if "/Dests" in pdf.Root:
        del pdf.Root["/Dests"]
    if "/Names" in pdf.Root and "/Dests" in pdf.Root["/Names"]:
        del pdf.Root["/Names"]["/Dests"]
        if len(pdf.Root["/Names"]) == 0:
            del pdf.Root["/Names"]

    # Post-rewrite strict verification pass across every page and every /Link annotation
    verified_goto = 0
    for page_idx, page in enumerate(pdf.pages):
        annots = page.get("/Annots", None)
        if not annots:
            continue
        for annot in annots:
            if annot.get("/Subtype") != pikepdf.Name("/Link"):
                continue
            if "/Dest" in annot:
                raise RuntimeError(f"Verification failed: legacy /Dest still present on p{page_idx + 1}")
            act = annot.get("/A", None)
            if act is None:
                raise RuntimeError(f"Verification failed: /Link without /A on p{page_idx + 1}")
            if act.get("/S") == pikepdf.Name("/URI"):
                continue
            if act.get("/S") != pikepdf.Name("/GoTo"):
                raise RuntimeError(f"Verification failed: unexpected action {act.get('/S')} on p{page_idx + 1}")
            dest_arr = act.get("/D", None)
            if not isinstance(dest_arr, pikepdf.Array) or len(dest_arr) < 5 or dest_arr[1] != pikepdf.Name("/XYZ"):
                raise RuntimeError(f"Verification failed: malformed /GoTo /D on p{page_idx + 1}: {dest_arr!r}")
            if getattr(dest_arr[0], "objgen", None) not in page_num_by_og:
                raise RuntimeError(f"Verification failed: /GoTo target not in pdf.pages on p{page_idx + 1}")
            verified_goto += 1

    assert verified_goto == internal_rewritten
    return verified_goto, external_preserved


def _build_outline_item(pdf, node):
    """Create a bookmark item with an explicit /GoTo /XYZ action (universal across macOS Preview & all readers)."""
    page_idx = int(node["page"]) - 1
    if page_idx < 0 or page_idx >= len(pdf.pages):
        raise RuntimeError(f"Bookmark page out of range: {node}")
    pg_obj = pdf.pages[page_idx].obj
    top_y = round(float(pg_obj.get("/MediaBox", [0, 0, 595, 842])[3]), 2)
    action = pikepdf.Dictionary(
        Type=pikepdf.Name("/Action"),
        S=pikepdf.Name("/GoTo"),
        D=pikepdf.Array([pg_obj, pikepdf.Name("/XYZ"), 0, top_y, None]),
    )
    item = pikepdf.OutlineItem(node["title"], action=action)
    for child in node.get("children", []):
        item.children.append(_build_outline_item(pdf, child))
    return item


def normalize_font_descriptors(pdf):
    """Fix Skia's negative /CapHeight on embedded /FontDescriptors and count Type0 vs Type3 fonts."""
    seen_res = set()
    type0_fonts = set()
    type3_fonts = set()
    fixed_cap = 0

    def walk_resources(res):
        nonlocal fixed_cap
        if res is None:
            return
        og = getattr(res, "objgen", None)
        if og and og != (0, 0):
            if og in seen_res:
                return
            seen_res.add(og)
        for _, font in res.get("/Font", {}).items():
            sub = str(font.get("/Subtype", ""))
            fog = getattr(font, "objgen", None)
            if sub == "/Type0":
                type0_fonts.add(fog)
            elif sub == "/Type3":
                type3_fonts.add(fog)

            fds = []
            if "/FontDescriptor" in font:
                fds.append(font["/FontDescriptor"])
            for df in font.get("/DescendantFonts", []):
                if "/FontDescriptor" in df:
                    fds.append(df["/FontDescriptor"])
            for fd in fds:
                if "/CapHeight" in fd:
                    ch = fd["/CapHeight"]
                    if float(ch) < 0:
                        fd["/CapHeight"] = abs(ch)
                        fixed_cap += 1

        for _, xo in res.get("/XObject", {}).items():
            if xo.get("/Subtype") == pikepdf.Name("/Form") and "/Resources" in xo:
                walk_resources(xo["/Resources"])

    for pg in pdf.pages:
        if "/Resources" in pg:
            walk_resources(pg["/Resources"])

    return len(type0_fonts), len(type3_fonts), fixed_cap


def main():
    args = sys.argv[1:]
    path = args[0]
    title = args[1] if len(args) > 1 else ""
    author = args[2] if len(args) > 2 else ""
    subject = args[3] if len(args) > 3 else ""
    outline_json = args[4] if len(args) > 4 else ""
    lang = args[5] if len(args) > 5 and args[5] else "en-GB"

    with pikepdf.open(path, allow_overwriting_input=True) as pdf:
        with pdf.open_metadata() as meta:
            meta["dc:title"] = title
            if author:
                meta["dc:creator"] = [author]
            if subject:
                meta["dc:description"] = subject
            meta["dc:language"] = [lang]
        pdf.Root.Lang = pikepdf.String(lang)
        pdf.docinfo["/Title"] = title
        if author:
            pdf.docinfo["/Author"] = author
        if subject:
            pdf.docinfo["/Subject"] = subject

        # Rewrite all Chromium named-destination links into universal explicit GoTo actions
        verified_goto, external_uris = rewrite_links_to_explicit_goto(pdf)

        # Normalize negative /CapHeight on embedded FontDescriptors and audit Type0 vs Type3
        type0_cnt, type3_cnt, fixed_cap = normalize_font_descriptors(pdf)

        # Replace Chromium's outline with a crisp Part -> Chapter hierarchy using explicit GoTo actions
        bookmark_count = 0
        if outline_json:
            with open(outline_json, "r", encoding="utf-8") as f:
                tree = json.load(f)
            with pdf.open_outline() as outline:
                outline.root.clear()
                for node in tree:
                    outline.root.append(_build_outline_item(pdf, node))
                    bookmark_count += 1 + len(node.get("children", []))

        # Cover alone on page 1 (right), followed by facing two-page spreads (2-3, 4-5, 6-7...)
        pdf.Root.PageLayout = pikepdf.Name("/TwoPageRight")
        if "/Outlines" in pdf.Root:
            pdf.Root.PageMode = pikepdf.Name("/UseOutlines")
        pdf.Root.ViewerPreferences = pikepdf.Dictionary(DisplayDocTitle=True)
        pdf.save(path)

    print(
        f"PDF post-process OK: {verified_goto} universal GoTo links (0 legacy /Dest, 0 broken), "
        f"{external_uris} URI links, {bookmark_count} hierarchical GoTo bookmarks, "
        f"fonts: {type0_cnt} Type0 / {type3_cnt} Type3 ({fixed_cap} CapHeight normalized), "
        f"TwoPageRight facing spreads, title='{title}'"
    )


if __name__ == "__main__":
    main()

