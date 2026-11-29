"""Seamless wrap-around landscape panoramas for mugs (4000x2060, 1.94:1).
Every ridge uses integer-frequency sines over the width, so the left and right
edges meet perfectly; nothing important sits in the top/bottom 7% (11oz crop).
usage: gen_panorama.py <outdir>"""
import sys, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 4000, 2060


def ridge(seed, base, amp, freqs=(1, 2, 3, 5, 8, 13), rough=1.0):
    rnd = random.Random(seed)
    x = np.arange(W) / W * 2 * math.pi
    y = np.zeros(W)
    for i, f in enumerate(freqs):
        a = amp * rnd.uniform(0.5, 1.0) / (1 + i * 0.6) * (rough if f > 4 else 1)
        y += a * np.sin(f * x + rnd.uniform(0, 6.283))
    return base + y


def vgrad(top, bot, h0=0, h1=H):
    t = np.clip((np.arange(H) - h0) / max(1, h1 - h0), 0, 1)[:, None, None]
    c = np.array(top)[None, None, :] * (1 - t) + np.array(bot)[None, None, :] * t
    return np.repeat(c, W, axis=1)


def fill_below(arr, yline, col, fade=None):
    yy = np.arange(H)[:, None]
    m = yy >= yline[None, :]
    if fade is not None:  # vertical tint toward fade color
        t = np.clip((yy - yline[None, :]) / 500, 0, 1)[..., None]
        c = np.array(col) * (1 - t) + np.array(fade) * t
        arr[m] = c[m] if c.ndim == 3 else c
    else:
        arr[m] = col
    return arr


def grain(a, amt=6, seed=1):
    rng = np.random.default_rng(seed)
    a = a + rng.normal(0, amt, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7))


def sun(arr, cx, cy, r, col, glow):
    yy, xx = np.mgrid[0:H, 0:W]
    for dx in (-W, 0, W):
        d = np.sqrt((xx - cx - dx) ** 2 + (yy - cy) ** 2)
        g = np.clip(1 - d / (r * 4), 0, 1) ** 2 * glow
        arr[:] = arr * (1 - g[..., None]) + np.array(col) * g[..., None]
        arr[d < r] = col
    return arr


def misty_mountains():
    a = vgrad((247, 214, 190), (250, 236, 222), 0, int(H * 0.6)).astype(float)
    a = sun(a, 3240, 560, 160, (244, 170, 120), 0.45)
    layers = [((214, 170, 160), 880, 210), ((190, 140, 135), 1050, 190), ((158, 112, 112), 1250, 170),
              ((122, 86, 92), 1450, 150), ((86, 62, 72), 1680, 120)]
    for i, (c, b, am) in enumerate(layers):
        a = fill_below(a, ridge(10 + i, b, am, rough=1.4 if i < 2 else 1), c)
        # mist band
        yy = np.arange(H)[:, None]; mist = np.exp(-((yy - (b + 120)) / 90.0) ** 2) * 0.12
        a = a * (1 - mist[..., None]) + np.array((250, 235, 225)) * mist[..., None]
    return grain(a, 5, 1)


def pine_forest_night():
    a = vgrad((24, 36, 58), (70, 86, 110), 0, int(H * 0.75)).astype(float)
    rnd = random.Random(7)
    im = grain(a, 4, 7); d = ImageDraw.Draw(im)
    for _ in range(420):
        x, y = rnd.uniform(0, W), rnd.uniform(H * 0.07, H * 0.55); r = rnd.choice([2, 2, 3, 4])
        d.ellipse((x - r, y - r, x + r, y + r), fill=(250, 244, 220))
    # moon
    d.ellipse((2700, 300, 2950, 550), fill=(246, 236, 206))
    a = np.asarray(im).astype(float)
    a = fill_below(a, ridge(3, 1250, 160), (52, 68, 86))
    im = Image.fromarray(a.astype(np.uint8)); d = ImageDraw.Draw(im)
    # pine rows (periodic)
    for row, (base, hmin, hmax, col, n) in enumerate([(1500, 220, 340, (38, 58, 62), 70), (1700, 260, 420, (28, 44, 48), 60), (1930, 300, 480, (18, 30, 34), 52)]):
        rr = random.Random(100 + row)
        for i in range(n):
            x = (i + rr.uniform(-0.3, 0.3)) * W / n; h = rr.uniform(hmin, hmax); w = h * 0.36
            for k in (-1, 0, 1):
                X = x + k * W
                for t in range(5):
                    y0 = base - h + t * h / 5.5; ww = w * (0.35 + t * 0.16)
                    d.polygon([(X, y0), (X - ww, y0 + h / 3.2), (X + ww, y0 + h / 3.2)], fill=col)
                d.rectangle((X - 8, base - h * 0.1, X + 8, base + 40), fill=col)
        d.rectangle((0, base, W, H), fill=col)
    return im.filter(ImageFilter.GaussianBlur(0.6))


def sage_hills():
    a = vgrad((236, 232, 214), (246, 240, 226), 0, int(H * 0.5)).astype(float)
    a = sun(a, 2900, 640, 150, (232, 196, 132), 0.35)
    cols = [(196, 204, 176), (170, 182, 150), (146, 160, 128), (120, 136, 106), (96, 112, 86)]
    for i, c in enumerate(cols):
        a = fill_below(a, ridge(40 + i, 900 + i * 210, 120 - i * 10, freqs=(1, 2, 3, 4), rough=0.5), c)
    im = grain(a, 5, 4); d = ImageDraw.Draw(im)
    rnd = random.Random(9)
    # small wildflowers on front hill
    for _ in range(260):
        x = rnd.uniform(0, W); y = rnd.uniform(1760, 1900)
        c = rnd.choice([(236, 226, 206), (222, 170, 120), (206, 140, 120), (240, 210, 130)])
        for k in (-1, 0, 1):
            d.ellipse((x + k * W - 6, y - 6, x + k * W + 6, y + 6), fill=c)
    return im


if __name__ == "__main__":
    out = sys.argv[1]
    for name, f in [("misty-mountain-sunrise", misty_mountains), ("pine-forest-starry-night", pine_forest_night), ("sage-rolling-hills", sage_hills)]:
        im = f()
        # seam check: left and right columns must match
        a = np.asarray(im).astype(int)
        print(name, im.size, "seam diff", int(np.abs(a[:, 0] - a[:, -1]).mean()))
        im.save(f"{out}/{name}.jpg", quality=93)
