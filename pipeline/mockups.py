"""Etsy kanvas mockup üretici.

Kullanım: python3 mockups.py <art_path> <slug> <out_dir> [--anchor top|center|bottom]
Çıktı: <slug>-01-living.jpg ... <slug>-08-details.jpg (2400x1600, 8 görsel)
"""
import sys, os, argparse
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageStat, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
TPL = os.path.join(HERE, "templates")
OUT_W, OUT_H = 2400, 1600

# Şablon koordinatları 1536x1024 oda görsellerine göre.
# cx: canvas yatay merkezi, bottom: canvas alt kenarı, ppi: 1 inç kaç piksel
ROOMS = [
    dict(key="01-living",  file="room-living-sofa.png",      cx=797,  bottom=545, ppi=13.6, size=(24, 36)),
    dict(key="02-bedroom", file="room-bedroom.png",          cx=767,  bottom=505, ppi=11.3, size=(24, 36)),
    dict(key="03-dining",  file="room-dining-sideboard.png", cx=900,  bottom=640, ppi=13.3, size=(18, 24)),
    dict(key="04-entry",   file="room-entryway-sage.png",    cx=860,  bottom=630, ppi=14.4, size=(18, 24)),
    dict(key="05-nook",    file="room-reading-nook.png",     cx=1060, bottom=600, ppi=16.0, size=(16, 20)),
]

SIZES = [(8, 10), (12, 16), (16, 20), (18, 24), (24, 36)]
CM = {(8, 10): "20x25 cm", (12, 16): "30x41 cm", (16, 20): "41x51 cm", (18, 24): "46x61 cm", (24, 36): "61x91 cm"}


def font(sz, bold=False):
    name = "Inter-SemiBold.otf" if bold else "Inter-Regular.otf"
    for p in [f"/usr/share/fonts/opentype/inter/{name}", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    return ImageFont.load_default()


def crop_to(art, w_in, h_in, anchor="center"):
    """Sanatı istenen en-boy oranına kırp (dikey)."""
    W, H = art.size
    target = w_in / h_in
    if W / H > target:  # fazla geniş
        nw = int(H * target)
        x = (W - nw) // 2
        return art.crop((x, 0, x + nw, H))
    nh = int(W / target)
    y = {"top": 0, "bottom": H - nh}.get(anchor, (H - nh) // 2)
    return art.crop((0, y, W, y + nh))


def canvas_on_wall(room, art, w_in, h_in, cx, bottom, ppi, anchor):
    room = room.convert("RGB").copy()
    w, h = int(w_in * ppi), int(h_in * ppi)
    x0, y0 = int(cx - w / 2), int(bottom - h)
    # duvar ışığını taklit et
    wall = room.crop((max(x0, 0), max(y0, 0), min(x0 + w, room.width), min(y0 + h, room.height)))
    lum = sum(ImageStat.Stat(wall.convert("L")).mean) / 255.0
    factor = min(1.0, 0.82 + 0.2 * lum)
    piece = crop_to(art, w_in, h_in, anchor).resize((w, h), Image.LANCZOS)
    piece = Image.eval(piece, lambda v: int(v * factor))
    # gölge
    sh = Image.new("L", room.size, 0)
    ImageDraw.Draw(sh).rectangle((x0 + 6, y0 + 10, x0 + w + 10, y0 + h + 14), fill=120)
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    room = Image.composite(Image.new("RGB", room.size, (30, 25, 20)), room, sh)
    room.paste(piece, (x0, y0))
    # kanvas kenarı (ince koyu çizgi + üst ışık)
    d = ImageDraw.Draw(room)
    d.rectangle((x0, y0, x0 + w - 1, y0 + h - 1), outline=(60, 55, 50), width=1)
    d.line((x0 + 1, y0 + 1, x0 + w - 2, y0 + 1), fill=(255, 255, 255), width=1)
    return room.resize((OUT_W, OUT_H), Image.LANCZOS)


def size_guide(art, anchor):
    """Gerçek orana göre boyut rehberi: kanepe (213 cm) üzerinde 5 boyut."""
    img = Image.new("RGB", (OUT_W, OUT_H), (246, 242, 236))
    d = ImageDraw.Draw(img)
    d.text((OUT_W // 2, 90), "SIZE GUIDE", font=font(76, True), fill=(50, 45, 40), anchor="mm")
    d.text((OUT_W // 2, 165), "Shown to scale above an 84 in (213 cm) sofa", font=font(38), fill=(110, 100, 90), anchor="mm")
    ppi = 13.0  # rehber ölçeği (1 inç = 13 px)
    sofa_w, seat_h, back_h = int(84 * ppi), int(18 * ppi), int(14 * ppi)
    sx0 = (OUT_W - sofa_w) // 2
    floor = OUT_H - 110
    arm = int(8 * ppi)
    d.rounded_rectangle((sx0 + arm // 2, floor - seat_h - back_h, sx0 + sofa_w - arm // 2, floor - seat_h + 30), radius=30, fill=(226, 217, 204))
    d.rounded_rectangle((sx0, floor - seat_h, sx0 + sofa_w, floor - 20), radius=26, fill=(214, 204, 190))
    d.rounded_rectangle((sx0, floor - seat_h - 60, sx0 + arm, floor - 20), radius=26, fill=(205, 194, 179))
    d.rounded_rectangle((sx0 + sofa_w - arm, floor - seat_h - 60, sx0 + sofa_w, floor - 20), radius=26, fill=(205, 194, 179))
    d.line((OUT_W * 0.1, floor, OUT_W * 0.9, floor), fill=(200, 190, 178), width=3)
    base = floor - seat_h - back_h - 70
    gap = 60
    total = sum(int(w * ppi) for w, _ in SIZES) + gap * (len(SIZES) - 1)
    x = (OUT_W - total) // 2
    for (w_in, h_in) in SIZES:
        w, h = int(w_in * ppi), int(h_in * ppi)
        y = base - h
        piece = crop_to(art, w_in, h_in, anchor).resize((w, h), Image.LANCZOS)
        sh = Image.new("L", img.size, 0)
        ImageDraw.Draw(sh).rectangle((x + 5, y + 8, x + w + 8, y + h + 10), fill=90)
        img = Image.composite(Image.new("RGB", img.size, (60, 50, 40)), img, sh.filter(ImageFilter.GaussianBlur(8)))
        img.paste(piece, (x, y))
        d = ImageDraw.Draw(img)
        d.text((x + w // 2, y - 70), f'{w_in}x{h_in} in', font=font(36, True), fill=(50, 45, 40), anchor="mm")
        d.text((x + w // 2, y - 28), CM[(w_in, h_in)], font=font(30), fill=(110, 100, 90), anchor="mm")
        x += w + gap
    return img


def details(art):
    img = Image.new("RGB", (OUT_W, OUT_H), (246, 242, 236))
    d = ImageDraw.Draw(img)
    crop = art.crop((art.width // 4, art.height // 3, art.width // 4 + art.width // 2, art.height // 3 + art.width // 2))
    crop = crop.resize((1250, 1250), Image.LANCZOS)
    img.paste(crop, (120, 175))
    d.rectangle((120, 175, 1370, 1425), outline=(80, 70, 60), width=2)
    d.text((1500, 260), "Canvas details", font=font(72, True), fill=(50, 45, 40))
    lines = [
        "Matte canvas, 1.25 in (3.2 cm) deep",
        "Stretched on a solid pine frame",
        "Image wraps around the edges",
        "Hanging hardware included",
        "Printed to order in the US or Europe",
        "Free shipping",
    ]
    y = 420
    for t in lines:
        d.ellipse((1500, y + 14, 1520, y + 34), fill=(176, 120, 90))
        d.text((1550, y), t, font=font(44), fill=(70, 62, 55))
        y += 105
    d.text((1500, y + 40), "Artwork created with AI assistance", font=font(34), fill=(130, 120, 110))
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("art"); ap.add_argument("slug"); ap.add_argument("out")
    ap.add_argument("--anchor", default="center")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    art = Image.open(a.art).convert("RGB")
    outs = []
    for r in ROOMS:
        room = Image.open(os.path.join(TPL, r["file"]))
        im = canvas_on_wall(room, art, *r["size"], r["cx"], r["bottom"], r["ppi"], a.anchor)
        p = os.path.join(a.out, f"{a.slug}-{r['key']}.jpg"); im.save(p, quality=90); outs.append(p)
    p = os.path.join(a.out, f"{a.slug}-06-flat.jpg")
    flat = Image.new("RGB", (OUT_W, OUT_H), (246, 242, 236))
    piece = art.resize((int(1450 * art.width / art.height), 1450), Image.LANCZOS)
    flat.paste(piece, ((OUT_W - piece.width) // 2, 75)); flat.save(p, quality=90); outs.append(p)
    p = os.path.join(a.out, f"{a.slug}-07-size-guide.jpg"); size_guide(art, a.anchor).save(p, quality=90); outs.append(p)
    p = os.path.join(a.out, f"{a.slug}-08-details.jpg"); details(art).save(p, quality=90); outs.append(p)
    print("\n".join(outs))


if __name__ == "__main__":
    main()
