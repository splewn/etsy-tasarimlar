"""Turn a painted 3:2 image into a seamless 1.94:1 mug wrap (4000x2060).
usage: make_wrap_from_art.py <src> <out> [y_center_frac=0.5]"""
import sys
import numpy as np
from PIL import Image, ImageFilter

src, out = sys.argv[1], sys.argv[2]
yc = float(sys.argv[3]) if len(sys.argv) > 3 else 0.5
A = np.asarray(Image.open(src).convert("RGB")).astype(np.float32)
H0, W0 = A.shape[:2]
ov = int(W0 * 0.08)
L = W0 - ov
F = A[:, :L].copy()
for x in range(ov):
    t = x / (ov - 1)
    t = t * t * (3 - 2 * t)
    F[:, x] = (1 - t) * A[:, x + L] + t * A[:, x]
h = int(L / 1.94)
y0 = int(np.clip(yc * H0 - h / 2, 0, H0 - h))
F = F[y0:y0 + h]
im = Image.fromarray(np.clip(F, 0, 255).astype(np.uint8)).resize((4000, 2060), Image.LANCZOS)
im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
im.save(out, quality=95)
a = np.asarray(im).astype(int)
print(out, im.size, "seam", int(np.abs(a[:, 0] - a[:, -1]).mean()))
