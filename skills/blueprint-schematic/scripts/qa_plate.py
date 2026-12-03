"""QA gate for Blueprint Schematic plates.

usage:
  python -I qa_plate.py svg <plate.svg> <dark|light>   token compliance, stroke floor, font pin
  python -I qa_plate.py pdf <plate.pdf> <out_dir>      page, raster, text, font checks and three zoom rasters

Uses Poppler and pypdf, or PyMuPDF when a Poppler command is unavailable.
"""

import os
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plate_kit import THEMES  # noqa: E402


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout


def check_svg(path, theme):
    root = ET.parse(path).getroot()
    if root.tag.rsplit("}", 1)[-1] != "svg":
        return False
    allowed = {v.upper() for v in THEMES[theme].values()} | {"NONE"}
    used = {node.attrib[k].upper() for node in root.iter() for k in ("fill", "stroke")
            if k in node.attrib and not node.attrib[k].startswith("url(#")}
    off = sorted(used - allowed)
    widths = [float(n.attrib["stroke-width"]) for n in root.iter() if "stroke-width" in n.attrib]
    thin = [w for w in widths if 0 < w < 2]
    fonts = sorted({n.attrib["font-family"] for n in root.iter() if "font-family" in n.attrib})
    print("colours used %d | off-token: %s | strokes under 2u: %s | font stacks: %s" % (len(used), off or "none", thin or "none", fonts))
    return not off and not thin and len(fonts) == 1


def check_pdf_mupdf(path, out):
    import pymupdf
    print("PDF checker: PyMuPDF")
    with pymupdf.open(path) as doc:
        ok = bool(len(doc))
        words = 0
        for page in doc:
            words += len(page.get_text("words"))
            missing = [font[3] for font in page.get_fonts(full=True)
                       if not doc.extract_font(font[0])[3]]
            if missing or page.get_image_info():
                print("FAIL raster content or unembedded fonts on page", page.number + 1, missing)
                ok = False
            for tag, dpi in (("overview", 36), ("read", 62), ("detail", 150)):
                clip = page.rect
                if tag == "detail":
                    clip = clip & pymupdf.Rect(0, 0, 2600 * 72 / dpi, 1900 * 72 / dpi)
                pix = page.get_pixmap(dpi=dpi, clip=clip)
                pix.save(os.path.join(out, f"{tag}-{page.number + 1}.png"))
        if words < 8:
            print("FAIL text is not extractable")
        return ok and words >= 8


def check_pdf(path, out):
    os.makedirs(out, exist_ok=True)
    if not all(shutil.which(tool) for tool in ("pdfinfo", "pdfimages", "pdftotext", "pdftoppm")):
        return check_pdf_mupdf(path, out)
    print("PDF checker: Poppler and pypdf")
    ok = True
    info, imgs, txt = run(["pdfinfo", path]), run(["pdfimages", "-list", path]), run(["pdftotext", path, "-"])
    pages = re.findall(r"Page\s+\d+ size:\s+(.*)", info) or re.findall(r"Page size:\s+(.*)", info)
    print("pages:", pages)
    ok = bool(pages)
    raster = [line for line in imgs.splitlines()[2:] if line.strip()]
    if raster:
        print("FAIL raster images embedded:", len(raster))
        ok = False
    if len(txt.replace("\f", "").split()) < 8:  # text-as-paths yields ~nothing; a legal plate has words
        print("FAIL text is not extractable")
        ok = False
    try:
        from pypdf import PdfReader
        missing = []
        for page in PdfReader(path).pages:
            for ref in page["/Resources"].get("/Font", {}).values():
                font = ref.get_object()
                desc = font["/DescendantFonts"][0].get_object().get("/FontDescriptor") if "/DescendantFonts" in font else font.get("/FontDescriptor")
                if desc is None or not any(k in desc.get_object() for k in ("/FontFile", "/FontFile2", "/FontFile3")):
                    missing.append(str(font.get("/BaseFont")))
        print("fonts not embedded:", sorted(set(missing)) or "none")
        ok = ok and not missing
    except ImportError:
        return check_pdf_mupdf(path, out)
    for tag, dpi, box in (("overview", 36, None), ("read", 62, None), ("detail", 150, (0, 0, 2600, 1900))):
        args = ["pdftoppm", "-r", str(dpi), "-png"]
        if box:
            args += ["-x", str(box[0]), "-y", str(box[1]), "-W", str(box[2]), "-H", str(box[3])]
        subprocess.run(args + [path, os.path.join(out, tag)], capture_output=True, check=True)
    print("rasters written to", out)
    return ok


mode = sys.argv[1]
if mode == "svg":
    good = check_svg(sys.argv[2], sys.argv[3])
elif mode == "pdf":
    good = check_pdf(sys.argv[2], sys.argv[3])
else:
    raise SystemExit(__doc__)
print("RESULT:", "PASS" if good else "FAIL")
sys.exit(0 if good else 1)
