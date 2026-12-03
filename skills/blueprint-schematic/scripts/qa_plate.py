"""QA gate for Blueprint Schematic plates.

usage:
  python -I qa_plate.py svg <plate.svg> <dark|light>   token compliance, stroke floor, font pin
  python -I qa_plate.py pdf <plate.pdf> <out_dir>      page, raster, text, font checks and three zoom rasters

Needs poppler (pdfinfo, pdfimages, pdftotext, pdftoppm). Font embedding is
checked when pypdf is importable.
"""

import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plate_kit import THEMES  # noqa: E402


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stdout


def check_svg(path, theme):
    svg = open(path, encoding="utf-8").read()
    allowed = {v.upper() for v in THEMES[theme].values()} | {"NONE"}
    used = {c.upper() for c in re.findall(r'(?:fill|stroke)="(#[0-9A-Fa-f]{6}|none)"', svg)}
    off = sorted(used - allowed)
    thin = [w for w in re.findall(r'stroke-width="([0-9.]+)"', svg) if 0 < float(w) < 2]
    fonts = sorted(set(re.findall(r'font-family="([^"]+)"', svg)))
    print("colours used %d | off-token: %s | strokes under 2u: %s | font stacks: %s" % (len(used), off or "none", thin or "none", fonts))
    return not off and not thin and len(fonts) == 1


def check_pdf(path, out):
    os.makedirs(out, exist_ok=True)
    ok = True
    info, imgs, txt = run(["pdfinfo", path]), run(["pdfimages", "-list", path]), run(["pdftotext", path, "-"])
    pages = re.findall(r"Page\s+\d+ size:\s+(.*)", info) or re.findall(r"Page size:\s+(.*)", info)
    print("pages:", pages)
    raster = [line for line in imgs.splitlines()[2:] if line.strip() and " image " in line]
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
        print("fonts: pypdf not available, embedding not checked")
    for tag, dpi, box in (("overview", 36, None), ("read", 62, None), ("detail", 150, (0, 0, 2600, 1900))):
        args = ["pdftoppm", "-r", str(dpi), "-png"]
        if box:
            args += ["-x", str(box[0]), "-y", str(box[1]), "-W", str(box[2]), "-H", str(box[3])]
        subprocess.run(args + [path, os.path.join(out, tag)], capture_output=True)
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
