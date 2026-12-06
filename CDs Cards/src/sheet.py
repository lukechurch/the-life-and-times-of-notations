import sys,glob
from PIL import Image
fs=sorted(glob.glob(sys.argv[1]+'/*.png')); fs=[f for f in fs if 'sheet' not in f]
cols=int(sys.argv[3]); ims=[Image.open(f).convert('RGB') for f in fs]
w,h=ims[0].size; rows=(len(ims)+cols-1)//cols; g=30
s=Image.new('RGB',(cols*w+(cols+1)*g,rows*h+(rows+1)*g),'#e9e7e2')
for i,im in enumerate(ims): s.paste(im,(g+(i%cols)*(w+g),g+(i//cols)*(h+g)))
s.save(sys.argv[2]); print(s.size)
