"""Build the photo set for one pillow listing from real-looking room scenes.

usage: python3 pillow_photo_set.py <slug> <outdir> [--canvas] [--primary olive|rust|bed|armchair]
Scenes live in templates/pillow-scenes/ (plain white pillows, see pillow_photoreal.py).
"""
import os
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(__file__))
import pillow_photoreal as P
import mockups as M

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SC = os.path.join(REPO, "pipeline", "templates", "pillow-scenes")
W, H = M.OUT_W, M.OUT_H  # 2400 x 1600
K = W / 1536
SINGLES = {"olive": None, "rust": None, "bed": None, "armchair": None}
WIDE_CLIP = 734  # sunlit seat line in the wide scene (1536 px frame)


def scene(name):
    return np.asarray(Image.open(f"{SC}/scene-{name}.png").convert("RGB").resize((W, H), Image.LANCZOS))


def render(name, face, n=1, clip=None):
    P.CLIP_Y = int(clip * K) if clip else None
    img = scene(name)
    masks = P.white_masks(img, n)
    if len(masks) < n:
        raise SystemExit(f"{name}: found {len(masks)} pillows")
    for m in masks:
        img = P.apply(img, m, face)
    P.CLIP_Y = None
    return img, masks


def cutout(img, mask):
    ys, xs = np.nonzero(mask)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    rgba = np.dstack([img[y0:y1, x0:x1], (mask[y0:y1, x0:x1] * 255).astype(np.uint8)])
    im = Image.fromarray(rgba, "RGBA")
    a = im.split()[3].filter(ImageFilter.GaussianBlur(1.0))
    im.putalpha(a)
    return im


def on_card(g, pil, cx, bottom):
    """Paste a cut-out pillow with a soft contact shadow onto a flat card."""
    sh = Image.new("L", g.size, 0)
    d = ImageDraw.Draw(sh)
    w = pil.width
    d.ellipse((cx - w * 0.46, bottom - 22, cx + w * 0.46, bottom + 22), fill=120)
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    dark = Image.new("RGB", g.size, (120, 105, 90))
    g.paste(dark, (0, 0), sh)
    g.paste(pil, (int(cx - pil.width / 2), int(bottom - pil.height)), pil)


def build(slug, outdir, canvas=False, primary="olive"):
    face = P.face_from_print(f"{REPO}/products/{slug}-pillow.jpg")
    os.makedirs(outdir, exist_ok=True)
    outs = []
    renders = {}
    for name in SINGLES:
        img, masks = render(name + "-single", face)
        renders[name] = (img, masks[0])
    order = [primary] + [n for n in SINGLES if n != primary]

    def save(img, tag):
        p = f"{outdir}/{slug}-pillow-{len(outs) + 1:02d}-{tag}.jpg"
        Image.fromarray(img).save(p, quality=91)
        outs.append(p)

    save(renders[order[0]][0], order[0])
    wide, _ = render("wide-two", face, 2, WIDE_CLIP)
    if canvas:
        art = Image.open([f"{REPO}/designs/{f}" for f in os.listdir(f"{REPO}/designs") if f.startswith(slug + ".")][0]).convert("RGB")
        wide = P.add_canvas(wide, art, 766 * K, 95 * K, int(320 * K))
    save(wide, "matching" if canvas else "sofa")
    for n in order[1:]:
        save(renders[n][0], n)

    cut = cutout(*renders["olive"])
    # size guide, to scale
    g = Image.new("RGB", (W, H), (246, 242, 236))
    d = ImageDraw.Draw(g)
    d.text((W // 2, 110), "SIZE GUIDE", font=M.font(76, True), fill=(50, 45, 40), anchor="mm")
    d.text((W // 2, 185), "Shown to scale", font=M.font(38), fill=(110, 100, 90), anchor="mm")
    for cx, inch, cm in [(780, 16, "41 x 41 cm"), (1620, 18, "46 x 46 cm")]:
        w = inch * 46
        pil = cut.resize((w, int(cut.height * w / cut.width)), Image.LANCZOS)
        on_card(g, pil, cx, 1250)
        d.text((cx, 1325), f"{inch} x {inch} in", font=M.font(44, True), fill=(50, 45, 40), anchor="mm")
        d.text((cx, 1380), cm, font=M.font(34), fill=(110, 100, 90), anchor="mm")
    save(np.asarray(g), "size")
    # details
    g = Image.new("RGB", (W, H), (246, 242, 236))
    d = ImageDraw.Draw(g)
    w = 1150
    pil = cut.resize((w, int(cut.height * w / cut.width)), Image.LANCZOS)
    on_card(g, pil, 160 + w // 2, (H + pil.height) // 2)
    d.text((1500, 330), "Pillow details", font=M.font(72, True), fill=(50, 45, 40))
    y = 490
    for t in ["Soft spun polyester cover", "Printed on both sides", "Concealed zipper", "Insert included",
              "Matching canvas available" if canvas else "Original painted design", "Free shipping"]:
        d.ellipse((1500, y + 14, 1520, y + 34), fill=(176, 120, 90))
        d.text((1550, y), t, font=M.font(44), fill=(70, 62, 55))
        y += 105
    save(np.asarray(g), "details")
    return outs


if __name__ == "__main__":
    a = sys.argv[1:]
    pr = a[a.index("--primary") + 1] if "--primary" in a else "olive"
    for p in build(a[0], a[1], "--canvas" in a, pr):
        print(p)
