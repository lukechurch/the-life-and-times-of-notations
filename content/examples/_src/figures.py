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

DRAW={'codings':{'resistor':resistor,'multivibrator':circuit},
      'geology':{'map':geomap,'key':geokey,'section':section,'intrusions':intrusions},
      'shorthands':{'pitman-gregg':pairs,'steno-keyboard':steno},
      'spreadsheets':{'voice-colour':voices,'layout':layout,'dependencies':deps}}
CSS=f"<meta charset=utf-8><style>@font-face{{font-family:I;src:url('{(FONTS/'Inter-Medium.woff2').as_uri()}')}}body{{margin:0;font-family:I}}svg{{display:block}}</style>"
for slug in sys.argv[1:] or DRAW:
    for name,f in DRAW[slug].items():
        w,h,b=f()
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
            page=pathlib.Path(t)/'f.html';page.write_text(CSS+f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="#fff"/>{b}</svg>')
            subprocess.run([CHROME,'--headless=new','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=2','--allow-file-access-from-files',f'--user-data-dir={t}/chrome',f'--window-size={w},{h}',f"--screenshot={HERE.parents[1]/slug/(name+'.png')}",page.as_uri()],capture_output=True,timeout=60,check=True)
        print(slug,name)
