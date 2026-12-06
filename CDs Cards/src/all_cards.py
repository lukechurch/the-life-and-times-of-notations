#!/usr/bin/env python3
"""Make "All cards.pdf" (every card at playing-card size, 88 x 62.4 mm, eight to an A4 page, in card order,
with light cut lines) and copy it into the theme,
so the /cards/ page can offer it as a single download.

    python3 "CDs Cards/src/all_cards.py"

Needs Google Chrome. Run it after changing any card SVG.
"""
import os, re, shutil, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
CARDS_DIR = os.path.dirname(HERE)
REPO = os.path.dirname(CARDS_DIR)
OUT = os.path.join(CARDS_DIR, "All cards.pdf")
THEME_COPY = os.path.join(REPO, "theme", "assets", "files", "cognitive-dimensions-cards.pdf")

CHROMES = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "google-chrome", "chromium", "/opt/pw-browsers/chromium"]
chrome = next((c for c in CHROMES if shutil.which(c) or os.path.exists(c)), None)
if not chrome:
    raise SystemExit("Google Chrome not found")

# Card order follows the CARDS list in build.py.
order = re.findall(r'slug="([^"]+)"', open(os.path.join(HERE, "build.py")).read())
svg_dir = os.path.join(CARDS_DIR, "svg")
imgs = [f"<img src='file://{os.path.join(svg_dir, s)}.svg'>" for s in order]
# A4 portrait, 2 columns x 4 rows of 88 x 62.4 mm cards (the cards keep their 148 x 105 proportions).
sheets = "".join("<div class='sheet'>" + "".join(imgs[i:i + 8]) + "</div>" for i in range(0, len(imgs), 8))
html = ("<!doctype html><html><head><style>@page{size:A4;margin:0}html,body{margin:0;padding:0}"
        ".sheet{box-sizing:border-box;width:210mm;height:297mm;overflow:hidden;display:grid;"
        "grid-template-columns:repeat(2,88mm);grid-auto-rows:62.4mm;gap:4mm;align-content:center;justify-content:center;"
        "break-after:page}.sheet:last-child{break-after:auto}"
        "img{display:block;width:88mm;height:62.4mm;outline:0.2mm dashed #bbb;outline-offset:1mm}"
        "</style></head><body>" + sheets + "</body></html>")

with tempfile.TemporaryDirectory() as tmp:
    page = os.path.join(tmp, "all.html")
    open(page, "w").write(html)
    subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    "--allow-file-access-from-files", f"--print-to-pdf={OUT}", "file://" + page],
                   check=True, capture_output=True)
os.makedirs(os.path.dirname(THEME_COPY), exist_ok=True)
shutil.copyfile(OUT, THEME_COPY)
print(f"wrote {len(order)} cards to {OUT} and the theme")
