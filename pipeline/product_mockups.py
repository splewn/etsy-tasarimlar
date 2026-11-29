"""Pillow & mug mockups. Usage: product_mockups.py pillow|mug <slug> <repo>"""
import sys, os, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import mockups as M

S = M.OUT_W / 1536.0  # template -> output scale

def art_of(repo, slug):
    return Image.open(glob.glob(f"{repo}/designs/{slug}.*")[0]).convert("RGB")

def pillow_face(sq, size, k=0.07, tilt=-3):
    """Square art -> puffy pillow RGBA of given size."""
    n = size
    src = np.asarray(sq.resize((n, n), Image.LANCZOS)).astype(np.float32)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    u = xx / (n - 1) * 2 - 1; v = yy / (n - 1) * 2 - 1
    su = u / (1 - k * (1 - v ** 2)); sv = v / (1 - k * (1 - u ** 2))
    inside = (np.abs(su) <= 1) & (np.abs(sv) <= 1)
    sx = np.clip(((su + 1) / 2 * (n - 1)).round().astype(int), 0, n - 1)
    sy = np.clip(((sv + 1) / 2 * (n - 1)).round().astype(int), 0, n - 1)
    out = src[sy, sx]
    # shading: darker toward edges, light from top-left
    r = np.sqrt(su ** 2 + sv ** 2) / 1.41
    shade = 1.0 - 0.28 * np.clip(r, 0, 1) ** 2.2 + 0.06 * (-(su + sv) / 2)
    out = np.clip(out * shade[..., None], 0, 255)
    a = (inside * 255).astype(np.uint8)
    img = Image.fromarray(out.astype(np.uint8)).convert("RGBA")
    img.putalpha(Image.fromarray(a).filter(ImageFilter.GaussianBlur(1.2)))
    return img.rotate(tilt, resample=Image.BICUBIC, expand=True)

def place(bg, obj, cx, bottom, shadow=True):
    x, y = int(cx - obj.width / 2), int(bottom - obj.height)
    if shadow:
        sh = Image.new("L", bg.size, 0)
        a = obj.split()[3].point(lambda p: 150 if p > 10 else 0)
        sh.paste(a, (x + 10, y + 16))
        sh = sh.filter(ImageFilter.GaussianBlur(18))
        bg = Image.composite(Image.new("RGB", bg.size, (40, 32, 26)), bg, sh)
    bg.paste(obj, (x, y), obj)
    return bg

def square_crop(art, off):
    w, h = art.size; y = int((h - w) * off)
    return art.crop((0, y, w, y + w))

def pillow_set(repo, slug, off, outdir):
    art = art_of(repo, slug); sq = square_crop(art, off)
    room = Image.open(os.path.join(M.TPL, "room-living-sofa.png"))
    ppi = 13.6
    # 1) matching set: canvas 18x24 on wall + two 18" pillows on sofa
    scene = M.canvas_on_wall(room, art, 18, 24, 800, 560, ppi, "center")
    P = int(185 * S)
    scene = place(scene, pillow_face(sq, P, tilt=-5), 690 * S, 785 * S)
    scene = place(scene, pillow_face(sq, P, tilt=4), 930 * S, 785 * S)
    outs = []
    p = f"{outdir}/{slug}-pillow-01-matching.jpg"; scene.save(p, quality=90); outs.append(p)
    # 2) pillow-only sofa scene (hero)
    hero = room.convert("RGB").resize((M.OUT_W, M.OUT_H), Image.LANCZOS)
    big = pillow_face(sq, int(190 * S), tilt=-3)
    hero = place(hero, big, 930 * S, 785 * S)
    # zoom crop around pillow
    cx, cy = int(930 * S), int(700 * S); zw, zh = 1200, 800
    zoom = hero.crop((cx - zw // 2, cy - zh // 2, cx + zw // 2, cy + zh // 2)).resize((M.OUT_W, M.OUT_H), Image.LANCZOS)
    p = f"{outdir}/{slug}-pillow-02-closeup.jpg"; zoom.save(p, quality=90); outs.insert(0, p)  # hero first
    p = f"{outdir}/{slug}-pillow-03-sofa.jpg"; hero.save(p, quality=90); outs.append(p)
    # 4) size guide
    g = Image.new("RGB", (M.OUT_W, M.OUT_H), (246, 242, 236)); d = ImageDraw.Draw(g)
    d.text((M.OUT_W // 2, 110), "SIZE GUIDE", font=M.font(76, True), fill=(50, 45, 40), anchor="mm")
    d.text((M.OUT_W // 2, 185), "Shown to scale", font=M.font(38), fill=(110, 100, 90), anchor="mm")
    sc = 46
    for i, (inch, cm) in enumerate([(16, "41 x 41 cm"), (18, "46 x 46 cm")]):
        pf = pillow_face(sq, int(inch * sc), tilt=0, k=0.06)
        cx = [800, 1600][i]
        g.paste(pf, (cx - pf.width // 2, 1250 - pf.height), pf)
        d.text((cx, 1320), f"{inch} x {inch} in", font=M.font(44, True), fill=(50, 45, 40), anchor="mm")
        d.text((cx, 1375), cm, font=M.font(34), fill=(110, 100, 90), anchor="mm")
    p = f"{outdir}/{slug}-pillow-04-size.jpg"; g.save(p, quality=90); outs.append(p)
    # 5) details
    g = Image.new("RGB", (M.OUT_W, M.OUT_H), (246, 242, 236)); d = ImageDraw.Draw(g)
    pf = pillow_face(sq, 1150, tilt=0, k=0.06); g.paste(pf, (160, (M.OUT_H - pf.height) // 2), pf)
    d.text((1500, 330), "Pillow details", font=M.font(72, True), fill=(50, 45, 40))
    y = 490
    for t in ["Soft spun polyester cover", "Printed on both sides", "Concealed zipper", "Insert included", "Matching canvas available", "Free shipping"]:
        d.ellipse((1500, y + 14, 1520, y + 34), fill=(176, 120, 90)); d.text((1550, y), t, font=M.font(44), fill=(70, 62, 55)); y += 105
    p = f"{outdir}/{slug}-pillow-05-details.jpg"; g.save(p, quality=90); outs.append(p)
    return outs

def mug_render(wrap, H, center=0.81, handle="right"):
    """wrap: 2.15:1 print image. Returns RGBA mug of height ~H (plus handle)."""
    D = int(H / 1.19); W = D
    wa = np.asarray(wrap).astype(np.float32); ph, pw = wa.shape[:2]
    body_h = H; rim = int(D * 0.09)
    out = np.zeros((body_h + rim, W, 4), np.float32)
    xs = (np.arange(W) + 0.5) / W * 2 - 1
    th = np.arcsin(np.clip(xs, -1, 1))
    u = (center + th / (2 * np.pi)) % 1.0
    sx = np.clip((u * (pw - 1)).astype(int), 0, pw - 1)
    m = 0.05
    for y in range(body_h):
        # bottom edge curves down a bit, top straight under the rim ellipse
        v = (y / (body_h - 1) - m) / (1 - 2 * m)
        col = np.full((W, 3), 250.0)
        ok = (v >= 0) & (v <= 1)
        if ok:
            sy = int(v * (ph - 1)); col = wa[sy, sx]
        shade = 0.70 + 0.30 * np.cos(th) + 0.10 * np.exp(-((xs + 0.45) / 0.12) ** 2)
        out[y + rim // 2, :, :3] = np.clip(col * shade[:, None], 0, 255)
        out[y + rim // 2, :, 3] = 255
    img = Image.fromarray(out.astype(np.uint8), "RGBA")
    d = ImageDraw.Draw(img)
    # top rim (mouth) ellipse
    d.ellipse((0, 0, W - 1, rim), fill=(235, 233, 230, 255), outline=(205, 200, 195, 255), width=2)
    d.ellipse((int(W * 0.04), int(rim * 0.18), int(W * 0.96), int(rim * 0.9)), fill=(200, 196, 190, 255))
    # rounded bottom: mask
    mk = Image.new("L", img.size, 0); md = ImageDraw.Draw(mk)
    md.rectangle((0, rim // 2, W, img.height - rim // 2), fill=255)
    md.ellipse((0, img.height - rim, W - 1, img.height - 1), fill=255)
    md.ellipse((0, 0, W - 1, rim), fill=255)
    img.putalpha(Image.composite(img.split()[3], Image.new("L", img.size, 0), mk))
    # handle
    hw = int(D * 0.42); full = Image.new("RGBA", (W + hw, img.height), (0, 0, 0, 0))
    hd = ImageDraw.Draw(full)
    t = int(D * 0.13); top = int(img.height * 0.22); bot = int(img.height * 0.78)
    box = (W - hw - t // 2, top, W + hw - t, bot)
    hd.ellipse(box, outline=(225, 222, 218, 255), width=t)
    hd.ellipse((box[0] + t // 3, box[1] + t // 3, box[2] - t // 3, box[3] - t // 3), outline=(245, 243, 240, 255), width=max(2, t // 3))
    if handle == "left":
        full = full.transpose(Image.FLIP_LEFT_RIGHT)  # flip only the handle layer
        full.paste(img, (hw, 0), img)
    else:
        full.paste(img, (0, 0), img)
    return full

def mug_set(repo, slug, outdir):
    art = art_of(repo, slug)
    wrap = Image.open(f"{repo}/products/{slug}-mug.jpg").convert("RGB")
    outs = []
    # 1) studio hero: two mugs (both handles) on warm backdrop
    g = Image.new("RGB", (M.OUT_W, M.OUT_H), (238, 230, 220))
    grad = Image.linear_gradient("L").resize((M.OUT_W, M.OUT_H))
    g = Image.composite(Image.new("RGB", g.size, (214, 203, 190)), g, grad.point(lambda p: int(p * 0.6)))
    mr = mug_render(wrap, 760, 0.81, "right"); ml = mug_render(wrap, 640, 0.19, "left")
    g = place(g, ml, 700, 1300); g = place(g, mr, 1650, 1340)
    p = f"{outdir}/{slug}-mug-01-hero.jpg"; g.save(p, quality=90); outs.append(p)
    # 2) matching close-up: canvas on wall + mug on sideboard (true scale, zoomed)
    room = Image.open(os.path.join(M.TPL, "room-dining-sideboard.png")).convert("RGB")
    x0, y0, x1, y1 = 620, 290, 1250, 710
    z = M.OUT_W / (x1 - x0)
    bg = room.crop((x0, y0, x1, y1)).resize((M.OUT_W, int((y1 - y0) * z)), Image.LANCZOS).crop((0, 0, M.OUT_W, M.OUT_H))
    ppi = 13.3 * z
    cw, ch = int(18 * ppi), int(24 * ppi)
    piece = M.crop_to(art, 18, 24).resize((cw, ch), Image.LANCZOS)
    cx, cb = (900 - x0) * z, (640 - y0) * z
    cxp, cyp = int(cx - cw / 2), int(cb - ch)
    sh = Image.new("L", bg.size, 0); ImageDraw.Draw(sh).rectangle((cxp + 12, cyp + 20, cxp + cw + 20, cyp + ch + 28), fill=120)
    bg = Image.composite(Image.new("RGB", bg.size, (30, 25, 20)), bg, sh.filter(ImageFilter.GaussianBlur(22)))
    bg.paste(piece, (cxp, cyp))
    mug = mug_render(wrap, int(3.8 * ppi * 1.35), 0.81, "right")
    bg = place(bg, mug, (1080 - x0) * z, (702 - y0) * z)
    p = f"{outdir}/{slug}-mug-02-matching.jpg"; bg.save(p, quality=90); outs.append(p)
    # 3) both sides
    g = Image.new("RGB", (M.OUT_W, M.OUT_H), (246, 242, 236)); d = ImageDraw.Draw(g)
    d.text((M.OUT_W // 2, 130), "Printed on both sides", font=M.font(70, True), fill=(50, 45, 40), anchor="mm")
    g = place(g, mug_render(wrap, 700, 0.19, "left"), 700, 1330); g = place(g, mug_render(wrap, 700, 0.81, "right"), 1700, 1330)
    d = ImageDraw.Draw(g)
    d.text((700, 1430), "Left-handed view", font=M.font(38), fill=(110, 100, 90), anchor="mm")
    d.text((1700, 1430), "Right-handed view", font=M.font(38), fill=(110, 100, 90), anchor="mm")
    p = f"{outdir}/{slug}-mug-03-sides.jpg"; g.save(p, quality=90); outs.append(p)
    # 4) details / sizes
    g = Image.new("RGB", (M.OUT_W, M.OUT_H), (246, 242, 236)); d = ImageDraw.Draw(g)
    g = place(g, mug_render(wrap, 540, 0.81, "right"), 470, 1200); g = place(g, mug_render(wrap, 640, 0.81, "right"), 1060, 1200)
    d = ImageDraw.Draw(g)
    d.text((440, 1290), "11 oz", font=M.font(42, True), fill=(50, 45, 40), anchor="mm")
    d.text((1020, 1290), "15 oz", font=M.font(42, True), fill=(50, 45, 40), anchor="mm")
    d.text((1500, 330), "Mug details", font=M.font(72, True), fill=(50, 45, 40))
    y = 490
    for t in ["Glossy white ceramic", "Printed on both sides", "Dishwasher safe", "Microwave safe", "Matching canvas available", "Free US shipping"]:
        d.ellipse((1500, y + 14, 1520, y + 34), fill=(176, 120, 90)); d.text((1550, y), t, font=M.font(44), fill=(70, 62, 55)); y += 105
    p = f"{outdir}/{slug}-mug-04-details.jpg"; g.save(p, quality=90); outs.append(p)
    return outs


if __name__ == "__main__":
    kind, slug, repo = sys.argv[1], sys.argv[2], sys.argv[3]
    off = float(sys.argv[4]) if len(sys.argv) > 4 else 0.5
    od = f"{repo}/mockups/{slug}"; os.makedirs(od, exist_ok=True)
    if kind == "pillow":
        print("\n".join(pillow_set(repo, slug, off, od)))
    elif kind == "mug":
        print("\n".join(mug_set(repo, slug, od)))
