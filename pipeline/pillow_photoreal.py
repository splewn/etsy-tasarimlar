"""Put a pillow print onto a plain white pillow in a real-looking room photo.

The scene photo has plain white pillows. For each one we find its outline,
warp the print face onto it and keep the scene's own folds, shadows and
light by multiplying with the white pillow's shading.

usage: python3 pillow_photoreal.py scene.png print.jpg out.jpg [n_pillows] [canvas_art canvas_box]
"""
import sys
import numpy as np
import cv2
from PIL import Image


CLIP_Y = None  # optional: nothing of a pillow below this row (sunlit seats)


def white_masks(img, n=1):
    hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV).astype(np.float32)
    s, v = hsv[..., 1] / 255, hsv[..., 2] / 255
    # pillows: bright and nearly colourless; shaded sides stay low in saturation
    cand = ((s < 0.16) & (v > 0.62)).astype(np.uint8)
    if CLIP_Y:
        cand[CLIP_Y:] = 0
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))
    cand = cv2.morphologyEx(cand, cv2.MORPH_OPEN, k)
    cand = cv2.morphologyEx(cand, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25)))
    num, lab, stats, _ = cv2.connectedComponentsWithStats(cand)
    H, W = cand.shape
    comps = []
    for i in range(1, num):
        x, y, w, h, a = stats[i]
        if a < 0.01 * H * W:
            continue
        if x <= 2 or y <= 2 or x + w >= W - 2:  # touches the frame edge: wall or window
            continue
        fill = a / (w * h)
        if fill < 0.55 or not (0.6 < w / h < 1.6):
            continue
        comps.append((a, i))
    comps.sort(reverse=True)
    masks = []
    for _, i in comps[:n]:
        m = (lab == i).astype(np.uint8)
        cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        m = np.zeros_like(m)
        cv2.drawContours(m, cs, -1, 1, -1)  # fill holes
        masks.append(m)
    masks = [refine(img, m) for m in masks]
    masks.sort(key=lambda m: np.argwhere(m)[:, 1].mean())
    return masks


def refine(img, core):
    """Grow the bright core to the whole pillow (shaded sides too) with GrabCut."""
    H, W = core.shape
    ys, xs = np.nonzero(core)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    px, py = int((x1 - x0) * 0.22), int((y1 - y0) * 0.22)
    gc = np.full((H, W), cv2.GC_BGD, np.uint8)
    gc[max(0, y0 - py):min(H, y1 + py), max(0, x0 - px):min(W, x1 + px)] = cv2.GC_PR_BGD
    gc[core > 0] = cv2.GC_PR_FGD
    gc[cv2.erode(core, np.ones((15, 15), np.uint8)) > 0] = cv2.GC_FGD
    bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    cv2.grabCut(cv2.cvtColor(img, cv2.COLOR_RGB2BGR), gc, None, bgd, fgd, 6, cv2.GC_INIT_WITH_MASK)
    m = ((gc == cv2.GC_FGD) | (gc == cv2.GC_PR_FGD)).astype(np.uint8)
    if CLIP_Y:
        m[CLIP_Y:] = 0
    # the pillow can only be a little bigger than its bright core
    ex, ey = int((x1 - x0) * 0.10), int((y1 - y0) * 0.07)
    box = np.zeros_like(m)
    box[max(0, y0 - ey):y1 + ey, max(0, x0 - ex):x1 + ex] = 1
    m &= box
    # same fabric colour as the core (any brightness): drops sofa seats that GrabCut grabs
    lab = cv2.cvtColor(img, cv2.COLOR_RGB2LAB).astype(np.float32)
    a0, b0 = np.median(lab[core > 0][:, 1]), np.median(lab[core > 0][:, 2])
    same = (np.abs(lab[..., 1] - a0) < 9) & (np.abs(lab[..., 2] - b0) < 13)
    m &= same.astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17)))
    # never go lower than the bright core's own bottom edge (sunlit seats look like fabric)
    rows = np.arange(H)[:, None]
    has = core.any(0)
    bottom = np.where(has, H - 1 - np.argmax(core[::-1], 0), -1)
    bottom = np.maximum.accumulate(np.maximum(bottom, 0))  # fill gaps left->right
    bottom = np.maximum(bottom, np.maximum.accumulate(np.where(has, bottom, 0)[::-1])[::-1])
    m[rows > (bottom + int((y1 - y0) * 0.02))[None, :]] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    num, lab, stats, _ = cv2.connectedComponentsWithStats(m)
    i = 1 + int(np.argmax(stats[1:, 4]))
    m = (lab == i).astype(np.uint8)
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    m = np.zeros_like(m)
    cv2.drawContours(m, cs, -1, 1, -1)
    return m


def quad_of(mask):
    pts = np.argwhere(mask)[:, ::-1].astype(np.float32)  # x, y
    sm, df = pts.sum(1), pts[:, 0] - pts[:, 1]
    tl, br = pts[sm.argmin()], pts[sm.argmax()]
    tr, bl = pts[df.argmax()], pts[df.argmin()]
    return np.array([tl, tr, br, bl], np.float32)


def apply(img, mask, face, grow=0.04):
    H, W = mask.shape
    q = quad_of(mask)
    c = q.mean(0)
    q = c + (q - c) * (1 + grow)  # print covers the corners fully
    f = np.asarray(face.convert("RGB")).astype(np.float32) / 255
    fh, fw = f.shape[:2]
    src = np.array([[0, 0], [fw, 0], [fw, fh], [0, fh]], np.float32)
    M = cv2.getPerspectiveTransform(src, q)
    warped = cv2.warpPerspective(f, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT)

    sc = img.astype(np.float32) / 255
    lum = sc @ np.array([0.299, 0.587, 0.114], np.float32)
    ref = np.percentile(lum[mask > 0], 92)
    shade = np.clip(lum / ref, 0, 1.25)[..., None]
    tint = sc / np.maximum(lum[..., None], 1e-3)  # colour of the light on the white fabric
    tint = 0.75 + 0.25 * tint
    # fine fabric grain from the scene itself
    grain = lum - cv2.GaussianBlur(lum, (0, 0), 2.0)
    out = warped * np.minimum(shade, 1.0) * tint
    out += np.clip(shade - 1.0, 0, None) * 0.6  # keep small specular highlights
    out += grain[..., None] * 0.8

    r = max(2, int(round(W / 600)))  # cover the white rim GrabCut leaves at the seam
    grown = cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)))
    soft = cv2.GaussianBlur(grown.astype(np.float32), (0, 0), 0.9 + r * 0.3)[..., None]
    res = sc * (1 - soft) + np.clip(out, 0, 1) * soft
    return (np.clip(res, 0, 1) * 255).astype(np.uint8)


def face_from_print(path):
    im = Image.open(path).convert("RGB")
    w, h = im.size
    return im.crop((0, 0, h, h)) if w >= 2 * h - 10 else im


def main():
    scene, prn, out = sys.argv[1:4]
    n = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    global CLIP_Y
    CLIP_Y = int(sys.argv[5]) if len(sys.argv) > 5 else None
    img = np.asarray(Image.open(scene).convert("RGB"))
    face = face_from_print(prn)
    masks = white_masks(img, n)
    if len(masks) < n:
        raise SystemExit(f"found {len(masks)} white pillows, expected {n}")
    for m in masks:
        img = apply(img, m, face)
    Image.fromarray(img).save(out, quality=93)
    print("ok", out, [int(m.sum()) for m in masks])


if __name__ == "__main__":
    main()


def add_canvas(img, art, cx, top, h, ratio=(16, 20)):
    """Hang a stretched canvas on the wall, lit by the wall's own light."""
    w = int(h * ratio[0] / ratio[1])
    W, H = art.size
    t = ratio[0] / ratio[1]
    art = art.crop(((W - int(H * t)) // 2, 0, (W + int(H * t)) // 2, H)) if W / H > t else \
        art.crop((0, (H - int(W / t)) // 2, W, (H + int(W / t)) // 2))
    a = np.asarray(art.resize((w, h), Image.LANCZOS)).astype(np.float32) / 255
    x0, y0 = int(cx - w / 2), int(top)
    sc = img.astype(np.float32) / 255
    # drop shadow (light from the left, so shadow falls right and down)
    sh = np.zeros(sc.shape[:2], np.float32)
    sh[y0 + 8:y0 + h + 14, x0 + 10:x0 + w + 14] = 1
    sh = cv2.GaussianBlur(sh, (0, 0), 9) * 0.38
    sc *= (1 - sh[..., None])
    lum = sc @ np.array([0.299, 0.587, 0.114], np.float32)
    patch = lum[y0:y0 + h, x0:x0 + w]
    light = cv2.GaussianBlur(patch, (0, 0), 6) / np.median(patch)
    light = 1 + (np.clip(light, 0.7, 1.4) - 1) * 0.55
    a = np.clip(a * light[..., None], 0, 1)
    # canvas weave + slightly darker wrapped edge on the right/bottom
    a[:, -3:] *= 0.82
    a[-3:, :] *= 0.86
    sc[y0:y0 + h, x0:x0 + w] = a
    return (np.clip(sc, 0, 1) * 255).astype(np.uint8)
