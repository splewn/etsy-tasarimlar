"""Dress a plain white blanket in a room photo with a pattern print.

The scene has one plain white velveteen blanket and no other white objects.
We find the blanket, lay the pattern over it, bend the pattern a little along
the folds (displacement from the shading) and multiply by the blanket's own
shading so light, shadows and folds stay real.

usage: python3 blanket_photoreal.py scene.png tile.png out.jpg [repeat_frac]
  repeat_frac: one pattern repeat as a fraction of the blanket's width (~0.4 = 20" on 50")
"""
import sys
import numpy as np
import cv2
from PIL import Image

from blanket_pattern import make_pattern


def blanket_mask(img, s_max=0.2, v_min=0.5, do_grow=True):
    hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV).astype(np.float32)
    s, v = hsv[..., 1] / 255, hsv[..., 2] / 255
    cand = ((s < s_max) & (v > v_min)).astype(np.uint8)
    cand = cv2.morphologyEx(cand, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    num, lab, stats, _ = cv2.connectedComponentsWithStats(cand)
    H, W = cand.shape
    keep = np.zeros_like(cand)
    big = sorted(((stats[i, 4], i) for i in range(1, num)), reverse=True)
    if not big:
        raise SystemExit("no white blanket found")
    top = big[0][0]
    for a, i in big:
        if a > 0.004 * H * W:
            keep[lab == i] = 1
    keep = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31)))
    cs, _ = cv2.findContours(keep, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    m = np.zeros_like(keep)
    cv2.drawContours(m, cs, -1, 1, -1)
    m = refine(img, m)
    return grow(img, m) if do_grow else m


def grow(img, m, s_max=85, v_min=105):
    """Add shaded parts of the blanket (warm shadow, low-ish saturation) that touch it."""
    hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV)
    cand = ((hsv[..., 1] < s_max) & (hsv[..., 2] > v_min)).astype(np.uint8) | m
    cand = cv2.morphologyEx(cand, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
    num, lab, _, _ = cv2.connectedComponentsWithStats(cand)
    touch = set(np.unique(lab[cv2.dilate(m, np.ones((5, 5), np.uint8)) > 0])) - {0}
    g = np.isin(lab, list(touch)).astype(np.uint8)
    g = cv2.morphologyEx(g, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)))
    return g


def refine(img, core):
    """GrabCut grows the bright core into the darker shaded folds of the blanket."""
    H, W = core.shape
    gc = np.full((H, W), cv2.GC_PR_BGD, np.uint8)
    dil = cv2.dilate(core, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61)))
    gc[dil == 0] = cv2.GC_BGD
    gc[dil > 0] = cv2.GC_PR_FGD
    er = cv2.erode(core, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
    gc[er > 0] = cv2.GC_FGD
    bg, fg = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    cv2.grabCut(cv2.cvtColor(img, cv2.COLOR_RGB2BGR), gc, None, bg, fg, 4, cv2.GC_INIT_WITH_MASK)
    m = ((gc == cv2.GC_FGD) | (gc == cv2.GC_PR_FGD)).astype(np.uint8)
    # drop strongly coloured pixels that GrabCut pulled in (sofa, wood)
    hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV)
    m[hsv[..., 1] > 90] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
    num, lab, stats, _ = cv2.connectedComponentsWithStats(m)
    if num > 1:
        top = stats[1:, 4].max()
        for i in range(1, num):
            if stats[i, 4] < 0.01 * top:
                m[lab == i] = 0
    return m


def dress(img, mask, tile_path, repeat_frac=0.4, bend=26.0):
    H, W = mask.shape
    ys, xs = np.nonzero(mask)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    rep = max(60, int((x1 - x0) * repeat_frac))
    pat = np.asarray(make_pattern(tile_path, rep, W + 2 * 40, H + 2 * 40, sharpen=False)).astype(np.float32)

    lum = cv2.cvtColor(img, cv2.COLOR_RGB2LAB)[..., 0].astype(np.float32) / 255
    sm = cv2.GaussianBlur(lum, (0, 0), 9)
    gx = cv2.Sobel(sm, cv2.CV_32F, 1, 0, ksize=5)
    gy = cv2.Sobel(sm, cv2.CV_32F, 0, 1, ksize=5)
    gx /= (np.abs(gx).max() + 1e-6)
    gy /= (np.abs(gy).max() + 1e-6)
    mapx = (np.arange(W)[None, :] + 40 + gx * bend).astype(np.float32)
    mapy = (np.arange(H)[:, None] + 40 + gy * bend).astype(np.float32)
    mapx = np.broadcast_to(mapx, (H, W)).copy()
    mapy = np.broadcast_to(mapy, (H, W)).copy()
    warped = cv2.remap(pat, mapx, mapy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

    # blanket shading: luminance relative to its bright, flat parts
    ref = np.percentile(lum[mask > 0], 92)
    shade = np.clip(lum / ref, 0, 1.25) ** 1.5
    shade = shade[..., None]
    base = warped / 255.0
    lit = base * np.minimum(shade, 1.0)
    spec = np.clip(shade - 1.0, 0, None) * 0.9  # velvet sheen on the brightest folds
    lit = lit + spec * (1 - lit)
    # keep a little of the scene's own colour cast (warm light, bounce from the sofa)
    img_f = img.astype(np.float32) / 255
    cast = img_f / (np.clip(lum[..., None], 0.05, 1))
    cast = cast / np.clip(cast.mean(axis=2, keepdims=True), 1e-3, None)
    lit = lit * (0.85 + 0.15 * np.clip(cast, 0.6, 1.4))

    soft = cv2.GaussianBlur(mask.astype(np.float32), (0, 0), 1.2)[..., None]
    out = img_f * (1 - soft) + np.clip(lit, 0, 1) * soft
    return (np.clip(out, 0, 1) * 255).astype(np.uint8)


def main():
    scene, tile, out = sys.argv[1:4]
    frac = float(sys.argv[4]) if len(sys.argv) > 4 else 0.4
    img = np.asarray(Image.open(scene).convert("RGB"))
    m = blanket_mask(img, do_grow="--nogrow" not in sys.argv)
    res = dress(img, m, tile, frac)
    Image.fromarray(res).save(out, quality=92)
    print("ok", out, round(m.mean(), 3))


if __name__ == "__main__":
    main()
