import sys, os, subprocess, glob
d=os.path.abspath(sys.argv[1])
for svg in sorted(glob.glob(d+"/*.svg")):
    base=svg[:-4]
    html=base+".html"
    open(html,"w").write(f"<!doctype html><html><head><style>@page{{size:148mm 105mm;margin:0}}html,body{{margin:0;padding:0}}img{{display:block;width:148mm;height:105mm}}</style></head><body><img src='{os.path.basename(svg)}'></body></html>")
    subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--no-pdf-header-footer",f"--print-to-pdf={base}.pdf",html],capture_output=True)
    ph=base+".p.html"
    open(ph,"w").write(f"<!doctype html><html><body style='margin:0;background:#fff'><img src='{os.path.basename(svg)}' style='display:block;width:1480px;height:1050px'></body></html>")
    subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--window-size=1480,1050","--force-device-scale-factor=1",f"--screenshot={base}.png","file://"+ph],capture_output=True)
    os.remove(ph)
    os.remove(html)
print("done")
