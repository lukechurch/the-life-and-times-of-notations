#!/usr/bin/env python3
"""Draws figures for the case studies: content/examples/<slug>/<name>.png.

    python3 content/examples/_src/figures.py                 all of them
    python3 content/examples/_src/figures.py codings         one case study

These replace pictures we had no permission to publish, or that were too small.
Needs Google Chrome, which renders each drawing to PNG at twice its size.
"""
import datetime,pathlib,re,subprocess,sys,tempfile,zipfile
import xml.etree.ElementTree as ET
HERE=pathlib.Path(__file__).resolve()
FONTS=HERE.parents[3]/'CDs Cards/src'
CHROME='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
INK,MUTED,FAINT="#1d1d22","#6b6b73","#d8d5cf"
BLUE,RED="#1f6f8b","#b3202a"
def L(d,w=3,c=INK,f='none',x=''): return f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
def T(x,y,t,s=20,a='middle',c=INK,x_=''): return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{c}" {x_}>{t}</text>'
def R(x,y,w,h,f='none',c=INK,sw=2,rx=0,x_=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="{c}" stroke-width="{sw}" rx="{rx}" {x_}/>'

# ---- codings
def resistor():
    b=L('M20 100H820',9,'#8b8b90')
    b+='<path d="M190 52Q160 40 150 70V130Q160 160 190 148Q220 140 250 140H590Q620 140 650 148Q680 160 690 130V70Q680 40 650 52Q620 60 590 60H250Q220 60 190 52Z" fill="#e6c89a" stroke="#1d1d22" stroke-width="2.5"/>'
    for i,(x,c,n,t) in enumerate(((270,'#c8202c','First digit','red = 2'),(345,'#7a3fa0','Second digit','violet = 7'),(420,'#c8202c','Number of zeros','red = 2'),(560,'#c9a227','Tolerance','gold = 5%'))):
        b+=R(x,60,32,80,c,'none',0); tx=(180,350,530,720)[i]
        b+=L(f'M{x+16} 146V175L{tx} 200V212',2,MUTED)+T(tx,238,n,20)+T(tx,264,t,20,c=MUTED)
    return 860,285,b
def circuit():
    def res(x,y,t,side=-1):
        z=f'M{x} {y}V{y+20}l12 7l-24 14l24 14l-24 14l24 14l-12 7V{y+130}'
        return L(z)+T(x+side*24,y+62,t,20,'end' if side<0 else 'start')
    def npn(x,y,m): # base on the right (m=1) or left (m=-1); collector up, emitter down
        i=x+12*m
        b=f'<circle cx="{x}" cy="{y}" r="34" fill="#fff" stroke="{INK}" stroke-width="3"/>'
        b+=L(f'M{i} {y-18}V{y+18}',5)+L(f'M{i} {y-9}L{x-6*m} {y-24}V{y-60}')+L(f'M{i} {y+9}L{x-6*m} {y+24}V{y+60}')+L(f'M{i} {y}H{x+70*m}')
        dx=-1*m; b+=f'<path d="M{x-6*m} {y+24}l{16*m} {-2}l{-8*m} {-12}Z" fill="{INK}"/>'
        return b
    def gnd(x,y): return L(f'M{x-18} {y}H{x+18}M{x-11} {y+7}H{x+11}M{x-4} {y+14}H{x+4}')
    def led(x,y): return L(f'M{x} {y}V{y+20}')+f'<path d="M{x-15} {y+20}H{x+15}L{x} {y+46}Z" fill="{INK}"/>'+L(f'M{x-15} {y+46}H{x+15}M{x} {y+46}V{y+66}')+''.join(L(f'M{x+22} {y+k}l18 14m-9 -1l9 1l-2 -9',2) for k in(18,34))
    b=L('M206 70H794M500 70V45')+f'<circle cx="500" cy="40" r="5" fill="#fff" stroke="{INK}" stroke-width="3"/>'+T(500,26,'6 V',20)
    b+=res(206,70,'510Ω')+L('M206 200V360')+res(400,70,'10KΩ')+res(600,70,'10KΩ',1)+res(794,70,'510Ω',1)+L('M794 200V360')
    b+=L('M400 200V270M600 200V270')
    # coupling capacitors
    b+=L('M206 270H296M306 270H400M794 270H704M694 270H600')+L('M296 250V290M704 250V290',4)+L('M311 250Q302 270 311 290M689 250Q698 270 689 290',4)
    b+=T(303,236,'100µF',18)+T(697,236,'100µF',18)+T(282,262,'+',20)+T(718,262,'+',20)
    # cross-coupling to the bases
    b+=L('M400 270L718 420M600 270L282 420')
    b+=npn(212,420,1)+npn(788,420,-1)+L('M206 480V520H794V480M500 520V535')+gnd(500,535)
    # indicator branches
    for x,cx,s in((90,206,-1),(910,794,1)): b+=L(f'M{cx} 270H{x}V300')+res(x,300,'470Ω',s)+led(x,430)+gnd(x,496)+T(x-34,462,'LED',18,'end')
    for x,y in((206,270),(400,270),(600,270),(794,270),(400,70),(600,70),(500,70),(500,520)): b+=f'<circle cx="{x}" cy="{y}" r="5" fill="{INK}"/>'
    return 1000,570,b

# ---- geology
HATCH=f'''<defs>
<pattern id="lime" width="44" height="28" patternUnits="userSpaceOnUse"><rect width="44" height="28" fill="#fff"/><path d="M0 0H44M0 14H44M10 0V14M32 14V28" stroke="{INK}" stroke-width="2" fill="none"/></pattern>
<pattern id="sand" width="22" height="22" patternUnits="userSpaceOnUse"><rect width="22" height="22" fill="#fff"/><circle cx="5" cy="5" r="1.7" fill="{INK}"/><circle cx="16" cy="16" r="1.7" fill="{INK}"/></pattern>
<pattern id="shale" width="20" height="9" patternUnits="userSpaceOnUse"><rect width="20" height="9" fill="#fff"/><path d="M0 4.5H20" stroke="{INK}" stroke-width="1.8"/></pattern>
<pattern id="gran" width="46" height="46" patternUnits="userSpaceOnUse"><rect width="46" height="46" fill="#fff"/><path d="M6 8l8 6M30 5l-6 9M40 24l-9 3M14 28l3 9M34 40l7 3" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/></pattern>
<pattern id="aur" width="16" height="14" patternUnits="userSpaceOnUse"><rect width="16" height="14" fill="#fff"/><path d="M2 5q3 -5 6 0q3 5 6 0" stroke="{INK}" stroke-width="1.8" fill="none"/></pattern>
</defs>'''
def label(x,y,t): return R(x-26,y-19,52,27,'#fff','none',0,4)+T(x,y,t,20)
ROCK=(('lime','limestone'),('sand','sandstone'),('shale','shale'))
def geomap():
    # beds are horizontal, so each rock's edge follows a height: shale below 110, limestone above 400
    b=HATCH+'<clipPath id="m"><rect x="50" y="20" width="900" height="440"/></clipPath><g clip-path="url(#m)">'+R(50,20,900,440,'url(#sand)','none',0)
    b+=L('M50 20H290C330 90 260 130 300 165C390 175 480 150 560 118C500 170 420 200 330 205C290 240 340 290 320 330C370 370 430 390 470 425C410 415 330 400 290 410C250 430 270 450 260 460H50Z',2.5,INK,'url(#shale)')
    b+=L('M480 20C470 60 510 75 560 70C640 66 700 40 760 20Z',2.5,INK,'url(#lime)')
    b+='<ellipse cx="455" cy="270" rx="62" ry="44" fill="url(#lime)" stroke="#1d1d22" stroke-width="2.5"/>'
    b+=L('M950 60C880 60 790 100 740 150C700 200 640 210 650 270C660 340 700 400 790 420C860 430 880 370 950 350Z',2.5,INK,'url(#lime)')
    b+=L('M160 20C190 90 130 130 165 200C200 270 140 330 175 390C185 420 165 440 170 460M165 185C280 200 430 185 560 118',5,BLUE)
    b+='</g>'+R(50,20,900,440,'none',INK,3)
    for x,y,t in((115,275,'50'),(262,275,'110'),(455,276,'410'),(580,276,'350'),(800,276,'520'),(620,58,'450'),(360,60,'120'),(350,445,'120')): b+=label(x,y,t)
    b+=T(25,277,'A',26)+T(975,277,'B',26)
    for i,k in enumerate((1,0,2)): x=190+i*230; b+=R(x,490,64,40,f'url(#{ROCK[k][0]})')+T(x+76,517,ROCK[k][1],20,'start')
    return 1000,550,b
def geokey():
    b=HATCH
    for i,(p,t) in enumerate(ROCK): b+=R(20,15+i*50,90,50,f'url(#{p})')+T(128,47+i*50,t,20,'start')
    return 260,180,b
def section():
    y=lambda h:300-h*.45
    prof='M50 %g C90 %g 120 %g 170 %g C220 %g 250 %g 320 %g C360 %g 370 %g 393 %g C430 %g 480 %g 517 %g C560 %g 610 %g 650 %g C720 %g 780 %g 850 %g C900 %g 930 %g 950 %g'%tuple(map(y,(95,70,50,50,50,85,110,200,340,400,418,418,400,335,345,400,515,530,520,500,470,455)))
    b=HATCH+f'<clipPath id="p"><path d="{prof}V{y(0)}H50Z"/></clipPath><g clip-path="url(#p)">'
    b+=R(50,0,900,y(400),'url(#lime)','none',0)+R(50,y(400),900,y(110)-y(400),'url(#sand)','none',0)+R(50,y(110),900,y(0)-y(110),'url(#shale)','none',0)
    b+=L(f'M50 {y(400)}H950M50 {y(110)}H950',2.5)+'</g>'+L(prof+f'V{y(0)}H50Z',3)
    for h in range(0,600,100): b+=L(f'M42 {y(h)}H50',2)+T(36,y(h)+6,h,16,'end')
    return 1000,340,b+T(62,y(95)-14,'A',24)+T(938,y(455)-14,'B',24)+T(170,y(0)+28,'river',18,c=BLUE)+L(f'M170 {y(0)+8}V{y(50)}',2,BLUE)
def intrusions():
    # flat ground, beds dipping to the right; the same surface positions are used in the map and the section
    X=60;b=HATCH+f'''<defs><pattern id="dash" width="26" height="16" patternUnits="userSpaceOnUse"><rect width="26" height="16" fill="#fff"/><path d="M2 4H14M15 12H26M0 12H1" stroke="{INK}" stroke-width="1.8"/></pattern>
<pattern id="sill" width="18" height="18" patternUnits="userSpaceOnUse"><rect width="18" height="18" fill="#e9b7a0"/><path d="M4 5l5 5l5 -5M9 10v6" stroke="{INK}" stroke-width="1.8" fill="none"/></pattern></defs>'''
    beds=((-400,130,'sand'),(130,165,'sill'),(165,330,'shale'),(330,480,'dash'),(480,900,'plain'))
    fill=lambda p:'#fff' if p=='plain' else f'url(#{p})'
    boss='M556 -10C540 60 550 130 600 190C660 250 740 260 830 230V-10Z';aur='M505 -10C488 70 500 155 565 222C640 295 740 305 830 275V-10Z'
    b+=f'<g transform="translate({X} 20)"><clipPath id="q"><rect width="800" height="380"/></clipPath><g clip-path="url(#q)">'
    for a,z,p in beds: b+=R(a,-2,z-a,384,fill(p),INK,2)
    b+=L(aur,2,INK,'url(#aur)')+L(boss,3,INK,'url(#gran)')+R(400,-2,16,384,'#555',INK,2)+'</g>'+R(0,0,800,380,'none',INK,3)
    b+=L('M0 120H-12M800 120H812',3)+T(-28,128,'A',26)+T(828,128,'B',26)
    for x in(80,250): b+=L(f'M{x-24} 325h48m-13 -8l13 8l-13 8',3)
    b+='</g>'
    b+=f'<g transform="translate({X} 480)"><clipPath id="r"><rect width="800" height="150"/></clipPath><g clip-path="url(#r)">'
    d=180
    for a,z,p in beds:
        q=f'<path d="M{a} 0H{z}L{z+d} 150H{a+d}Z" fill="{fill(p)}" stroke="{INK}" stroke-width="2"/>'
        b+=q
    b+=L('M500 -5C505 60 470 110 440 155H830V-5Z',2,INK,'url(#aur)')+L('M553 -5C560 60 525 110 495 155H830V-5Z',3,INK,'url(#gran)')+R(400,-2,16,154,'#555',INK,2)+'</g>'+R(0,0,800,150,'none',INK,3)
    b+=T(-28,12,'A',26)+T(828,12,'B',26)
    for x,t in((148,'sill'),(408,'dyke'),(527,'aureole'),(690,'boss')): b+=T(x,-34,t,20)+L(f'M{x} -26V-4',2,MUTED)
    return 920,650,b+'</g>'

# ---- shorthands
def pairs():
    b=T(40,140,'Pitman',22,'start')+T(40,162,'thin or thick',17,'start',MUTED)+T(40,280,'Gregg',22,'start')+T(40,302,'short or long',17,'start',MUTED)+L('M30 210H930',2,FAINT)
    pit=((-22,-30,22,30),(0,-32,0,32),(-20,30,20,-30),(-32,0,32,0))
    greg=(('M8 -20C-6 -8 -10 6 -8 20','M16 -40C-10 -16 -18 12 -14 40'),('M-14 7L14 -7','M-34 17L34 -17'),('M8 -14L-8 14','M20 -38L-20 38'),('M-18 6C-12 -4 4 -8 18 -2','M-42 12C-28 -10 14 -18 42 -4'))
    for i,(u,v) in enumerate(('PB','TD',('CH','J'),'KG')):
        for j,t in enumerate((u,v)):
            x=250+i*185+j*85;x1,y1,x2,y2=pit[i]
            b+=T(x,50,t,24)+L(f'M{x+x1} {140+y1}L{x+x2} {140+y2}',10 if j else 3)
            b+=f'<g transform="translate({x} 285)">{L(greg[i][j],3.5)}</g>'
        if i: b+=L(f'M{200+i*185} 25V340',1.5,FAINT)
    return 960,360,b
def steno():
    b=R(20,15,1000,56,'#fff',INK,3)+T(520,53,'#',28);down='HRAF'
    def key(x,y,t,h=96,w=92,on=False): return f'<path d="M{x} {y}H{x+w}V{y+h-30}Q{x+w} {y+h} {x+w/2} {y+h}Q{x} {y+h} {x} {y+h-30}Z" fill="{'#c9ccd2' if on else '#fff'}" stroke="{INK}" stroke-width="3"/>'+T(x+w/2,y+h/2+12,t,32)
    def sq(x,y,t,on=False): return R(x,y,92,96,'#c9ccd2' if on else '#fff',INK,3)+T(x+46,y+58,t,32)
    b+=key(22,88,'S',200)
    for i,(u,v) in enumerate(('TK','PW','HR')): b+=sq(122+i*100,88,u,u=='H')+key(122+i*100,192,v,on=v=='R')
    b+=key(422,88,'*',200)
    for i,(u,v) in enumerate(('FR','PB','LG','TS','DZ')): b+=sq(526+i*100,88,u,u=='F')+key(526+i*100,192,v)
    for x,t in((245,'A'),(345,'O'),(480,'E'),(580,'U')): b+=key(x,312,t,on=t=='A')
    b+=R(12,79,408,216,'none',RED,5)+R(518,79,508,216,'none',BLUE,5)
    return 1040,425,b

# ---- spreadsheets
def layout():
    """A picture of spreadsheet-layout-demo.xlsx, whose accounts are all invented."""
    ns='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
    with zipfile.ZipFile(HERE.parent/'spreadsheet-layout-demo.xlsx') as z: sheet=ET.fromstring(z.read('xl/worksheets/sheet1.xml'))
    names='ABCDEFGHIJKLMNOPQRSTUVW';X={};x=34;top=24;rh=22
    for c in sheet.iter(ns+'col'):
        for i in range(int(c.get('min')),int(c.get('max'))+1): w=float(c.get('width'))*6.6;X[names[i-1]]=(x,w);x+=w
    W=x+1;H=top+29*rh+1
    b=R(0,0,W,top,'#f1f0ed','none',0)+R(0,0,34,H,'#f1f0ed','none',0)
    b+=''.join(L(f'M{x} 0V{H}',1,'#dddad4')+T(x+w/2,17,c,12,c=MUTED) for c,(x,w) in X.items())
    b+=''.join(L(f'M0 {top+r*rh}H{W}',1,'#dddad4')+T(17,top+r*rh+16,r+1,12,c=MUTED) for r in range(29))
    for m in sheet.iter(ns+'mergeCell'):
        (c1,r),(c2,_)=re.findall(r'([A-Z])(\d+)',m.get('ref'));x1=X[c1][0];x2=sum(X[c2]);b+=R(x1,top+(int(r)-1)*rh,x2-x1,rh,'#e6e4df','#dddad4',1)
    for c in sheet.iter(ns+'c'):
        k,r=c.get('r')[0],int(c.get('r')[1:]);st=int(c.get('s'));x,w=X[k];y=top+(r-1)*rh
        if st in(6,7): b+=L(f'M{x} {y}H{x+w}',2)
        if st==2: b+=L(f'M{x} {y+rh}H{x+w}',2)
        v=c.find(ns+'v');t=c.find('.//'+ns+'t')
        if v is None and t is None: continue
        n=float(v.text) if v is not None else 0
        if st==4: d=datetime.date(1899,12,30)+datetime.timedelta(n);t=f'{d.day} {d:%b %Y}'
        else: t=t.text if t is not None else f'£{n:,.2f}' if st in(5,7) else f'{n:.0%}' if st==8 else f'{n:.0f}'
        t={'Invoice number':'Invoice','Receipt number':'Receipt','Total income after expenses':'After expenses'}.get(t,t)
        if st==1: x,w=X[k][0],sum(X[{'A':'D','F':'I','K':'N','S':'W' if r==1 else 'U'}[k]])-X[k][0]
        b+=T(*((x+w-7,y+16) if st in(5,7) else (x+8,y+16) if st==3 else (x+w/2,y+16)),t,12.5,'end' if st in(5,7) else 'start' if st==3 else 'middle',x_='stroke="#1d1d22" stroke-width=".45"' if st in(1,2,6,7) else '')
    return round(W),H,b
VOICES={'soprano':'#f6d58a','alto':'#a9d6c2','tenor':'#a9c9ea','bass':'#d9b8e8'}
def voices():
    b='';x0=(16,156,316,426,496,690);rows=[('given name','family name','voice','age','address 1','address 2')]+[r.split('|') for r in """Catherine|Alexander|soprano|23|6 Hillside Close|Abbots Langley
Sergio|Arnon|bass|40|74 Station Road|Chapeltown
Roy|Atkins|tenor|22|11 Newsome Close|Wombwell
Bernice|Brady|soprano|30|9 Briar Drive|York
Shelia|Britten|alto|35|Brookhouse Road|Uttoxeter
Thomas|Burke|tenor|38|2 Spencers Walk|Malvern
Susan|Geddes|alto|17|44 Rugby Avenue|Greenford
Gillian|Clark|soprano|68|43 The Pastures|St. Helens""".split('\n')]
    for r,row in enumerate(rows):
        y=10+r*36
        for x,t in zip(x0,row):
            if t in VOICES: b+=R(x-8,y,106,36,VOICES[t],'none',0)
            b+=T(x,y+25,t,18,'start',MUTED if r==0 else INK)
        b+=L(f'M8 {y+36}H862',1,FAINT)
    return 870,345,b
def deps():
    cw,rh=110,52;b=''
    for c in range(6): b+=L(f'M{20+c*cw} 20V{20+rh*7}',1.5,'#dddad4')
    for r in range(8): b+=L(f'M20 {20+r*rh}H{20+cw*5}',1.5,'#dddad4')
    P={}
    for n,c,r,v,f in(('a',1,0,3,'#a9d0ea'),('b',3,0,4,'#a9d0ea'),('c',1,2,1,'#f7dc8f'),('d',3,2,2,'#f7dc8f'),('e',2,4,3,'#c79be0'),('f',1,6,4,'#b9dba6'),('g',3,6,1,'#b9dba6')):
        x,y=20+c*cw,20+r*rh;b+=R(x,y,cw,rh,f,INK if n=='e' else '#b9b5ac',4 if n=='e' else 1.5)+T(x+cw-12,y+34,v,22,'end');P[n]=(x+42,y+rh/2)
    for a,z in('ac','bd','ce','de','ef','eg'):
        (x1,y1),(x2,y2)=P[a],P[z];l=((x2-x1)**2+(y2-y1)**2)**.5;ux,uy=(x2-x1)/l,(y2-y1)/l
        b+=f'<circle cx="{x1}" cy="{y1}" r="6" fill="#2440c8"/>'+L(f'M{x1} {y1}L{x2-ux*12:.1f} {y2-uy*12:.1f}',3,'#2440c8')
        b+=f'<path d="M{x2:.1f} {y2:.1f}L{x2-ux*17-uy*7:.1f} {y2-uy*17+ux*7:.1f}L{x2-ux*17+uy*7:.1f} {y2-uy*17-ux*7:.1f}Z" fill="#2440c8"/>'
    return 590,404,b

# ---- conditionals
def dot(x,y,c=INK,r=5): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
def contact(x,y,t,inv=False,c=INK):
    return R(x-9,y-5,18,10,'#fff','none',0)+L(f'M{x-10} {y-22}V{y+22}M{x+10} {y-22}V{y+22}',3.5,c)+(L(f'M{x-24} {y+20}L{x+24} {y-20}',3.5,c) if inv else '')+T(x,y-34,t,22)
def lamp(x,y,t,c=INK,f='#fff'):
    rays=''.join(f'<path d="M0 -29V-39" stroke="{c}" stroke-width="3" stroke-linecap="round" transform="translate({x} {y}) rotate({a})"/>' for a in(45,135,225,315))
    return f'<circle cx="{x}" cy="{y}" r="22" fill="{f}" stroke="{c}" stroke-width="3.5"/>'+rays+T(x,y-44,t,22)
def rails(h): return L(f'M60 50V{h}M640 50V{h}',5)+T(60,36,'L1',20)+T(640,36,'L2',20)
def ladder_or(): return 700,250,rails(230)+L('M60 120H640M60 205H330V120')+dot(330,120)+contact(200,120,'A')+contact(200,205,'B')+lamp(500,120,'C')
def ladder_and(): return 700,200,rails(180)+L('M60 120H640')+contact(190,120,'A')+contact(330,120,'B')+lamp(500,120,'C')
def ladder_not(): return 700,200,rails(180)+L('M60 120H640')+contact(200,120,'A',True)+lamp(500,120,'C')
def ladder_weather():
    # state shown: not raining, no umbrella, pessimistic
    state={'raining':False,'got umbrella':False,'pessimistic':True};b=L('M40 20V470M860 20V470',5)
    rows=((('raining',0),('got umbrella',0),'take umbrella'),(('raining',0),('got umbrella',1),'take raincoat'),(('raining',1),('pessimistic',0),'take raincoat'),(('raining',1),'take sunglasses'))
    for i,row in enumerate(rows):
        y=90+i*112;b+=L(f'M40 {y}H860',2.5,MUTED);ok=True
        for j,(n,inv) in enumerate(row[:-1]):
            on=state[n]!=bool(inv);ok&=on;b+=contact(180+j*230,y,n,inv,BLUE if on else '#9a9aa2')
        b+=f'<circle cx="730" cy="{y}" r="20" fill="{BLUE if ok else '#fff'}" stroke="{BLUE if ok else '#9a9aa2'}" stroke-width="3.5"/>'+T(730,y-32,row[-1],22)
    return 900,490,b
def NOT(x,y,c=INK): return f'<path d="M{x} {y-15}L{x+28} {y}L{x} {y+15}Z" fill="#fff" stroke="{c}" stroke-width="3"/><circle cx="{x+33}" cy="{y}" r="5" fill="#fff" stroke="{c}" stroke-width="3"/>'
def AND(x,y,h=20,w=34): return f'<path d="M{x} {y-h}H{x+w}A{h} {h} 0 0 1 {x+w} {y+h}H{x}Z" fill="#fff" stroke="{INK}" stroke-width="3"/>'
def OR(x,y,h=20,w=56): return f'<path d="M{x-8} {y-h}Q{x+w*.6} {y-h} {x+w} {y}Q{x+w*.6} {y+h} {x-8} {y+h}Q{x+6} {y} {x-8} {y-h}Z" fill="#fff" stroke="{INK}" stroke-width="3"/>'
def logic():
    # state shown: not raining, umbrella, pessimistic
    t,f=(lambda d:L(d,5,BLUE)),(lambda d:L(d,5,'#b9b9c0'))
    b=f('M190 110H230V60H300M230 110V160H470M230 160V250H470')+t('M338 60H640M420 60V360H470')+t('M190 220H280V180H470M280 220V270H320')+f('M358 270H470M524 170H640M524 260H555V303H582')+t('M190 380H470M524 370H555V327H582M636 315H640')
    b+=dot(230,110,'#b9b9c0',6)+dot(230,160,'#b9b9c0',6)+dot(280,220,BLUE,6)+dot(420,60,BLUE,6)
    b+=NOT(300,60)+AND(470,170)+NOT(320,270)+AND(470,260)+AND(470,370)+OR(580,315)
    for y,n,v in((110,'raining',0),(220,'got umbrella',1),(380,'pessimistic',1)): b+=R(160,y-16,32,32,'#fff',INK,3)+T(176,y+8,v,22,c=BLUE if v else MUTED)+T(148,y+7,n,20,'end')
    for y,n,v in((60,'take sunglasses',1),(170,'take umbrella',0),(315,'take raincoat',1)): b+=R(640,y-16,32,32,'#fff',INK,3)+T(656,y+8,v,22,c=BLUE if v else MUTED)+T(686,y+7,n,20,'start')
    for x,y,n in((318,34,'not'),(492,138,'and'),(338,305,'not'),(492,228,'and'),(492,412,'and'),(606,284,'or')): b+=T(x,y,n,17,c=MUTED)
    return 850,430,b
def green_petre():
    b=L('M130 98H312M130 197H270V119H312M270 197V290H716M608 290V432H643M687 432H716M360 107H636M386 107V202H416M459 202H636M130 315H220M262 315H716M572 315V460H716',2.5)
    b+=L('M171 315V392H290M171 392V526H298M130 420H290M200 420V494H220M262 494H298M350 410H507V228H636M507 228V132H636M357 510H432M393 510V585H430M130 545H432M171 545V607H220M262 607H430',2.5)
    b+=L('M490 528H559V718H673M559 718V803H602M488 595H522V628H673M522 628V847H602M130 658H673M362 658V824H602M176 658V746H220M262 746H673M331 746V868H602M660 812H690V822H722M660 857H690V847H722',2.5)
    b+=L('M694 120H835M694 217H835M774 303H835M774 448H835M731 641H835M731 732H835M776 834H835',2.5)
    for x,y in((270,197),(608,290),(386,107),(572,315),(171,315),(171,392),(200,420),(507,228),(393,510),(171,545),(559,718),(522,628),(362,658),(176,658),(331,746)): b+=dot(x,y,INK,4.5)
    for x,y in((416,202),(220,315),(643,432),(220,494),(220,607),(220,746)): b+=NOT(x,y)
    for x,y in((636,120),(636,216),(716,303),(716,447),(290,407),(298,510),(432,528),(430,596),(673,643),(673,732),(602,813),(602,857)): b+=AND(x,y)
    b+=OR(310,108)+OR(722,834)
    for y,n in((98,'sleepy'),(197,'cold'),(315,'hungry'),(420,'wet'),(545,'thirsty'),(658,'lonely')): b+=R(118,y-7,14,14,'#fff',INK,3)+T(106,y+7,n,20,'end')
    for y,n in((120,'crawl'),(217,'jump'),(303,'fly'),(448,'run'),(641,'sail'),(732,'orbit'),(834,'walk')): b+=R(835,y-7,14,14,'#fff',INK,3)+T(861,y+7,n,20,'start')
    return 930,900,b

# ---- dance notations
def feuillet():
    def step(x,extra=''): return f'<circle cx="{x}" cy="200" r="11" fill="{INK}"/>'+L(f'M{x} 200V90L{x+26} 62',4.5)+L(extra,4.5)
    b=step(110)+T(150,72,'foot',20,'start',MUTED)+T(134,207,'start',20,'start',MUTED)
    for x,n,e in((290,'a','M290 140l24 22'),(430,'b','M430 145h24'),(570,'c','M570 145h24m0 -15v30'),(710,'d','M710 136h26m-26 18h26')): b+=step(x,e)+T(x,250,n,22)
    return 830,275,b
def laban():
    b='<defs><pattern id="hl" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="12" height="12" fill="#fff"/><path d="M0 0V12" stroke="#1d1d22" stroke-width="4"/></pattern></defs>'
    for x,f,t in((130,INK,'low'),(330,'#fff','level'),(530,'url(#hl)','high')):
        b+=f'<path d="M{x+28} 40V200L{x-28} 120Z" fill="{f}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'+(dot(x+10,120,INK,6) if t=='level' else '')+T(x,245,t,22)
    return 660,270,b
def benesh():
    b=''.join(L(f'M20 {y}H520',2.5) for y in(60,92,124,156,188))+''.join(L(f'M{x} 60V188',2.5) for x in(20,145,270,395,520))
    b+=L('M26 96H40M124 96H138M64 192H78M104 184H118',6)
    b+=L('M224 28C196 40 176 70 184 92C194 114 232 108 258 98M266 127C226 126 184 146 192 176Q196 186 204 190M178 82h14M194 150l10 8M210 27h16',3)+L('M194 193h14',6)
    b+=L('M334 24C372 24 372 60 374 96H388',3)+L('M300 193h14M346 193h14',6)+L('M424 189h14M466 193h14',6)
    for x,n in((82,'a'),(207,'b'),(332,'c'),(457,'d')): b+=T(x,228,n,22)
    return 540,245,b
def barley():
    b=R(20,20,760,160,'#fff',INK,4)+L('M20 72H780M225 72V180M430 72V180M590 72V180',3)+T(36,56,'THE WIND THAT SHAKES THE BARLEY',24,'start')+T(764,56,'R32',24,'end')
    ar=lambda x1,x2,y:L(f'M{x1} {y}H{x2}m{-9 if x2>x1 else 9} -7l{9 if x2>x1 else -9} 7l{-9 if x2>x1 else 9} 7')
    b+=ar(45,115,112)+ar(115,45,142)+L('M150 145Q150 105 175 105Q200 105 200 138m-9 -8l9 9l8 -10')+T(175,146,'1',20)
    for x in(290,360):
        b+=''.join(f'<circle cx="{x}" cy="{y}" r="13" fill="none" stroke="{INK}" stroke-width="3"/>' for y in(114,140))+L(f'M{x-24} 100L{x-10} 106M{x+10} 150L{x+24} 160')
    b+=L('M510 110v34M493 127h34M548 92h16v20M472 142v20h16')+f'<circle cx="685" cy="126" r="27" fill="none" stroke="{INK}" stroke-width="3"/>'+T(685,135,'6',26)
    for x,t in((122,'bars 1–8'),(327,'bars 9–16'),(510,'bars 17–24'),(685,'bars 25–32')): b+=T(x,208,t,17,c=MUTED)
    return 800,225,b
def circle_dance():
    p=(('[W',0),('ih',1),(']',0),('α',2),('{PS',0),('C',1),('}',0),('4',2),('α',0),('2',2),('⟨(J',0),('i',1),('3',0),('i',1),(')⟩Y',0),('/h',1))
    o='';dy=0
    for t,k in p:
        w=(0,16,-22)[k];o+=f'<tspan dy="{w-dy}" font-size="{(54,34,34)[k]}">{t}</tspan>';dy=w
    b=f'<text x="30" y="80" font-family="Times New Roman" font-weight="bold" fill="{INK}">{o}</text>'
    for x,t in((85,'W .'),(200,'2<tspan text-decoration="underline">Z</tspan>  2B'),(440,'B  <tspan text-decoration="underline">Z</tspan> .'),(560,'Z/W.')): b+=f'<text x="{x}" y="140" font-family="Times New Roman" font-weight="bold" font-size="30" fill="{INK}" xml:space="preserve">{t}</text>'
    return 660,165,b

# ---- idea repositories
def concept_map():
    N={'Birds':(470,40),'Feathers':(150,160),'Beaks':(470,160),'Habitats':(790,160),'Flight':(150,290),'Food':(470,290),'Gardens':(700,290),'Seeds':(330,420),'Insects':(560,420),'Winter':(820,420)}
    E=(('Birds','Feathers','have'),('Birds','Beaks','have'),('Birds','Habitats','live in'),('Feathers','Flight','make possible'),('Beaks','Food','are shaped for'),('Habitats','Gardens','such as'),('Food','Seeds','such as'),('Food','Insects','such as'),('Gardens','Insects','shelter'),('Gardens','Winter','feed birds in'),('Insects','Winter','are scarce in'),('Flight','Insects','helps to catch'))
    b='';lab=''
    for u,v,t in E:
        (x1,y1),(x2,y2)=N[u],N[v];k=.36 if (u,v)==('Flight','Insects') else .5
        if y1==y2: x1+=52;x2-=52
        else: y1+=22;y2-=22
        b+=L(f'M{x1} {y1}L{x2} {y2}',2.5,RED if (u,v) in(('Gardens','Insects'),('Insects','Winter'),('Flight','Insects'),('Gardens','Winter')) else MUTED)
        mx,my=x1+(x2-x1)*k,y1+(y2-y1)*k;w=len(t)*8.6+10
        lab+=R(mx-w/2,my-12,w,24,'#fff','none',0)+T(f'{mx:.0f}',f'{my+6:.0f}',t,17,c=MUTED)
    b+=lab+''.join(R(x-58,y-22,116,44,'#fff',INK,3,8)+T(x,y+7,n,21) for n,(x,y) in N.items())
    return 940,470,b

# ---- music notations
SP=14
def staff(x0,x1,y): return ''.join(L(f'M{x0} {y+i*SP}H{x1}',1.8) for i in range(5))+f'<text x="{x0+6}" y="{y+4*SP+2}" font-size="88" font-family="Apple Symbols" fill="{INK}">&#x1D11E;</text>'+L(f'M{x0+66} {y-9}v20M{x0+74} {y-11}v20',2)+L(f'M{x0+61} {y-1}l18 -5M{x0+61} {y+7}l18 -5',4)
def bar(x,y): return L(f'M{x} {y}V{y+4*SP}',2)
def head(x,y,open_=False): return f'<ellipse cx="{x}" cy="{y}" rx="9" ry="6.3" transform="rotate(-20 {x} {y})" fill="{'#fff' if open_ else INK}" stroke="{INK}" stroke-width="2.6"/>'
POS=dict(D=-1,G=2,A=3,B=4,c=5,d=6,e=7)
def ny(n,y): return y+4*SP-POS[n]*SP/2
def note(x,n,y,l):
    h=ny(n,y);up=POS[n]<4;b=head(x,h,l==2)
    return b+(L(f'M{x+8.5} {h-3}V{h-46}',2.4) if up else L(f'M{x-8.5} {h+3}V{h+46}',2.4))
def beam(x,n,x2,n2,y):
    a,c=ny(n,y),ny(n2,y);e=max(a,c)+44
    return head(x,a)+head(x2,c)+L(f'M{x-8.5} {a+3}V{e}M{x2-8.5} {c+3}V{e}',2.4)+L(f'M{x-8.5} {e}H{x2-8.5}',7)
LINE1=(('G','A','B','G'),)*2+(('B','c','d2'),)*2
LINE2=(('de','dc','B','G'),)*2+(('G','D','G2'),)*2
def tune(y,line,x0,bw,end=False):
    b=''
    for m,bar_ in enumerate(line):
        t=0
        for n in bar_:
            x=x0+m*bw+30+t*(bw-20)/4
            if n in('de','dc'): b+=beam(x,n[0],x+(bw-20)/8,n[1],y);t+=1
            else: b+=note(x,n[0],y,int(n[1:] or 1));t+=int(n[1:] or 1)
        b+=bar(x0+(m+1)*bw,y)
    return b+(L(f'M{x0+4*bw+7} {y}V{y+4*SP}',6) if end else '')
def four(x,y): return ''.join(f'<text x="{x}" y="{y+k}" font-size="36" font-family="Times New Roman" font-weight="bold" text-anchor="middle" fill="{INK}">4</text>' for k in(27,55))
def staff_tune():
    return 960,270,staff(20,947,40)+four(118,40)+tune(40,LINE1,140,200)+staff(20,947,170)+tune(170,LINE2,140,200,True)
def solfa():
    b='';txt=((('d','r','m','d'),)*2+(('m','f','s','–'),)*2,(('s . l','s . f','m','d'),)*2+(('d','s₁','d','–'),)*2)
    for k,(line,y) in enumerate(((LINE1,40),(LINE2,230))):
        b+=staff(20,947,y)+(four(118,y) if not k else '')+tune(y,line,140,200,k==1);ty=y+125
        for m,cells in enumerate(txt[k]):
            b+=L(f'M{140+m*200} {ty-24}V{ty+8}',4)
            for i,t in enumerate(cells):
                x=140+m*200+30+i*45
                b+=f'<text x="{x-(0 if len(t)<3 else 8)}" y="{ty}" font-size="25" font-family="Times New Roman" font-weight="bold" text-anchor="{'middle' if len(t)<3 else 'start'}" fill="{INK}">{t.replace(' ','') if len(t)>2 else t}</text>'
                if i: b+=L(f'M{x-22} {ty-18}V{ty+2}',2.4) if i==2 else T(x-22,ty,':',25)
        b+=L(f'M940 {ty-24}V{ty+8}',4)+(L(f'M947 {ty-24}V{ty+8}',4) if k else '')
    return 960,385,b
def whistle():
    F={'G':'xxxooo','A':'xxoooo','B':'xooooo','c':'oxxooo','d':'xxxxxx+'};b='';x=40
    for m in(('G','A','B','G'),)*2+(('B','c','d'),)*2:
        for n in m:
            b+=R(x-13,30,26,208,'#fff',INK,2.5,8)+R(x-8,20,16,12,INK,INK,1)
            for i,h in enumerate(F[n][:6]): b+=f'<circle cx="{x}" cy="{72+i*28}" r="8.5" fill="{INK if h=='x' else '#fff'}" stroke="{INK}" stroke-width="2.5"/>'
            if n=='d': b+=L(f'M{x-8} 256H{x+8}M{x} 248V264',3)
            x+=46
        x+=40
    return x-46,280,b
def guitar():
    b=''
    for i,s in enumerate('EBGDAE'): b+=L(f'M60 {40+i*22}H960',1.8)+T(40,46+i*22,s,17)
    b+=L('M60 40V150',4);S=dict(G=(2,0),A=(2,2),B=(1,0),c=(1,1),d=(1,3))
    for m,bar_ in enumerate(LINE1):
        t=0
        for n in bar_:
            s,f=S[n[0]];x=95+m*225+t*50;l=int(n[1:] or 1);y=40+s*22
            b+=L(f'M{x} {185 if l==2 else 168}V205',2.2)+R(x-9,y-11,18,22,'#fff','none',0)+T(x,y+8,f,22);t+=l
        b+=L(f'M{60+(m+1)*225} 40V150',3)
    return 980,220,b
def german_letters():
    b='';rows=(('5','ekpv9','e'),('4','diot7','d'),('3','chnsz','c'),('2','bgmry','b'),('1','aflqx','a'),('A','BCDEF','G'))
    yy=lambda i,x:60+i*40+(x-60)*(-.05+.02*i)
    b+=''.join(L(f'M60 {yy(i,60):.0f}L800 {yy(i,800):.0f}',2.5,'#8d8d94') for i in range(6))
    for k in range(8): x=60+k*100;b+=L(f'M{x} {yy(0,x):.0f}V{yy(5,x):.0f}',5 if k==0 else 2.5,'#8d8d94')
    for i,(o,fr,six) in enumerate(rows):
        b+=T(36,60+i*40+8,o,24)
        for k,c in enumerate(fr+six):
            x=110+k*100;y=yy(i,x);b+=R(x-11,y-15,22,30,'#fff','none',0)+T(x,f'{y+8:.0f}',c,24)
            if k==5 and i<5: b+=L(f'M{x-8} {y-16:.0f}H{x+8}',2.5)
    for k in range(7): b+=T(110+k*100,310,('fret 1','2','3','4','5','6','7')[k],17,c=MUTED)
    return 820,325,b
def german_tab():
    F=dict(G='3',A='h',B='4',c='d',d='o');b=L('M30 30H930',2);x0=30
    for m,bar_ in enumerate(LINE1):
        b+=L(f'M{x0+m*225} 30V190',2.5);t=0
        for n in bar_:
            x=x0+m*225+36+t*50;l=int(n[1:] or 1)
            b+=L(('' if l==2 else f'M{x-9} 64L{x} 54')+f'M{x} 52V92',3.5)+f'<text x="{x}" y="140" font-size="30" text-anchor="middle" font-family="Times New Roman" fill="{INK}">{F[n[0]]}</text>';t+=l
    return 960,205,b+L('M930 30V190',2.5)
def durations():
    cols=((60,'Beats','middle'),(150,'US name','start'),(400,'UK name','start'),(640,'Note','middle'),(770,'Rest','middle'));b=''.join(T(x,34,t,20,a,MUTED) for x,t,a in cols)
    rows=(('⅛','thirty-second note','demisemiquaver',3),('¼','sixteenth note','semiquaver',2),('½','eighth note','quaver',1),('1','quarter note','crotchet',0),('2','half note','minim',-1),('4','whole note','semibreve',-2),('8','double whole note','breve',-3),('16','long','longa',-4))
    for i,(n,us,uk,k) in enumerate(rows):
        y=90+i*76;b+=L(f'M20 {y-38}H840',1.2,FAINT)+T(60,y+7,n,22)+T(150,y+7,us,20,'start')+T(400,y+7,uk,20,'start')
        if k>=-1: # stem, and a flag for each halving
            b+=head(636,y+18,k==-1)+L(f'M644.5 {y+15}V{y-28}',2.4)+''.join(L(f'M644.5 {y-27+j*10}q3 10 12 13q4 7 0 14',3) for j in range(max(k,0)))
        elif k==-2: b+=f'<ellipse cx="640" cy="{y}" rx="13" ry="7.5" fill="#fff" stroke="{INK}" stroke-width="4"/>'
        else: b+=L(f'M626 {y-6}H654M626 {y+6}H654',5)+L(f'M626 {y-13}V{y+13}M654 {y-13}V{y+(13 if k==-3 else 32)}',2.4)
        if k>=1: b+=L(f'M{776+k} {y-16}L{768-k} {y+24}',2.6)+''.join(dot(762,y-12+j*11,INK,4.2)+L(f'M762 {y-11+j*11}q8 4 {13-j} -3',2.4) for j in range(k))
        elif k==0: b+=L(f'M764 {y-24}L776 {y-8}Q762 {y} 776 {y+14}',4.5)+L(f'M776 {y+14}Q758 {y+8} 768 {y+26}',3.5)
        else:
            b+=''.join(L(f'M735 {y-22+j*11}H805',1.4) for j in range(5))
            b+={-1:R(761,y-7,18,7,INK,INK,1),-2:R(761,y-11,18,7,INK,INK,1),-3:R(766,y-11,8,11,INK,INK,1),-4:R(766,y-11,8,22,INK,INK,1)}[k]
    return 860,690,b

DRAW={'codings':{'resistor':resistor,'multivibrator':circuit},
      'geology':{'map':geomap,'key':geokey,'section':section,'intrusions':intrusions},
      'shorthands':{'pitman-gregg':pairs,'steno-keyboard':steno},
      'spreadsheets':{'voice-colour':voices,'layout':layout,'dependencies':deps},
      'conditionals':{'ladder-or':ladder_or,'ladder-and':ladder_and,'ladder-not':ladder_not,'ladder-weather':ladder_weather,'logic-diagram':logic,'green-petre-logic':green_petre},
      'dance-notations':{'feuillet-steps':feuillet,'laban-levels':laban,'benesh':benesh,'barley':barley,'circle-dance-shorthand':circle_dance},
      'idea-repositories':{'concept-map':concept_map},
      'music-notations':{'staff':staff_tune,'sol-fa':solfa,'tin-whistle':whistle,'guitar-tablature':guitar,'german-tablature-letters':german_letters,'german-tablature':german_tab,'durations':durations}}
CSS=f"<meta charset=utf-8><style>@font-face{{font-family:I;src:url('{(FONTS/'Inter-Medium.woff2').as_uri()}')}}body{{margin:0;font-family:I}}svg{{display:block}}</style>"
for slug in sys.argv[1:] or DRAW:
    for name,f in DRAW[slug].items():
        w,h,b=f()
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
            page=pathlib.Path(t)/'f.html';page.write_text(CSS+f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="#fff"/>{b}</svg>')
            subprocess.run([CHROME,'--headless=new','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=2','--allow-file-access-from-files',f'--user-data-dir={t}/chrome',f'--window-size={w},{h}',f"--screenshot={HERE.parents[1]/slug/(name+'.png')}",page.as_uri()],capture_output=True,timeout=60,check=True)
        print(slug,name)
