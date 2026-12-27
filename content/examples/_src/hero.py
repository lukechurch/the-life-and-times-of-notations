#!/usr/bin/env python3
"""Draws the hero image of each case study: content/examples/<slug>/hero.png (1600 x 900).

    python3 content/examples/_src/hero.py            all of them
    python3 content/examples/_src/hero.py juggling   just one

Shared vocabulary: black = the notation's own marks, grey = the world it describes,
colour = the point of the text. Colours and fonts are those of the cards.
Needs Google Chrome, which renders the drawing to PNG.
"""
import pathlib,subprocess,sys,tempfile
HERE=pathlib.Path(__file__).resolve()
FONTS=HERE.parents[3]/'CDs Cards/src'
CHROME='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
INK,MUTED,FAINT,PAPER,LIGHT="#1d1d22","#6b6b73","#d8d5cf","#fbfaf7","#ecebe7"
SE,UN,CH,NO,AC="#1f6f8b","#5a4fcf","#b3202a","#c46a12","#2e8b57"
W,H=1600,900
def svg(b): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{PAPER}"/>{b}</svg>'
def P(d,c=INK,w=6,x=''): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
def C(x,y,r,f,e=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {e}/>'
def T(x,y,s,t,f=INK,a='middle',fam='M',e=''): return f'<text x="{x}" y="{y}" font-size="{s}" fill="{f}" text-anchor="{a}" font-family="{fam}" {e}>{t}</text>'
def rot(x,y,a,b): return f'<g transform="translate({x} {y}) rotate({a})">{b}</g>'
def head(x,y,a,c,s=16): return rot(x,y,a,f'<path d="M0 0L{-s*1.7} {-s*.8}L{-s*1.7} {s*.8}Z" fill="{c}"/>')
def aero():
    b=C(120,230,13,INK)+P('M120 230H200L320 110H440Q480 110 480 150V290Q480 330 520 330H1180A110 110 0 1 0 1102 142')
    b+=P('M1102 142L564 680H400A110 110 0 1 1 401 680H175')+head(150,680,180,INK)
    b+=P('M462 195q18 -14 36 0q-18 14 -36 0M462 225q18 -14 36 0',INK,4)   # spin
    b+=P('M800 412q34 4 32 34',INK,5)                                      # half roll
    for x,y,t in((315,320,'d'),(655,250,'iv.s'),(1180,256,'c'),(400,606,'o')): b+=T(x,y,110,t,NO)
    return f'<g transform="translate(-3 -8) scale(1.15)">{b}</g>'
def cld():
    b=''
    def rabbit(x,y,s,c): return f'<g transform="translate({x} {y}) scale({s})" fill="{c}"><ellipse cx="0" cy="8" rx="17" ry="13"/><circle cx="15" cy="-6" r="9"/><ellipse cx="10" cy="-24" rx="4" ry="13" transform="rotate(-12 10 -24)"/><ellipse cx="19" cy="-24" rx="4" ry="13" transform="rotate(10 19 -24)"/></g>'
    def lett(x,y,s,c): return f'<g transform="translate({x} {y}) scale({s})" fill="{c}"><circle cx="-10" cy="0" r="12"/><circle cx="10" cy="0" r="12"/><circle cx="0" cy="-10" r="12"/><circle cx="0" cy="8" r="13"/></g>'
    for i in range(9): b+=rabbit(300+(i%3)*85,385+(i//3)*85,1.35,'#8d8a84')
    for i in range(4): b+=lett(1190+(i%2)*100,430+(i//2)*100,1.5,'#8d8a84')
    b+=P('M430 270C600 90 1010 90 1190 300',CH,11)+head(1203,318,55,CH,24)
    b+=P('M1200 640C1010 830 600 830 420 650',SE,11)+head(405,634,-134,SE,24)
    b+=T(812,120,76,'O',CH)+T(812,850,76,'S',SE)
    b+=P('M812 400a62 62 0 1 1 -60 46',INK,6)+head(748,466,110,INK,15)+T(812,486,66,'B')
    return b
def shield(x,y,s,f1,f2,st):
    d='M-80 -100H80V0C80 60 40 95 0 115C-40 95 -80 60 -80 0Z'
    i=f'c{int(x)}'
    return f'<g transform="translate({x} {y}) scale({s})"><clipPath id="{i}"><path d="{d}"/></clipPath><path d="{d}" fill="{f1}"/><rect x="-80" y="-34" width="160" height="58" fill="{f2}" clip-path="url(#{i})"/><path d="{d}" fill="none" stroke="{st}" stroke-width="{5/s}"/></g>'
def herald():
    b=''
    xs=[230,610,990,1370]
    b+=P('M230 600H1370',FAINT,5)
    for x,yr in zip(xs,(1400,1600,1800,2000)):
        b+=shield(x,330,1.6,'#e2b33c','#24579c',INK)+C(x,600,13,INK)+T(x,660,36,yr,MUTED,fam='I')
    b+=f'<text x="800" y="800" font-size="78" text-anchor="middle" font-family="M" fill="{INK}"><tspan fill="#b8861b">Or</tspan>, a fess <tspan fill="#24579c">azure</tspan></text>'
    return b
def juggle():
    b='';cs=[CH,AC,SE]
    # picture
    b+=P('M130 640C160 180 400 180 440 640',FAINT,5)+P('M180 640C220 180 460 180 490 640',FAINT,5)
    b+=C(240,356,34,cs[0])+C(395,366,34,cs[1])+C(472,585,34,cs[2])
    b+=P('M85 640q60 60 125 0',INK,10)+P('M410 640q60 60 125 0',INK,10)
    # ladder
    L,Rr=720,960;ys=[215+i*68 for i in range(8)]
    b+=P(f'M{L} 175V735M{Rr} 175V735',INK,7)
    for y in ys: b+=P(f'M{L} {y}H{Rr}',FAINT,4)
    for i in range(5):
        a,z=(L,Rr) if i%2==0 else (Rr,L)
        b+=P(f'M{a} {ys[i]}L{z} {ys[i]+68*3}',cs[i%3],8)+C(a,ys[i],13,cs[i%3])
    b+=T(1340,640,560,'3',NO,fam='M')
    return b
def knit():
    # the chart from the article: one row per digit, read from the bottom, columns numbered 9 to 0
    b='';digits=[0,6,0,9,2,2,0,5,0,1,2,1,0,7];cw,rh=86,52;x0=150;y0=86
    for r,d in enumerate(digits):
        for c in range(10):
            x=x0+c*cw;y=y0+(13-r)*rh;on=9-c==d
            if on: b+=''.join(f'<rect x="{x+9}" y="{y+dy}" width="{cw-18}" height="15" rx="7.5" fill="{UN if r<6 else '#b9b5ac'}"/>' for dy in (9,29))
            else: b+=P(f'M{x+18} {y+9}L{x+cw/2} {y+40}L{x+cw-18} {y+9}','#dedbd4',12)
    for i,l in enumerate('FIVEAUG'):
        y=y0+(12-2*i)*rh+rh
        if i<3: b+=P(f'M1060 {y-34}V{y+34}',UN,6)+T(1180,y+32,92,l,UN)
        else: b+=P(f'M1060 {y-34}V{y+34}',FAINT,6)+P(f'M1158 {y}H1202',FAINT,8)
    return f'<g transform="translate(120 0)">{b}</g>'
def digits():
    b='';good='9781781574041';bad='9781781754041';x=lambda i:128+i*112
    for i,(g,z) in enumerate(zip(good,bad)):
        sw=i in(7,8);last=i==12
        if last: b+=f'<rect x="{x(i)-50}" y="190" width="100" height="150" rx="14" fill="{AC}"/><rect x="{x(i)-50}" y="570" width="100" height="150" rx="14" fill="{CH}"/>'
        b+=T(x(i),308,120,g,'#fff' if last else NO if sw else INK)+T(x(i),688,120,z,'#fff' if last else NO if sw else INK)
        if not sw and not last: b+=P(f'M{x(i)} 360V545',FAINT,5)
    b+=P(f'M{x(7)} 360C{x(7)} 450 {x(8)} 450 {x(8)} 545M{x(8)} 360C{x(8)} 450 {x(7)} 450 {x(7)} 545',NO,9)
    k=x(12); return b+P(f'M{k-24} 130l16 18l34 -40',AC,11)+P(f'M{k-20} 770l40 40m0 -40l-40 40',CH,11)
def strata():
    A,B_,Z=SE,'#e2b33c','#8d8a84'
    b='<clipPath id="mp"><rect x="200" y="70" width="1200" height="400" rx="6"/></clipPath><g clip-path="url(#mp)">'
    b+=f'<rect x="200" y="70" width="1200" height="400" fill="{B_}"/><path d="M200 70H470C530 170 440 210 500 270C540 330 470 400 520 470H200Z" fill="{Z}"/>'
    b+=f'<ellipse cx="730" cy="270" rx="90" ry="70" fill="{A}"/><path d="M1400 110C1240 90 1010 170 980 270C960 370 1110 440 1220 430C1300 425 1330 400 1400 400Z" fill="{A}"/></g>'
    b+=P('M200 270H1400',INK,5,'stroke-dasharray="4 18"')
    prof='M200 735C260 755 330 760 380 745C440 728 470 735 500 725C560 700 590 640 640 610C700 585 770 585 820 610C870 650 920 650 980 610C1060 545 1160 520 1230 525C1300 530 1350 540 1400 555V840H200Z'
    b+=f'<clipPath id="pr"><path d="{prof}"/></clipPath><g clip-path="url(#pr)"><rect x="200" y="480" width="1200" height="130" fill="{A}"/><rect x="200" y="610" width="1200" height="115" fill="{B_}"/><rect x="200" y="725" width="1200" height="120" fill="{Z}"/></g>'
    b+=P('M500 270V725M640 270V610M820 270V610M980 270V610',INK,3,'stroke-dasharray="2 12"')+P(prof,INK,7)+f'<rect x="200" y="70" width="1200" height="400" rx="6" fill="none" stroke="{INK}" stroke-width="7"/>'
    return b+T(150,288,56,'A')+T(1450,288,56,'B')
def formats():
    b='';rows=(('item','price'),('crumpet','2'),('jam','5'))
    for r,(u,v) in enumerate(rows):
        y=60+r*82
        b+=f'<rect x="530" y="{y}" width="340" height="82" fill="{LIGHT if r==0 else '#fff'}" stroke="{INK}" stroke-width="4"/><rect x="870" y="{y}" width="200" height="82" fill="{LIGHT if r==0 else '#fff'}" stroke="{INK}" stroke-width="4"/>'+T(700,y+56,44,u)+T(970,y+56,44,v)
    b+=P('M700 330C700 390 270 350 270 425M800 330V425M900 330C900 390 1310 350 1310 425',FAINT,6)
    def code(x,s,lines,c):
        o=''
        for i,l in enumerate(lines):
            t=''.join(f'<tspan fill="{INK if k%2 else c}">{w.replace('&','&amp;').replace('<','&lt;')}</tspan>' for k,w in enumerate(l.split('|')))
            o+=f'<text x="{x}" y="{500+i*58}" font-size="{s}" font-family="M" xml:space="preserve">{t}</text>'
        return o
    b+=code(150,38,('|item|,|price','|crumpet|,|2','|jam|,|5'),CH)
    b+=code(500,38,('[ {"|item|": "|crumpet|",','    "|price|": |2|},','  {"|item|": "|jam|",','    "|price|": |5|} ]'),UN)
    b+=code(1110,38,('<|item|>|crumpet','  <|price|>|2|</|price|>','</|item|>','<|item|>|jam','  <|price|>|5|</|price|>','</|item|>'),SE)
    return b
def shorthand():
    b=''
    for y,t in((230,'be'),(490,'by'),(750,'but')):
        b+=T(330,y+45,190,t)+P(f'M520 {y}C760 {y} 780 450 960 450',FAINT,7)
    return b+head(1000,450,0,FAINT,24)+P('M1330 150C1160 330 1100 540 1150 760',CH,20)
def sheet():
    b='';cw,rh,x0,y0=250,104,190,110
    for c in range(5): b+=f'<rect x="{x0+c*cw}" y="{y0-64}" width="{cw}" height="64" fill="{LIGHT}"/>'+T(x0+c*cw+cw/2,y0-18,36,'ABCDE'[c],MUTED)
    for r in range(7): b+=f'<rect x="{x0-90}" y="{y0+r*rh}" width="90" height="{rh}" fill="{LIGHT}"/>'+T(x0-45,y0+r*rh+66,36,r+1,MUTED)
    b+=''.join(P(f'M{x0+c*cw} {y0-64}V{y0+7*rh}',FAINT,3) for c in range(6))+''.join(P(f'M{x0-90} {y0+r*rh}H{x0+5*cw}',FAINT,3) for r in range(8))
    cols=((12,7,31,4,18,9,26),(3,14,8,21,5,46,11),(40,2,17,33,6,25,13),(5,19,28,1,37,10,22),(16,8,3,24,15,30,9))
    for c,col in enumerate(cols):
        for r,v in enumerate(col):
            if (c,r)!=(1,5): b+=T(x0+(c+1)*cw-28,y0+r*rh+70,50,v,INK if c==1 and 1<=r<=3 else '#a3a09a',a='end')
    b+=f'<rect x="{x0+cw+5}" y="{y0+rh+5}" width="{cw-10}" height="{3*rh-10}" rx="8" fill="{SE}" fill-opacity=".1" stroke="{SE}" stroke-width="9"/>'
    b+=P(f'M{x0+cw*1.3} {y0+4*rh+6}V{y0+5*rh-26}',SE,9)+head(x0+cw*1.3,y0+5*rh-6,90,SE,20)
    b+=f'<rect x="{x0+cw}" y="{y0+5*rh}" width="{cw*2}" height="{rh}" fill="#fff" stroke="{CH}" stroke-width="10"/>'
    return b+T(x0+cw+26,y0+5*rh+70,52,'=SUM(',CH,'start')+T(x0+cw+182,y0+5*rh+70,52,'B2:B4',SE,'start')+T(x0+cw+338,y0+5*rh+70,52,')',CH,'start')
DRAW={'codings':digits,'geology':strata,'interchange-formats':formats,'shorthands':shorthand,'spreadsheets':sheet,'aerobatics':aero,'causal-loop-diagrams':cld,'heraldic-blazonry':herald,'juggling':juggle,'steganography':knit}
CSS=f"<meta charset=utf-8><style>@font-face{{font-family:M;src:url('{(FONTS/'Mono.woff2').as_uri()}')}}@font-face{{font-family:I;src:url('{(FONTS/'Inter-Medium.woff2').as_uri()}')}}body{{margin:0}}</style>"
for slug in sys.argv[1:] or DRAW:
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
        page=pathlib.Path(t)/'hero.html';page.write_text(CSS+svg(DRAW[slug]()))
        subprocess.run([CHROME,'--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',f'--user-data-dir={t}/chrome',f'--window-size={W},{H}',f"--screenshot={HERE.parents[1]/slug/'hero.png'}",page.as_uri()],capture_output=True,timeout=60,check=True)
    print(slug)
