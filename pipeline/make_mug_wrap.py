"""Mug wrap that fits both 11oz (2475x1155) and 15oz (2475x1275) print areas.

Ratio 1.94 (15oz). With "fill" on 11oz the top/bottom ~4.7% are trimmed, so art
panels keep a 5% margin and nothing important is cut on either size.
usage: make_mug_wrap.py <design> <out>
"""
import sys
from PIL import Image, ImageFilter, ImageDraw

W, H = 4000, int(4000 * 1275 / 2475)
PANEL_H = int(H * 0.90)
PANEL_W = int(PANEL_H * 0.69)
CENTERS = (0.19, 0.81)


def cover(im, w, h):
    s = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * s + 1), int(im.height * s + 1)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


def feather_mask(w, h, r):
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rectangle((r, r, w - r, h - r), fill=255)
    return m.filter(ImageFilter.GaussianBlur(r / 2))


def main(src, out):
    art = Image.open(src).convert("RGB")
    bg = art.resize((6, 9), Image.BOX).resize((8, 4), Image.BOX).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(60))
    panel = cover(art, PANEL_W, PANEL_H)
    mask = feather_mask(PANEL_W, PANEL_H, 40)
    top = (H - PANEL_H) // 2
    for c in CENTERS:
        bg.paste(panel, (int(W * c - PANEL_W / 2), top), mask)
    bg.save(out, quality=93)
    print(out, bg.size)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
