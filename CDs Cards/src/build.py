#!/usr/bin/env python3
"""Generate Cognitive Dimensions cards as self-contained SVG (fonts embedded)."""
import base64, os, sys, json
from PIL import ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)

W, H = 1480, 1050           # card = 148 x 105 mm (A6 landscape), 1 unit = 0.1 mm
M = 90                      # outer margin
INK, MUTED, FAINT, PAPER = "#1d1d22", "#6b6b73", "#d8d5cf", "#fbfaf7"

GROUPS = {
    "searching":  ("Searching",               "#1f6f8b"),
    "understanding": ("Understanding",        "#5a4fcf"),
    "changing":   ("Changing the information", "#b3202a"),
    "notation":   ("Changing the notation",   "#c46a12"),
    "activity":   ("Activity",                "#2e8b57"),
}

def b64(name):
    return base64.b64encode(open(os.path.join(HERE, name), "rb").read()).decode()

FONT_CSS = "".join(
    f"@font-face{{font-family:'CDInter';font-weight:{wt};src:url(data:font/woff2;base64,{b64('Inter-'+n+'.woff2')}) format('woff2');}}"
    for n, wt in [("Regular", 400), ("Medium", 500), ("SemiBold", 600), ("Bold", 700)]
) + f"@font-face{{font-family:'CDMono';src:url(data:font/woff2;base64,{b64('Mono.woff2')}) format('woff2');}}"

_fonts = {}
def measure(text, size, weight="Regular"):
    key = (size, weight)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{weight}.otf", size)
    return _fonts[key].getlength(text)

def wrap(text, size, width, weight="Regular"):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if measure(t, size, weight) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def card(c):
    groups = c["group"] if isinstance(c["group"], list) else [c["group"]]
    accent = GROUPS[groups[0]][1]
    o = []
    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="148mm" height="105mm" viewBox="0 0 {W} {H}">')
    o.append(f'<title>{esc(c["title"])}</title>')
    o.append(f"<style>{FONT_CSS}text{{font-family:'CDInter','Inter','Helvetica Neue',Arial,sans-serif;}}.mono{{font-family:'CDMono','JetBrains Mono',Menlo,monospace;}}</style>")
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="40" fill="{PAPER}"/>')
    o.append(f'<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="39" fill="none" stroke="{FAINT}" stroke-width="3"/>')
    # top strip: group(s) + number
    x = M
    for g in groups:
        name, col = GROUPS[g]
        o.append(f'<circle cx="{x+9}" cy="{M+3}" r="9" fill="{col}"/>')
        label = name.upper()
        o.append(f'<text x="{x+30}" y="{M+13}" font-size="26" font-weight="600" letter-spacing="2.5" fill="{col}">{esc(label)}</text>')
        x += 30 + measure(label, 26, "SemiBold") + len(label) * 2.5 + 40
    o.append(f'<text x="{W-M}" y="{M+13}" text-anchor="end" font-size="26" font-weight="500" letter-spacing="2" fill="{MUTED}">{esc(c.get("num",""))}</text>')
    # diagram area: box (M, 150) .. (W-M, 560); diagrams drawn in a 600x340 frame centred
    sc = 1.2
    dx, dy = (W - 600 * sc) / 2, 150
    o.append(f'<g transform="translate({dx},{dy}) scale({sc})">{c["diagram"](accent)}</g>')
    # rule + title
    ry = 600
    o.append(f'<line x1="{M}" y1="{ry}" x2="{W-M}" y2="{ry}" stroke="{accent}" stroke-width="3"/>')
    ty = ry + 82
    o.append(f'<path d="M{M} {ty-40} L{M+26} {ty-24} L{M} {ty-8} Z" fill="{accent}"/>')
    ts = 60
    while measure(c["title"], ts, "Bold") > W - 2 * M - 60: ts -= 2
    o.append(f'<text x="{M+44}" y="{ty}" font-size="{ts}" font-weight="700" fill="{INK}" letter-spacing="-0.5">{esc(c["title"])}</text>')
    tg = 34
    while measure(c["tagline"], tg, "Medium") > W - 2 * M - 60: tg -= 1
    o.append(f'<text x="{M+44}" y="{ty+52}" font-size="{tg}" font-weight="500" fill="{accent}">{esc(c["tagline"])}</text>')
    y = ty + 106
    lines = wrap(c["body"], 27, W - 2 * M - 44)
    if len(lines) > 3: print("OVERFLOW", c["slug"], file=sys.stderr)
    for line in lines[:3]:
        o.append(f'<text x="{M+44}" y="{y}" font-size="27" fill="{INK}">{esc(line)}</text>')
        y += 38
    if c.get("note"):
        o.append(f'<text x="{M+44}" y="{y+6}" font-size="27" font-weight="600" fill="{accent}">{esc(c["note"])}</text>')
    # footer
    if c.get("footer"):
        o.append(f'<text x="{M+44}" y="{H-M+20}" font-size="22" font-weight="500" fill="{MUTED}">{esc(c["footer"])}</text>')
    o.append("</svg>")
    return "\n".join(o)

# ---------- diagram primitives (frame 600 x 340) ----------
def sq(x, y, s, fill, rx=10, stroke=None, dash=None, sw=4):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    if dash: st += f' stroke-dasharray="{dash}" stroke-linecap="round"'
    return f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{rx}" fill="{fill}"{st}/>'

def arrowhead(id_, col):
    return (f'<defs><marker id="{id_}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0 0 L10 5 L0 10 z" fill="{col}"/></marker></defs>')

def d_viscosity(a):
    # one intention (a single dot) becomes the same edit made in many places
    o = [arrowhead("av", a)]
    o.append(f'<circle cx="300" cy="30" r="18" fill="{a}"/>')
    xs = [40, 150, 260, 370, 480]
    for i, x in enumerate(xs):
        cx = x + 40
        o.append(f'<path d="M300 52 C300 120 {cx} 110 {cx} 178" fill="none" stroke="{a}" stroke-width="3" marker-end="url(#av)" opacity="0.9"/>')
        o.append(sq(x, 190, 80, "none", stroke=INK, sw=4))
        o.append(f'<rect x="{x+16}" y="{190+30}" width="48" height="20" rx="4" fill="{a}"/>')
        o.append(f'<line x1="{x+16}" y1="{190+70}" x2="{x+64}" y2="{190+70}" stroke="{FAINT}" stroke-width="0"/>')
    o.append(f'<text x="300" y="322" text-anchor="middle" font-size="24" fill="{MUTED}">one change in mind  ×  five edits on the page</text>')
    return "".join(o)

def d_hidden(a):
    # grid of cells; one visible link would be needed, but the dependency is invisible
    o = []
    cells = [(r, c) for r in range(3) for c in range(5)]
    for r, c in cells:
        x, y = 70 + c * 100, 20 + r * 100
        if (r, c) == (0, 0):
            o.append(sq(x, y, 72, a))
        elif (r, c) == (2, 4):
            o.append(sq(x, y, 72, "none", stroke=a, sw=4))
            o.append(sq(x + 20, y + 20, 32, a, rx=6))
        else:
            o.append(sq(x, y, 72, "#ecebe7"))
    # the faint, dotted, hidden link
    o.append(f'<path d="M142 56 C 330 40, 300 300, 470 256" fill="none" stroke="{a}" stroke-width="3" stroke-dasharray="1 12" stroke-linecap="round" opacity="0.55"/>')
    o.append(f'<text x="520" y="18" font-size="64" font-weight="700" fill="{a}" opacity="0.0">?</text>')
    return "".join(o)

def d_juxta(a):
    o = [arrowhead("aj", MUTED)]
    for i, (x, lab) in enumerate([(40, "A"), (330, "B")]):
        o.append(f'<rect x="{x}" y="20" width="230" height="250" rx="16" fill="none" stroke="{INK}" stroke-width="4"/>')
        o.append(f'<line x1="{x}" y1="64" x2="{x+230}" y2="64" stroke="{INK}" stroke-width="3"/>')
        for k in range(3):
            o.append(f'<circle cx="{x+24+k*20}" cy="42" r="5" fill="{FAINT}"/>')
        o.append(f'<text x="{x+115}" y="190" text-anchor="middle" font-size="110" font-weight="700" fill="{a}">{lab}</text>')
    o.append(f'<path d="M160 296 L440 296" stroke="{MUTED}" stroke-width="3" marker-end="url(#aj)" marker-start="url(#aj)"/>')
    o.append(f'<text x="300" y="336" text-anchor="middle" font-size="22" fill="{MUTED}">both in view at once</text>')
    return "".join(o)

def d_field(a):
    # a large structure seen through a window
    o = []
    win = (170, 70, 260, 200)
    for r in range(6):
        for c in range(11):
            x, y = 30 + c * 54, 25 + r * 54
            inside = win[0] <= x <= win[0] + win[2] and win[1] <= y <= win[1] + win[3]
            o.append(f'<circle cx="{x}" cy="{y}" r="{11 if inside else 8}" fill="{a if inside else FAINT}"/>')
    o.append(f'<rect x="{win[0]-26}" y="{win[1]-26}" width="{win[2]+52}" height="{win[3]+52}" rx="18" fill="none" stroke="{INK}" stroke-width="4"/>')
    return "".join(o)

def d_verbosity(a):
    rows = [("MULTIPLY A BY B GIVING C", 24), ("c = a * b", 9)]
    o = []
    unit = 22
    for i, (t, n) in enumerate(rows):
        y = 70 + i * 150
        o.append(f'<text x="0" y="{y}" class="mono" font-size="34" fill="{INK}">{esc(t)}</text>')
        o.append(f'<rect x="0" y="{y+28}" width="{n*unit}" height="16" rx="8" fill="{a if i==0 else FAINT}"/>')
        o.append(f'<text x="{n*unit+16}" y="{y+43}" font-size="22" fill="{MUTED}">{n} symbols</text>')
    return f'<g transform="translate(30,10)">{"".join(o)}</g>'

def d_abstraction(a):
    # three stages: hating (no grouping), tolerant (optional group), hungry (group required first)
    o = []
    labels = ["hating", "tolerant", "hungry"]
    for i in range(3):
        x0 = 20 + i * 200
        shapes = [sq(x0 + 30, 110, 44, a if i else INK, rx=8),
                  f'<circle cx="{x0+128}" cy="132" r="23" fill="{a if i else INK}"/>',
                  f'<path d="M{x0+56} 230 L{x0+80} 190 L{x0+104} 230 Z" fill="{a if i else INK}" stroke="{a if i else INK}" stroke-width="6" stroke-linejoin="round"/>']
        if i == 1:
            o.append(f'<rect x="{x0+10}" y="86" width="150" height="166" rx="18" fill="none" stroke="{a}" stroke-width="4" stroke-dasharray="2 12" stroke-linecap="round"/>')
        if i == 2:
            o.append(f'<rect x="{x0+10}" y="86" width="150" height="166" rx="18" fill="none" stroke="{a}" stroke-width="5"/>')
            o.append(f'<rect x="{x0+10}" y="40" width="150" height="34" rx="10" fill="{a}"/>')
            o.append(f'<text x="{x0+85}" y="64" text-anchor="middle" font-size="20" font-weight="600" fill="#fff">define first</text>')
        o.extend(shapes)
        o.append(f'<text x="{x0+85}" y="300" text-anchor="middle" font-size="24" fill="{MUTED}">{labels[i]}</text>')
    return "".join(o)

def d_modification(a):
    # same items, new structure: regroup by a different property
    o = [arrowhead("am", MUTED)]
    left = [[a, a, "#8fc9a8"], [a, "#8fc9a8"]]
    def col(x, groups):
        y = 30
        for g in groups:
            o.append(f'<rect x="{x}" y="{y-14}" width="150" height="{len(g)*44+16}" rx="14" fill="none" stroke="{INK}" stroke-width="3"/>')
            for k, f in enumerate(g):
                o.append(f'<circle cx="{x+40}" cy="{y+20+k*44}" r="14" fill="{f}"/>')
                o.append(f'<rect x="{x+66}" y="{y+14+k*44}" width="60" height="12" rx="6" fill="{FAINT}"/>')
            y += len(g) * 44 + 46
    col(60, left)
    col(390, [[a, a, a], ["#8fc9a8", "#8fc9a8"]])
    o.append(f'<path d="M240 150 L360 150" stroke="{MUTED}" stroke-width="4" marker-end="url(#am)"/>')
    return "".join(o)

# ---------- more diagrams ----------
LIGHT = "#ecebe7"

def mono(x, y, text, size=34, fill=INK, anchor="start", weight=None):
    w = f' font-weight="{weight}"' if weight else ""
    return f'<text x="{x}" y="{y}" class="mono" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{w} xml:space="preserve">{esc(text)}</text>'

def label(x, y, text, size=22, fill=MUTED, anchor="middle", weight=400, style=""):
    st = f' font-style="{style}"' if style else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}"{st}>{esc(text)}</text>'

def check(cx, cy, r, col):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}"/>'
            f'<path d="M{cx-r*0.45} {cy} L{cx-r*0.1} {cy+r*0.35} L{cx+r*0.5} {cy-r*0.35}" fill="none" stroke="#fff" stroke-width="{max(2,r/4)}" stroke-linecap="round" stroke-linejoin="round"/>')

def d_discriminability(a):
    o = []
    hard = ["O", "0", "I", "l", "1"]
    for i, g in enumerate(hard):
        x = 95 + i * 95
        o.append(f'<rect x="{x-38}" y="20" width="76" height="96" rx="12" fill="{LIGHT}"/>')
        o.append(mono(x, 92, g, size=64, anchor="middle"))
    o.append(label(300, 150, "hard to tell apart"))
    easy = [("sq", 0), ("ci", 1), ("tr", 2), ("di", 3), ("ba", 4)]
    for k, i in easy:
        x, y = 95 + i * 95, 225
        if k == "sq": o.append(f'<rect x="{x-24}" y="{y-24}" width="48" height="48" rx="6" fill="{a}"/>')
        if k == "ci": o.append(f'<circle cx="{x}" cy="{y}" r="26" fill="{a}"/>')
        if k == "tr": o.append(f'<path d="M{x-28} {y+24} L{x} {y-26} L{x+28} {y+24} Z" fill="{a}"/>')
        if k == "di": o.append(f'<path d="M{x} {y-30} L{x+28} {y} L{x} {y+30} L{x-28} {y} Z" fill="{a}"/>')
        if k == "ba": o.append(f'<rect x="{x-32}" y="{y-10}" width="64" height="20" rx="10" fill="{a}"/>')
    o.append(label(300, 300, "easy to tell apart"))
    return "".join(o)

def d_traversability(a):
    o = [arrowhead("at", a)]
    pts = []
    for r in range(3):
        cols = range(5) if r % 2 == 0 else range(4, -1, -1)
        for c in cols:
            pts.append((80 + c * 110, 50 + r * 110))
    path = "M" + " L".join(f"{x} {y}" for x, y in pts[:10])
    o.append(f'<path d="{path}" fill="none" stroke="{a}" stroke-width="4" stroke-linejoin="round" marker-end="url(#at)"/>')
    for i, (x, y) in enumerate(pts):
        if i < 9: o.append(f'<circle cx="{x}" cy="{y}" r="20" fill="{a}"/>')
        elif i == 9: o.append(f'<circle cx="{x}" cy="{y}" r="20" fill="{PAPER}" stroke="{a}" stroke-width="5"/>')
        else: o.append(f'<circle cx="{x}" cy="{y}" r="20" fill="{PAPER}" stroke="{FAINT}" stroke-width="4"/>')
    return "".join(o)

def d_visibility(a):
    o = []
    vals = ["42", "17", "59"]
    for i, v in enumerate(vals):
        x = 60 + i * 170
        o.append(f'<rect x="{x}" y="170" width="150" height="90" rx="10" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>')
        o.append(f'<text x="{x+130}" y="230" text-anchor="end" font-size="40" font-weight="600" fill="{INK}">{v}</text>')
    # the hidden formula behind the third cell
    o.append(f'<rect x="{60+2*170+30}" y="40" width="190" height="80" rx="10" fill="none" stroke="{a}" stroke-width="3" stroke-dasharray="2 10" stroke-linecap="round"/>')
    o.append(mono(60 + 2 * 170 + 125, 92, "=A1+B1", size=28, fill=a, anchor="middle"))
    o.append(f'<path d="M{60+2*170+125} 124 L{60+2*170+90} 166" stroke="{a}" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round"/>')
    o.append(label(300, 310, "the value is shown; the formula is not"))
    return "".join(o)

def d_perceptual(a):
    o = []
    toks1 = [("if", INK), (" (", INK), ("x", INK), (" == ", INK), ('"a"', INK), (")", INK)]
    toks2 = [("if", a), (" (", MUTED), ("x", INK), (" == ", MUTED), ('"a"', "#2e8b57"), (")", MUTED)]
    for row, (toks, y) in enumerate([(toks1, 90), (toks2, 220)]):
        spans = "".join(f'<tspan fill="{c}"{" font-weight=\"700\"" if (row and t=="if") else ""}>{esc(t)}</tspan>' for t, c in toks)
        o.append(f'<text x="300" y="{y}" class="mono" font-size="52" text-anchor="middle" xml:space="preserve">{spans}</text>')
    o.append(label(300, 140, "every kind of item looks alike"))
    o.append(label(300, 270, "kinds coded by colour and weight"))
    return "".join(o)

def d_closeness(a):
    o = []
    cx, cy, r = 150, 160, 120
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>')
    import math
    for k in range(12):
        ang = math.radians(k * 30 - 90)
        o.append(f'<line x1="{cx+math.cos(ang)*(r-14)}" y1="{cy+math.sin(ang)*(r-14)}" x2="{cx+math.cos(ang)*(r-4)}" y2="{cy+math.sin(ang)*(r-4)}" stroke="{INK}" stroke-width="3"/>')
    for ang_deg, ln, w in [(5 * 30 + 1 - 90, 62, 7), (12 - 90, 92, 4)]:
        ang = math.radians(ang_deg)
        o.append(f'<line x1="{cx}" y1="{cy}" x2="{cx+math.cos(ang)*ln}" y2="{cy+math.sin(ang)*ln}" stroke="{INK}" stroke-width="{w}" stroke-linecap="round"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{INK}"/>')
    # day-progress bar
    x0, y0, bw = 320, 130, 260
    o.append(f'<rect x="{x0}" y="{y0}" width="{bw}" height="56" rx="12" fill="{LIGHT}"/>')
    o.append(f'<rect x="{x0}" y="{y0}" width="{bw*0.71}" height="56" rx="12" fill="{a}"/>')
    o.append(label(x0 + bw * 0.71 / 2, y0 + 38, "71%", size=24, fill="#fff", weight=600))
    o.append(label(x0 + bw / 2, y0 + 96, "of the day gone"))
    o.append(label(cx, 318, "just after 5 pm"))
    return "".join(o)

def d_hmo(a):
    o = []
    words = ["dog", "cat", "man", "stroked", "scratched", "ate"]
    xs = [30, 115, 200, 320, 455, 575]
    for x, w in zip(xs, words):
        o.append(label(x, 260, w, size=26, fill=INK, weight=500))
        o.append(f'<circle cx="{x}" cy="215" r="9" fill="{a}"/>')
    pairs = [(2, 3), (1, 4), (0, 5)]
    for k, (i, j) in enumerate(pairs):
        x1, x2 = xs[i], xs[j]
        h = 60 + k * 55
        o.append(f'<path d="M{x1} 205 C{x1} {205-h*1.3}, {x2} {205-h*1.3}, {x2} 205" fill="none" stroke="{a}" stroke-width="4" opacity="{1-k*0.25}"/>')
    o.append(label(300, 315, "three things held in mind before any is resolved"))
    return "".join(o)

def d_partition(a):
    o = []
    import random
    random.seed(4)
    chunks = [(120, 150), (300, 110), (480, 170)]
    for cx, cy in chunks:
        o.append(f'<rect x="{cx-80}" y="{cy-80}" width="160" height="160" rx="28" fill="{a}" opacity="0.1"/>')
        for dx, dy in [(-35, -30), (30, -38), (-28, 32), (36, 28), (0, 0)]:
            o.append(f'<circle cx="{cx+dx}" cy="{cy+dy}" r="13" fill="{a}"/>')
        o.append(f'<path d="M{cx-35} {cy-30} L{cx} {cy} L{cx+30} {cy-38} M{cx} {cy} L{cx-28} {cy+32} M{cx} {cy} L{cx+36} {cy+28}" fill="none" stroke="{a}" stroke-width="3"/>')
    o.append(f'<path d="M200 150 L220 110 M380 110 L400 170" stroke="{FAINT}" stroke-width="3" stroke-dasharray="2 8" stroke-linecap="round"/>')
    o.append(label(300, 310, "each chunk can be understood on its own"))
    return "".join(o)

def d_role(a):
    o = []
    rows = [("let x = y", "?"), ("let x = 0", "a running total?"), ("let x = 3.1415926", "circles!")]
    for i, (code, note) in enumerate(rows):
        y = 70 + i * 95
        o.append(mono(0, y, code, size=34))
        o.append(f'<line x1="380" y1="{y-12}" x2="408" y2="{y-12}" stroke="{FAINT}" stroke-width="3"/>')
        o.append(label(420, y, note, size=28, fill=a if i else MUTED, anchor="start", weight=500, style="italic"))
    return "".join(o)

def d_secondary(a):
    o = [arrowhead("as2", a)]
    o.append(sq(110, 80, 150, a, rx=18))
    o.append(f'<path d="M480 110 C 420 60, 330 70, 276 120" fill="none" stroke="{a}" stroke-width="4" stroke-linecap="round" marker-end="url(#as2)"/>')
    o.append(label(380, 165, "check this first!", size=34, fill=a, anchor="start", weight=500, style="italic"))
    o.append(f'<path d="M378 180 C 430 190, 520 176, 600 182" fill="none" stroke="{a}" stroke-width="3" stroke-linecap="round"/>')
    o.append(mono(110, 300, "01223 765 432", size=30, fill=INK))
    o.append(label(400, 300, "spacing, colour, notes", size=22, anchor="start"))
    return "".join(o)

def d_consistency(a):
    o = []
    pads = [("calculator", ["789", "456", "123"]), ("phone", ["123", "456", "789"])]
    for p, (name, rows) in enumerate(pads):
        x0 = 90 + p * 260
        for r, row in enumerate(rows):
            for c, ch in enumerate(row):
                x, y = x0 + c * 62, 20 + r * 62
                o.append(f'<rect x="{x}" y="{y}" width="52" height="52" rx="10" fill="{a if ch in "123" else LIGHT}"/>')
                o.append(label(x + 26, y + 36, ch, size=26, fill="#fff" if ch in "123" else INK, weight=600))
        o.append(f'<rect x="{x0+62}" y="{20+3*62}" width="52" height="52" rx="10" fill="{LIGHT}"/>')
        o.append(label(x0 + 88, 20 + 3 * 62 + 36, "0", size=26, fill=INK, weight=600))
        o.append(label(x0 + 88, 312, name))
    o.append(label(300, 130, "≠", size=56, fill=MUTED))
    return "".join(o)

def d_startup(a):
    o = [arrowhead("asu", MUTED)]
    steps = ["name", "email", "password", "title", "theme"]
    for i, s in enumerate(steps):
        x = 30 + i * 92
        o.append(f'<rect x="{x}" y="{200 - i*30}" width="78" height="{60 + i*30}" rx="10" fill="{LIGHT}"/>')
        o.append(label(x + 39, 290, s, size=18))
    o.append(f'<rect x="{30+5*92+10}" y="40" width="100" height="220" rx="14" fill="{a}"/>')
    o.append(label(30 + 5 * 92 + 60, 160, "post", size=24, fill="#fff", weight=600))
    o.append(label(30 + 5 * 92 + 60, 290, "real work", size=18, fill=a, weight=600))
    o.append(label(250, 30, "before you can begin", size=22, anchor="middle"))
    return "".join(o)

def d_error(a):
    o = []
    o.append(mono(40, 90, "accommodation = 12", size=38))
    cw = 22.8
    o.append(mono(40, 200, "accomodation = 14", size=38))
    cx = 40 + 5 * cw
    o.append(f'<path d="M{cx-12} 232 L{cx} 214 L{cx+12} 232" fill="none" stroke="{a}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    o.append(label(cx - 12, 270, "one m missing: a second, silent variable", size=22, fill=a, anchor="start", weight=500))
    return "".join(o)

def d_premature(a):
    o = [arrowhead("apc", a)]
    o.append(f'<circle cx="80" cy="170" r="22" fill="{a}"/>')
    o.append(f'<path d="M102 170 C 180 170, 180 70, 250 70" fill="none" stroke="{a}" stroke-width="4" marker-end="url(#apc)"/>')
    o.append(f'<rect x="262" y="40" width="120" height="60" rx="12" fill="{a}"/>')
    o.append(label(322, 80, "press 1", size=22, fill="#fff", weight=600))
    for i, y in enumerate([170, 270]):
        o.append(f'<path d="M102 170 C 180 170, 180 {y}, 250 {y}" fill="none" stroke="{FAINT}" stroke-width="4" stroke-dasharray="2 10" stroke-linecap="round"/>')
        o.append(f'<rect x="262" y="{y-30}" width="120" height="60" rx="12" fill="none" stroke="{FAINT}" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round"/>')
        o.append(label(322, y + 10, "?", size=30, fill=MUTED, weight=600))
    o.append(label(400, 78, "chosen", size=22, fill=a, weight=500, anchor="start"))
    o.append(label(400, 228, "options not yet heard", size=22, anchor="start"))
    return "".join(o)

def d_progressive(a):
    o = []
    for row, y in enumerate([60, 170]):
        for i in range(5):
            x = 60 + i * 100
            o.append(sq(x, y, 64, "none", stroke=INK, sw=4))
            if row == 1:
                o.append(check(x + 32, y + 96, 15, a))
        if row == 0:
            o.append(check(60 + 4 * 100 + 110, y + 32, 15, FAINT))
    o.append(label(300, 34, "feedback only at the end", size=22))
    o.append(label(300, 330, "check as you go", size=22, fill=a, anchor="middle", weight=500))
    return "".join(o)

def d_provisional(a):
    o = []
    xs = [40, 230, 420]
    labs = ["maybe", "probably", "definitely"]
    for i, x in enumerate(xs):
        if i == 0:
            o.append(f'<rect x="{x}" y="60" width="140" height="140" rx="16" fill="none" stroke="{a}" stroke-width="4" stroke-dasharray="2 12" stroke-linecap="round"/>')
        elif i == 1:
            o.append(f'<rect x="{x}" y="60" width="140" height="140" rx="16" fill="{a}" fill-opacity="0.15" stroke="{a}" stroke-width="4" stroke-dasharray="18 10"/>')
        else:
            o.append(f'<rect x="{x}" y="60" width="140" height="140" rx="16" fill="{a}"/>')
        o.append(label(x + 70, 250, labs[i], size=24, fill=a if i == 2 else MUTED, weight=500 if i == 2 else 400))
    return "".join(o)

# ---------- activity diagrams ----------
def d_search(a):
    o = []
    import itertools
    for r in range(4):
        for c in range(8):
            x, y = 40 + c * 72, 30 + r * 72
            target = (r, c) == (2, 5)
            if (r + c) % 3 == 0: o.append(f'<rect x="{x}" y="{y}" width="36" height="36" rx="6" fill="{a if target else FAINT}"/>')
            elif (r + c) % 3 == 1: o.append(f'<circle cx="{x+18}" cy="{y+18}" r="18" fill="{a if target else FAINT}"/>')
            else: o.append(f'<path d="M{x} {y+36} L{x+18} {y} L{x+36} {y+36} Z" fill="{a if target else FAINT}"/>')
    tx, ty = 40 + 5 * 72 + 18, 30 + 2 * 72 + 18
    o.append(f'<circle cx="{tx}" cy="{ty}" r="44" fill="none" stroke="{INK}" stroke-width="5"/>')
    o.append(f'<line x1="{tx+32}" y1="{ty+32}" x2="{tx+70}" y2="{ty+70}" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>')
    return "".join(o)

def d_comparison(a):
    o = []
    left = [1, 1, 1, 1, 1]
    right = [1, 0, 1, 1, 2]
    for col, (x0, data) in enumerate([(90, left), (340, right)]):
        o.append(f'<rect x="{x0}" y="20" width="170" height="290" rx="16" fill="none" stroke="{INK}" stroke-width="4"/>')
        for i, d in enumerate(data):
            y = 50 + i * 52
            if d == 0:
                o.append(f'<rect x="{x0+24}" y="{y}" width="122" height="22" rx="11" fill="none" stroke="{a}" stroke-width="3" stroke-dasharray="2 8" stroke-linecap="round"/>')
            else:
                o.append(f'<rect x="{x0+24}" y="{y}" width="{122 if d==1 else 80}" height="22" rx="11" fill="{a if d==2 else FAINT}"/>')
    for i in (1, 4):
        y = 61 + i * 52
        o.append(f'<line x1="270" y1="{y}" x2="330" y2="{y}" stroke="{a}" stroke-width="3" stroke-dasharray="2 8" stroke-linecap="round"/>')
    return "".join(o)

def d_transcription(a):
    o = [arrowhead("atr", MUTED)]
    for i, w in enumerate(["One", "Two", "Three"]):
        y = 80 + i * 90
        o.append(label(150, y, w, size=40, fill=INK, style="italic", weight=500))
        o.append(f'<circle cx="450" cy="{y-14}" r="30" fill="{a}"/>')
        o.append(label(450, y - 3, str(i + 1), size=30, fill="#fff", weight=700))
    o.append(f'<path d="M250 156 L370 156" stroke="{MUTED}" stroke-width="4" marker-end="url(#atr)"/>')
    return "".join(o)

def d_increment(a):
    o = []
    for i in range(4):
        y = 30 + i * 62
        last = i == 3
        o.append(f'<rect x="170" y="{y}" width="260" height="48" rx="10" fill="{a if last else LIGHT}"/>')
        o.append(f'<rect x="190" y="{y+18}" width="{120 if not last else 140}" height="12" rx="6" fill="{"#fff" if last else FAINT}"/>')
    o.append(label(135, 30 + 3 * 62 + 36, "+", size=48, fill=a, weight=700))
    o.append(label(300, 320, "more of the same, same structure"))
    return "".join(o)

def d_expl_design(a):
    o = []
    o.append(f'<circle cx="60" cy="70" r="16" fill="{a}"/>')
    o.append(f'<path d="M60 86 C 60 160, 200 120, 230 180 S 140 280, 300 270 S 480 140, 400 120 S 470 300, 540 260" fill="none" stroke="{a}" stroke-width="4" stroke-dasharray="14 12" stroke-linecap="round"/>')
    o.append(f'<path d="M526 246 L554 274 M554 246 L526 274" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>')
    o.append(label(540, 320, "I'll know it when I get there", size=20, anchor="end"))
    return "".join(o)

def d_expl_under(a):
    o = []
    nodes = {"r": (300, 40), "a": (160, 140), "b": (440, 140), "c": (90, 250), "d": (230, 250), "e": (370, 250), "f": (510, 250)}
    edges = [("r", "a"), ("r", "b"), ("a", "c"), ("a", "d"), ("b", "e"), ("b", "f")]
    known = {"r", "a", "d"}
    for p, q in edges:
        (x1, y1), (x2, y2) = nodes[p], nodes[q]
        kn = p in known and q in known
        dash = "" if kn else ' stroke-dasharray="2 10" stroke-linecap="round"'
        o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{a if kn else FAINT}" stroke-width="4"{dash}/>')
    for k, (x, y) in nodes.items():
        if k in known: o.append(f'<circle cx="{x}" cy="{y}" r="24" fill="{a}"/>')
        else:
            o.append(f'<circle cx="{x}" cy="{y}" r="24" fill="{PAPER}" stroke="{FAINT}" stroke-width="4"/>')
            o.append(label(x, y + 9, "?", size=24, fill=MUTED, weight=600))
    o.append(label(300, 320, "what is it about? how does it work?"))
    return "".join(o)

MM = "Matters most for: "
CARDS = [
 # Searching
 dict(slug="S1-discriminability", num="S1", group="searching", title="Discriminability",
      tagline="Can you tell the symbols apart?",
      body="Easily confused symbols slow down search and comparison and invite copying errors. Familiarity matters too: we know where to look in letters we are used to.",
      footer=MM+"Searching · Comparison · Transcription", diagram=d_discriminability),
 dict(slug="S2-field-of-view", num="S2", group="searching", title="Field of view",
      tagline="How much can be seen at once",
      body="From pin-hole to panorama. Searching is easiest when most of the structure is in view; a wide field of view is hard to achieve in sound.",
      footer=MM+"Searching · Incrementation", diagram=d_field),
 dict(slug="S3-traversability", num="S3", group="searching", title="Traversability",
      tagline="Can you visit every item at least once?",
      body="How much work and memory it takes to go through everything methodically, leaving nothing out. A pile of address cards is traversable; Wikipedia is not.",
      footer=MM+"Searching · Comparison", diagram=d_traversability),
 dict(slug="S4-visibility", num="S4", group="searching", title="Visibility",
      tagline="Is it there to be seen, rather than hidden?",
      body="Something is visible if it is on show, not tucked away. A spreadsheet shows the values of its cells, but not, at the same time, the formulas inside them.",
      footer=MM+"Searching · Exploratory understanding", diagram=d_visibility),
 dict(slug="S5-C8-juxtaposability", num="S5 · C8", group=["searching", "changing"], title="Juxtaposability",
      tagline="Can I put related things side by side?",
      body="Seeing two parts of the structure at the same time, even when they live far apart. Wizards that hide your earlier answers have poor juxtaposability.",
      footer=MM+"Comparison · Incrementation · Exploratory understanding", diagram=d_juxta),
 # Understanding
 dict(slug="U1-perceptual-coding", num="U1", group="understanding", title="Perceptual coding",
      tagline="Can you see what kind of thing each symbol is?",
      body="Colour, shape, size and spacing can tell you what kind of item each symbol is and how items relate. Delete the spaces between words and readingsuddenlygetsmuchharder.",
      footer=MM+"Searching · Understanding", diagram=d_perceptual),
 dict(slug="U2-closeness-of-mapping", num="U2", group="understanding", title="Closeness of mapping",
      tagline="How close is the representation to what it represents?",
      body="Just after 5 pm, about 71% of the day has gone. A clock face and a progress bar both show the time, but only one shows how much of the day is used up.",
      footer=MM+"Exploratory understanding · Comparison · Modification", diagram=d_closeness),
 dict(slug="U3-hard-mental-operations", num="U3", group="understanding", title="Hard mental operations",
      tagline="High demand on cognitive resources",
      body="Too many things to keep track of at once. “The dog the cat the man stroked scratched ate the bone” is grammatical, but suddenly very hard to parse.",
      footer=MM+"Transcription · Exploratory understanding", diagram=d_hmo),
 dict(slug="U4-hidden-dependencies", num="U4", group="understanding", title="Hidden dependencies",
      tagline="Important links between entities are not visible",
      body="Change one thing and something seemingly unconnected changes too. Any spreadsheet cell may draw on any other, and the number does not say where it came from.",
      footer=MM+"Exploratory understanding · Modification", diagram=d_hidden),
 dict(slug="U5-partitionability", num="U5", group="understanding", title="Partitionability",
      tagline="Can I understand something bit by bit?",
      body="A notation that groups related parts together and apart from the rest lets you take it in a chunk at a time, like the stages of a well-drawn circuit diagram.",
      footer=MM+"Exploratory understanding", diagram=d_partition),
 dict(slug="U6-role-expressiveness", num="U6", group="understanding", title="Role-expressiveness",
      tagline="Can you infer what each part is for?",
      body="Some components announce their purpose; others only reveal it when something goes wrong, like the overflow pipe on an old toilet cistern.",
      footer=MM+"Modification · Exploratory understanding", diagram=d_role),
 dict(slug="U7-secondary-notation", num="U7", group="understanding", title="Secondary notation",
      tagline="Extra meaning outside the formal syntax",
      body="Comments, layout, colour and spacing that are not part of the formal meaning but help the reader. Phone numbers are grouped in threes and fours to be readable.",
      footer="Helps understanding; can hinder Comparison", note="Essential for collaboration, but a risk to consistency.", diagram=d_secondary),
 dict(slug="U8-consistency", num="U8", group="understanding", title="Consistency",
      tagline="Are similar goals reached in similar ways?",
      body="A consistent notation lets you learn a few methods that generalise and guess the whole from the part. A watch that sets its alarm the same way it sets its time is consistent.",
      footer="An earlier dimension, retired from the book’s main list (Part 3)", diagram=d_consistency),
 # Changing the information
 dict(slug="C1-start-up-effort", num="C1", group="changing", title="Start-up effort",
      tagline="Work needed before you can begin",
      body="A spreadsheet has almost none: open it and type. A blog needs a name, an email, a password, a title and a theme before the first post.",
      footer="Matters most for newcomers and brief use", diagram=d_startup),
 dict(slug="C2-verbosity", num="C2", group="changing", title="Verbosity",
      tagline="Succinctness of language, quickness of symbol-shapes",
      body="How much has to be written, and how fast it can be written. Verbose notations are slow to write and fill working memory; very terse ones are easy to misread.",
      footer=MM+"Transcription · Exploratory design   (formerly ‘Diffuseness’)", diagram=d_verbosity),
 dict(slug="C3-viscosity", num="C3", group="changing", title="Viscosity",
      tagline="Resistance to change",
      body="How much work it takes to make what you see as a single change. With find-and-replace, turning Catch-18 into Catch-22 is trivial; in a handwritten manuscript it is a long job.",
      footer=MM+"Incrementation · Modification · Exploratory design", diagram=d_viscosity),
 dict(slug="C4-error-proneness", num="C4", group="changing", title="Error-proneness",
      tagline="The notation invites mistakes",
      body="Some notations make slips easy and hard to spot. Where names need no declaring, a misspelt name quietly becomes a new variable instead of an error.",
      footer=MM+"Transcription", diagram=d_error),
 dict(slug="C5-premature-commitment", num="C5", group="changing", title="Premature commitment",
      tagline="Deciding before you are ready",
      body="Having to choose before enough information is to hand. Telephone menus ask you to press 1 before you have heard the other options.",
      footer=MM+"Incrementation · Modification · Exploratory design", diagram=d_premature),
 dict(slug="C6-progressive-evaluation", num="C6", group="changing", title="Progressive evaluation",
      tagline="Can work-to-date be checked at any time?",
      body="Spreadsheets recompute at every opportunity, so you can build a solution bit by bit; some systems only give feedback once everything is finished.",
      footer=MM+"Exploratory design · Modification", diagram=d_progressive),
 dict(slug="C7-provisionality", num="C7", group="changing", title="Provisionality",
      tagline="Room for ‘probably something like this’",
      body="Allowing different degrees of commitment. Pencil sketches say ‘something like this goes about here’; a to-do list with only ‘done’ and ‘not done’ cannot say ‘started’.",
      footer=MM+"Exploratory design", diagram=d_provisional),
 # Changing the notation
 dict(slug="N1-abstraction-gradient", num="N1", group="notation", title="Abstraction gradient",
      tagline="Pressure to create and use abstractions",
      body="Abstraction-hating notations offer no way to group things; tolerant ones allow it; hungry ones demand abstractions before you can begin. Abstractions cut viscosity but add start-up effort.",
      footer=MM+"Exploratory design (needs low abstraction hunger)", diagram=d_abstraction),
 # Activities
 dict(slug="A1-search", num="A1", group="activity", title="Search",
      tagline="Hunting for a known target",
      body="Finding something you know is there: a name in a list, a definition in a program, the place where the author explained who Mavis is.",
      footer="Needs: Discriminability · Visibility · Field of view · Traversability", diagram=d_search),
 dict(slug="A2-comparison", num="A2", group="activity", title="Comparison",
      tagline="Looking for similarities and differences",
      body="Checking whether two things are the same, or listing how they differ: this year’s timetable against last year’s, or which number is missing from your new phone.",
      footer="Needs: Juxtaposability · Discriminability", diagram=d_comparison),
 dict(slug="A3-transcription", num="A3", group="activity", title="Transcription",
      tagline="Copying from one notation to another",
      body="No information is added or taken away, at least ideally. Copying an address is easy; finding every door in an architect’s plan and listing it is not.",
      footer="Needs: Discriminability · low Error-proneness · low Verbosity", diagram=d_transcription),
 dict(slug="A4-incrementation", num="A4", group="activity", title="Incrementation",
      tagline="Adding more without changing the structure",
      body="Adding more of the same: another name on a list, another recipe in a collection, or, of course, taking one away.",
      footer="Needs: Juxtaposability · low Viscosity · low Premature commitment", diagram=d_increment),
 dict(slug="A5-modification", num="A5", group="activity", title="Modification",
      tagline="Changing the structure",
      body="Reorganising the information while keeping its content: regrouping detective novelists by country instead of by genre. Also known as refactoring.",
      footer="Hurt most by: Viscosity · Premature commitment · Hidden dependencies", diagram=d_modification),
 dict(slug="A6-exploratory-design", num="A6", group="activity", title="Exploratory design",
      tagline="Learning from the sketch what the next draft should be",
      body="The goal is not well defined and is found along the way. It combines many of the problems of search, incrementation and modification.",
      footer="Needs: Progressive evaluation · Provisionality · low Viscosity", diagram=d_expl_design),
 dict(slug="A7-exploratory-understanding", num="A7", group="activity", title="Exploratory understanding",
      tagline="Discovering what it’s about and how it works",
      body="Studying an unfamiliar information structure to find out what it is about, how it works or how it is put together.",
      footer="Needs: Closeness of mapping · Visibility · few Hidden dependencies", diagram=d_expl_under),
]

if __name__ == "__main__":
    only = set(sys.argv[2:])
    for c in CARDS:
        if only and c["slug"] not in only: continue
        open(os.path.join(OUT, c["slug"] + ".svg"), "w").write(card(c))
    print("ok", len(CARDS))
