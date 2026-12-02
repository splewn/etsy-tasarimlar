"""Photo set for one blanket listing.

usage: python3 blanket_photo_set.py <slug> <outdir>
Uses blankets/tiles/<slug>.png and the white-blanket room scenes in blankets/scenes/.
"""
import os
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(__file__))
import blanket_photoreal as BP
from blanket_pattern import make_pattern
import mockups as M

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SC = os.path.join(REPO, "blankets", "scenes")
BG = (246, 242, 236)
INK = (50, 45, 40)
SOFT = (110, 100, 90)

# scene, output size, repeat as fraction of blanket width, grow shaded parts
SCENES = [
    ("sofa", (2400, 1600), 0.42, True),
    ("armchair", (1600, 2000), 0.45, True),
    ("bed", (2400, 1600), 0.36, False),
    ("folded", (2000, 2000), 0.36, True),
]


def render(scene, size, frac, grow, tile):
    img = np.asarray(Image.open(f"{SC}/{scene}.png").convert("RGB").resize(size, Image.LANCZOS))
    m = BP.blanket_mask(img, do_grow=grow)
    if scene == "bed":
        # the drape hanging over the side needs the grow step; above it, grow leaks onto the pillows
        mg = BP.blanket_mask(img, do_grow=True)
        cut = int(0.56 * img.shape[0])
        m = m.copy()
        m[cut:] = np.maximum(m[cut:], mg[cut:])
    return BP.dress(img, m, tile, frac, bend=26.0 * size[0] / 1536)


def swatch(tile, w, h, rep):
    return make_pattern(tile, rep, w, h)


def rounded(im, r):
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, im.width - 1, im.height - 1), r, fill=255)
    out = Image.new("RGBA", im.size)
    out.paste(im, (0, 0), mask)
    return out


def shadowed(g, im, x, y, blur=22, off=14):
    sh = Image.new("L", g.size, 0)
    a = im.split()[3] if im.mode == "RGBA" else Image.new("L", im.size, 255)
    sh.paste(a, (x + off, y + off))
    sh = sh.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * 0.45))
    g.paste(Image.new("RGB", g.size, (120, 105, 90)), (0, 0), sh)
    g.paste(im, (x, y), im if im.mode == "RGBA" else None)


def build(slug, outdir):
    tile = f"{REPO}/blankets/tiles/{slug}.png"
    os.makedirs(outdir, exist_ok=True)
    outs = []

    def save(img, tag):
        p = f"{outdir}/{slug}-blanket-{len(outs) + 1:02d}-{tag}.jpg"
        (img if isinstance(img, Image.Image) else Image.fromarray(img)).convert("RGB").save(p, quality=90)
        outs.append(p)

    for name, size, frac, grow in SCENES:
        save(render(name, size, frac, grow, tile), name)

    # pattern close-up: about 16 x 11 inches of the real print
    W, H = M.OUT_W, M.OUT_H
    rep = int(W * 20 / 16)  # one repeat is ~20 in on the blanket
    save(swatch(tile, W, H, rep), "pattern")

    # size guide to scale (1 in = 13 px)
    g = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(g)
    d.text((W // 2, 100), "SIZE GUIDE", font=M.font(76, True), fill=INK, anchor="mm")
    d.text((W // 2, 172), "Shown to scale", font=M.font(38), fill=SOFT, anchor="mm")
    s = 13
    sizes = [(30, 40, "Lap / baby", "76 x 102 cm"), (50, 60, "Sofa throw", "127 x 152 cm"), (60, 80, "Bed / sharing", "152 x 203 cm")]
    gap = 150
    total = sum(w * s for w, _, _, _ in sizes) + gap * (len(sizes) - 1)
    x = (W - total) // 2
    base = 1330
    for w, h, label, cm in sizes:
        pw, ph = w * s, h * s
        sw = rounded(swatch(tile, pw, ph, int(20 * s)), 10)
        shadowed(g, sw, x, base - ph)
        cx = x + pw // 2
        d.text((cx, base + 60), f"{w} x {h} in", font=M.font(46, True), fill=INK, anchor="mm")
        d.text((cx, base + 115), f"{label}  ·  {cm}", font=M.font(32), fill=SOFT, anchor="mm")
        x += pw + gap
    save(g, "size")

    # details card
    g = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(g)
    fold = Image.open(outs[3]).convert("RGB").resize((1150, 1150), Image.LANCZOS)
    shadowed(g, rounded(fold, 28), 150, (H - 1150) // 2)
    d.text((1450, 300), "Blanket details", font=M.font(72, True), fill=INK)
    y = 460
    for t in ["Velveteen plush, extra soft", "Vivid print on one side", "Soft white back",
              "Machine wash cold", "3 sizes, lap to bed", "Free shipping"]:
        d.ellipse((1450, y + 14, 1470, y + 34), fill=(176, 120, 90))
        d.text((1500, y), t, font=M.font(44), fill=(70, 62, 55))
        y += 105
    save(g, "details")
    return outs


if __name__ == "__main__":
    for p in build(sys.argv[1], sys.argv[2]):
        print(p)
