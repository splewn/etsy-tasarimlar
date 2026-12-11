cd /tmp/bN && python3 sheet.py c.jpg "$@" && python3 -c "
import sys; from PIL import Image; import numpy as np
for n in sys.argv[1:]:
  a=np.asarray(Image.open(f'src/{n}.png').convert('RGB')).astype(int)
  bg=np.median(np.concatenate([a[:6,:6].reshape(-1,3),a[-6:,-6:].reshape(-1,3)]),axis=0)
  d=np.abs(a-bg).sum(2)>90; m=8
  print(n,[round(float(x.mean())*100,2) for x in (d[:m],d[-m:],d[:,:m],d[:,-m:])])" "$@"
