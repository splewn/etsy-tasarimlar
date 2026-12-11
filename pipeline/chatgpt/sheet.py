import sys,glob,os
from PIL import Image
fs=sys.argv[2:]; W=330
ims=[Image.open(f'/tmp/bN/src/{n}.png').convert('RGB') for n in fs]
ims=[i.resize((W,int(W*i.height/i.width))) for i in ims]
H=max(i.height for i in ims); c=Image.new('RGB',(W*len(ims),H),'white')
for k,i in enumerate(ims): c.paste(i,(k*W,0))
c.save(sys.argv[1],quality=85)
