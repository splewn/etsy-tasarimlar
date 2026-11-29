"""Square art -> 5850x2925 pillow print file (same art front and back). usage: make_pillow_file.py <src> <out>"""
import sys
from PIL import Image, ImageFilter
sq = Image.open(sys.argv[1]).convert("RGB")
w, h = sq.size; s = min(w, h); sq = sq.crop(((w - s) // 2, (h - s) // 2, (w + s) // 2, (h + s) // 2))
sq = sq.resize((2925, 2925), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=50, threshold=2))
o = Image.new("RGB", (5850, 2925)); o.paste(sq, (0, 0)); o.paste(sq, (2925, 0)); o.save(sys.argv[2], quality=95)
print(sys.argv[2])
