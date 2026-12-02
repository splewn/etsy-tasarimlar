"""6x4 luminance signatures of mockup photos (matches Printify helper sigOf).
usage: mockup_sigs.py <listings json> <out json>"""
import json, os, sys
from PIL import Image
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAMES = {"canvas": ["01-living", "02-bedroom", "03-dining", "04-entry", "05-nook", "06-flat", "07-size-guide", "08-details"],
         "pillow": ["01-olive", "02-sofa", "03-rust", "04-bed", "05-armchair", "06-size", "07-details"],
         "blanket": ["01-sofa", "02-armchair", "03-bed", "04-folded", "05-pattern", "06-size", "07-details"]}
def sig(p):
    im = Image.open(p).convert("RGB").resize((6, 4), Image.BOX)
    return [round(0.299*r + 0.587*g + 0.114*b, 1) for r, g, b in im.getdata()]
out = {}
for slug, x in json.load(open(sys.argv[1])).items():
    k = x["kind"]; key = slug + "-blanket" if k == "blanket" else slug
    d = {}
    for n in NAMES[k]:
        fn = f"{slug}-pillow-{n}.jpg" if k == "pillow" else f"{key}-{n}.jpg"
        p = f"{REPO}/mockups/{key}/{fn}"
        if os.path.exists(p): d[n] = sig(p)
        else: print("missing", p)
    out[key] = d
json.dump(out, open(sys.argv[2], "w"))
print(len(out))
