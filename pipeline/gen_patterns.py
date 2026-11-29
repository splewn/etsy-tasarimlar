"""Original boho / mid-century designs drawn in code (no third-party art).
usage: gen_patterns.py <outdir>
Writes: mug wraps (4000x2060, seamless left-right), pillow squares (3000x3000),
canvas art (3600x5400)."""
import sys, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

OUT = sys.argv[1]
CREAM = (243, 234, 220); TERRA = (192, 106, 72); RUST = (160, 78, 52)
MUSTARD = (214, 160, 72); SAGE = (150, 163, 132); OLIVE = (108, 118, 88)
BLUSH = (226, 178, 160); CHAR = (58, 52, 48); SAND = (222, 200, 170); TEAL = (78, 112, 112)


def grain(im, amt=10, seed=1):
    rng = np.random.default_rng(seed)
    a = np.asarray(im).astype(np.int16)
    n = rng.normal(0, amt, a.shape[:2])[..., None]
    paper = Image.fromarray(np.clip(a + n, 0, 255).astype(np.uint8))
    return paper.filter(ImageFilter.GaussianBlur(0.6))


def wobble_poly(cx, cy, r, n=90, amp=0.04, seed=0):
    rnd = random.Random(seed); ph = [rnd.random() * 6.28 for _ in range(3)]
    pts = []
    for i in range(n):
        t = i / n * 2 * math.pi
        rr = r * (1 + amp * (math.sin(3 * t + ph[0]) + 0.6 * math.sin(5 * t + ph[1]) + 0.4 * math.sin(7 * t + ph[2])))
        pts.append((cx + rr * math.cos(t), cy + rr * math.sin(t)))
    return pts


def arch(d, cx, base, w, h, cols, band):
    """rainbow arch: nested half-rounds"""
    for i, c in enumerate(cols):
        ww = w - 2 * i * band; hh = h - i * band
        if ww <= 0: break
        d.rounded_rectangle((cx - ww / 2, base - hh, cx + ww / 2, base + ww / 2), radius=ww / 2, fill=c)
    # cut bottom
    return


def tile_wrap(draw_fn, W=4000, H=2060, bg=CREAM, seed=0):
    """draw on a 3x-wide canvas then take the middle so motifs wrap seamlessly"""
    big = Image.new("RGB", (W * 3, H), bg); d = ImageDraw.Draw(big)
    draw_fn(d, W, H, random.Random(seed))
    mid = big.crop((W, 0, 2 * W, H))
    # fold the outer thirds in so motifs crossing the seam continue
    left = big.crop((0, 0, W, H)); right = big.crop((2 * W, 0, 3 * W, H))
    m = Image.new("L", (W, H), 0)
    for src in (left, right):
        diff = Image.eval(Image.blend(src.convert("L"), Image.new("L", (W, H), 0), 0), lambda p: p)
    return mid


# ---------- MUGS (motifs placed periodically with period W so seam is clean) ----------
def periodic(d, W, H, motifs):
    for (x, fn) in motifs:
        for k in (-1, 0, 1, 2):
            fn(d, x + k * W)


def mug_arches():
    W, H = 4000, 2060
    im = Image.new("RGB", (W, H), CREAM); d = ImageDraw.Draw(im)
    pal = [[TERRA, BLUSH, MUSTARD, CREAM], [SAGE, CREAM, TERRA, SAND], [MUSTARD, TERRA, CREAM, SAGE], [RUST, SAND, SAGE, CREAM]]
    rnd = random.Random(3)
    rows = [(520, 0), (1260, 0.5), (2000, 0)]
    n = 6; step = W / n
    for r, (base, off) in enumerate(rows):
        for i in range(n + 1):
            for k in (-1, 0, 1):
                cx = (i + off) * step + k * W
                cols = pal[(i + r) % 4]
                w = 470
                for j, c in enumerate(cols):
                    ww = w - j * 120
                    if ww <= 0: break
                    d.pieslice((cx - ww / 2, base - ww / 2, cx + ww / 2, base + ww / 2), 180, 360, fill=c)
    # little suns / dots between
    for r, base in enumerate([890, 1630]):
        for i in range(n):
            for k in (-1, 0, 1):
                cx = (i + (0.5 if r == 0 else 0)) * step + k * W + step / 2 * 0
                cx = (i + 0.25 + 0.5 * (r % 2)) * step + k * W
                d.ellipse((cx - 38, base - 38, cx + 38, base + 38), fill=MUSTARD if (i + r) % 2 else TERRA)
    return grain(im, 7, 3)


def mug_leaves():
    W, H = 4000, 2060
    im = Image.new("RGB", (W, H), (240, 236, 226)); d = ImageDraw.Draw(im)
    rnd = random.Random(11)
    def sprig(cx, cy, ang, L, col):
        for k in (-1, 0, 1):
            x0 = cx + k * W
            ex, ey = x0 + L * math.cos(ang), cy + L * math.sin(ang)
            d.line((x0, cy, ex, ey), fill=OLIVE, width=10)
            for j in range(1, 6):
                t = j / 6; px, py = x0 + (ex - x0) * t, cy + (ey - cy) * t
                for s in (-1, 1):
                    a = ang + s * 0.9; lw = 95 * (1 - t * 0.4)
                    lx, ly = px + lw * math.cos(a), py + lw * math.sin(a)
                    leaf = [(px, py)]
                    for q in range(1, 20):
                        u = q / 20; bulge = math.sin(u * math.pi) * lw * 0.32
                        bx = px + (lx - px) * u - bulge * math.sin(a); by = py + (ly - py) * u + bulge * math.cos(a)
                        leaf.append((bx, by))
                    for q in range(19, 0, -1):
                        u = q / 20; bulge = math.sin(u * math.pi) * lw * 0.32
                        bx = px + (lx - px) * u + bulge * math.sin(a); by = py + (ly - py) * u - bulge * math.cos(a)
                        leaf.append((bx, by))
                    d.polygon(leaf, fill=col)
    cols = [SAGE, OLIVE, (176, 186, 156), TERRA]
    gx, gy = 8, 3
    for j in range(gy):
        for i in range(gx):
            cx = (i + 0.5 * (j % 2)) * W / gx + rnd.uniform(-60, 60)
            cy = 300 + j * 720 + rnd.uniform(-60, 60)
            sprig(cx, cy, rnd.uniform(-2.2, -0.9) if j % 2 else rnd.uniform(-2.4, -0.7), rnd.uniform(380, 470), cols[(i + j) % 4] if (i + j) % 5 else TERRA)
    for _ in range(140):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        for k in (-1, 0, 1):
            d.ellipse((x + k * W - 9, y - 9, x + k * W + 9, y + 9), fill=MUSTARD)
    return grain(im, 6, 11)


def mug_midcentury():
    W, H = 4000, 2060
    im = Image.new("RGB", (W, H), (236, 226, 208)); d = ImageDraw.Draw(im)
    rnd = random.Random(21)
    n = 5; step = W / n
    for i in range(n):
        for k in (-1, 0, 1):
            x = i * step + k * W
            # blob
            d.polygon(wobble_poly(x + 300, 620, 300, amp=0.08, seed=i), fill=[TERRA, SAGE, MUSTARD, TEAL, BLUSH][i])
            # half circle
            d.pieslice((x + 50, 1150, x + 650, 1750), 180, 360, fill=[CHAR, RUST, OLIVE, TERRA, MUSTARD][i])
            # arc lines
            for j in range(3):
                d.arc((x + 520 - j * 50, 1180 - j * 50, x + 800 + j * 50, 1460 + j * 50), 200, 340, fill=CHAR, width=12)
            # dots grid
            for a in range(3):
                for b in range(3):
                    d.ellipse((x + 640 + a * 50, 240 + b * 50, x + 660 + a * 50, 260 + b * 50), fill=CHAR)
            # stem with leaves
            d.ellipse((x + 180, 1880, x + 260, 1960), fill=TERRA)
    return grain(im, 7, 21)


# ---------- PILLOWS (square) ----------
def pillow_wavy_check():
    S = 3000; im = Image.new("RGB", (S, S), CREAM)
    a = np.zeros((S, S, 3), np.uint8)
    y, x = np.mgrid[0:S, 0:S].astype(np.float32)
    n = 8; c = S / n
    xx = x + 70 * np.sin(y / c * math.pi); yy = y + 70 * np.sin(x / c * math.pi)
    chk = ((np.floor(xx / c) + np.floor(yy / c)) % 2).astype(bool)
    a[:] = CREAM; a[chk] = SAGE
    return grain(Image.fromarray(a), 7, 31)


def pillow_sun():
    S = 3000; im = Image.new("RGB", (S, S), (238, 224, 204)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1900, S, S), fill=SAND)
    for i, c in enumerate([TERRA, BLUSH, MUSTARD]):
        r = 900 - i * 230
        d.pieslice((1500 - r, 1900 - r, 1500 + r, 1900 + r), 180, 360, fill=c)
    # rays
    for k in range(13):
        a = math.pi + k * math.pi / 12
        x0, y0 = 1500 + 1020 * math.cos(a), 1900 + 1020 * math.sin(a)
        x1, y1 = 1500 + 1250 * math.cos(a), 1900 + 1250 * math.sin(a)
        d.line((x0, y0, x1, y1), fill=RUST, width=34)
    # hills
    d.polygon(wobble_poly(600, 2500, 800, amp=0.03, seed=2), fill=SAGE)
    d.polygon(wobble_poly(2500, 2650, 900, amp=0.03, seed=5), fill=OLIVE)
    return grain(im, 8, 41)


def pillow_lines():
    S = 3000; im = Image.new("RGB", (S, S), (240, 233, 222)); d = ImageDraw.Draw(im)
    rnd = random.Random(51)
    rows = 9; h = S / rows
    for r in range(rows):
        y0 = r * h; style = r % 3
        if style == 0:
            for i in range(14):
                x = i * S / 13
                d.polygon([(x - 70, y0 + h * 0.75), (x, y0 + h * 0.25), (x + 70, y0 + h * 0.75)], outline=CHAR, width=16)
        elif style == 1:
            yy = y0 + h / 2
            d.line((0, yy - 30, S, yy - 30), fill=TERRA, width=18); d.line((0, yy + 30, S, yy + 30), fill=TERRA, width=18)
            for i in range(30):
                x = i * S / 29; d.ellipse((x - 16, yy - 16, x + 16, yy + 16), fill=CHAR)
        else:
            for i in range(26):
                x = i * S / 25 + rnd.uniform(-8, 8)
                d.line((x, y0 + h * 0.2, x + 40, y0 + h * 0.8), fill=CHAR, width=14)
    return grain(im, 8, 51)


# ---------- CANVAS (2:3 portrait) ----------
def canvas_arches():
    W, H = 3600, 5400; im = Image.new("RGB", (W, H), (240, 230, 214)); d = ImageDraw.Draw(im)
    d.rectangle((0, 3900, W, H), fill=(226, 208, 184))
    cols = [TERRA, CREAM, MUSTARD, (240, 230, 214), SAGE, CREAM, RUST]
    cx, base = 1800, 3900
    for i, c in enumerate(cols):
        w = 2600 - i * 340
        if w <= 0: break
        d.rounded_rectangle((cx - w / 2, base - w * 0.95, cx + w / 2, base + 10), radius=w / 2, fill=c)
    d.ellipse((2450, 900, 3050, 1500), fill=MUSTARD)
    d.polygon(wobble_poly(700, 4300, 520, amp=0.06, seed=4), fill=OLIVE)
    d.polygon(wobble_poly(3000, 4600, 420, amp=0.06, seed=8), fill=BLUSH)
    return grain(im, 9, 61)


def canvas_midcentury():
    W, H = 3600, 5400; im = Image.new("RGB", (W, H), (234, 222, 200)); d = ImageDraw.Draw(im)
    d.polygon(wobble_poly(1300, 1700, 1100, amp=0.07, seed=1), fill=SAGE)
    d.pieslice((1400, 2600, 3400, 4600), 180, 360, fill=TERRA)
    d.rectangle((1400, 3600, 3400, 3640), fill=CHAR)
    d.ellipse((2500, 900, 3150, 1550), fill=MUSTARD)
    for j in range(4):
        d.arc((300 - j * 90, 3500 - j * 90, 1300 + j * 90, 4500 + j * 90), 180, 300, fill=CHAR, width=26)
    for a in range(5):
        for b in range(5):
            d.ellipse((2600 + a * 110, 4300 + b * 110, 2640 + a * 110, 4340 + b * 110), fill=CHAR)
    d.line((900, 5100, 1100, 3900), fill=OLIVE, width=30)
    for k in range(5):
        y = 4100 + k * 220; d.ellipse((960 - 170 + (k % 2) * 220, y - 60, 960 + 50 + (k % 2) * 220, y + 60), fill=OLIVE)
    return grain(im, 9, 71)


if __name__ == "__main__":
    import os; os.makedirs(OUT, exist_ok=True)
    jobs = {"boho-rainbow-arches-pattern-mug": mug_arches, "sage-botanical-sprigs-mug": mug_leaves,
            "mid-century-abstract-shapes-mug": mug_midcentury, "sage-wavy-checkerboard-pillow": pillow_wavy_check,
            "boho-sunset-hills-pillow": pillow_sun, "boho-geometric-stripes-pillow": pillow_lines,
            "boho-rainbow-arch-canvas": canvas_arches, "mid-century-abstract-canvas": canvas_midcentury}
    for k, f in jobs.items():
        im = f(); im.save(f"{OUT}/{k}.jpg", quality=93); print(k, im.size)
