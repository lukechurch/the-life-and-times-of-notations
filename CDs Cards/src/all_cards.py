#!/usr/bin/env python3
"""Make "All cards.pdf" (every card, one per page, in card order) and copy it into the theme,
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
pages = "".join(f"<img src='file://{os.path.join(svg_dir, s)}.svg'>" for s in order)
html = ("<!doctype html><html><head><style>@page{size:148mm 105mm;margin:0}html,body{margin:0;padding:0}"
        "img{display:block;width:148mm;height:105mm;break-after:page}</style></head><body>" + pages + "</body></html>")

with tempfile.TemporaryDirectory() as tmp:
    page = os.path.join(tmp, "all.html")
    open(page, "w").write(html)
    subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    "--allow-file-access-from-files", f"--print-to-pdf={OUT}", "file://" + page],
                   check=True, capture_output=True)
os.makedirs(os.path.dirname(THEME_COPY), exist_ok=True)
shutil.copyfile(OUT, THEME_COPY)
print(f"wrote {len(order)} cards to {OUT} and the theme")
