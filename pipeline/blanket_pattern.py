"""Build a full-size blanket print file from a square pattern tile.

The tile is assumed to have motifs kept away from its edges (plain margin), so it
repeats without broken motifs. Edges are softened against the median background
colour to hide any slight tone drift, then the tile is laid out as a half-drop
repeat (every other column shifted by half a tile) to break up the grid.

usage: python3 blanket_pattern.py tile.png out.jpg [repeat_px] [W] [H]
"""
import sys
import numpy as np
from PIL import Image, ImageFilter

W, H = 9300, 12300


def soften_edges(tile: Image.Image, band_frac=0.035) -> Image.Image:
    a = np.asarray(tile).astype(np.float32)
    h, w, _ = a.shape
    band = max(4, int(min(h, w) * band_frac))
    edge = np.concatenate([a[:band].reshape(-1, 3), a[-band:].reshape(-1, 3),
                           a[:, :band].reshape(-1, 3), a[:, -band:].reshape(-1, 3)])
    bg = np.median(edge, axis=0)
    yy = np.arange(h)[:, None]
    xx = np.arange(w)[None, :]
    d = np.minimum(np.minimum(yy, h - 1 - yy), np.minimum(xx, w - 1 - xx)).astype(np.float32)
    wgt = np.clip(d / band, 0, 1)[..., None]  # 0 at edge -> 1 inside band
    # only pull towards bg where pixel is already background-like (avoid fading motifs)
    dist = np.linalg.norm(a - bg, axis=2, keepdims=True)
    bgish = np.clip(1 - (dist - 18) / 30, 0, 1)
    mix = 1 - (1 - wgt) * bgish
    out = a * mix + bg * (1 - mix)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)), tuple(int(x) for x in bg)


def crop_to_content(tile: Image.Image, pad_frac=0.012) -> Image.Image:
    """Trim the plain margin so the gap between repeats matches inner spacing."""
    a = np.asarray(tile).astype(np.float32)
    h, w, _ = a.shape
    b = max(4, int(min(h, w) * 0.02))
    edge = np.concatenate([a[:b].reshape(-1, 3), a[-b:].reshape(-1, 3),
                           a[:, :b].reshape(-1, 3), a[:, -b:].reshape(-1, 3)])
    bg = np.median(edge, axis=0)
    mask = np.linalg.norm(a - bg, axis=2) > 40
    rows = np.where(mask.mean(axis=1) > 0.004)[0]
    cols = np.where(mask.mean(axis=0) > 0.004)[0]
    if not len(rows) or not len(cols):
        return tile
    pad = int(min(h, w) * pad_frac)
    y0, y1 = max(0, rows[0] - pad), min(h, rows[-1] + pad)
    x0, x1 = max(0, cols[0] - pad), min(w, cols[-1] + pad)
    s = max(y1 - y0, x1 - x0)  # keep square
    cy, cx = (y0 + y1) // 2, (x0 + x1) // 2
    y0, x0 = max(0, cy - s // 2), max(0, cx - s // 2)
    y0, x0 = min(y0, h - s) if s <= h else 0, min(x0, w - s) if s <= w else 0
    return tile.crop((x0, y0, x0 + min(s, w), y0 + min(s, h)))


def build(tile_path, out_path, repeat=2325, w=W, h=H):
    canvas = make_pattern(tile_path, repeat, w, h)
    canvas.save(out_path, "JPEG", quality=90, optimize=True, dpi=(150, 150))
    return canvas


def make_pattern(tile_path, repeat, w, h, sharpen=True):
    tile = Image.open(tile_path).convert("RGB")
    tile = crop_to_content(tile)
    tile, bg = soften_edges(tile)
    tile = tile.resize((repeat, repeat), Image.LANCZOS)
    if sharpen:
        tile = tile.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
    canvas = Image.new("RGB", (w, h), bg)
    cols = w // repeat + 2
    rows = h // repeat + 3
    for c in range(-1, cols):
        x = c * repeat
        off = (repeat // 2) if c % 2 else 0
        for r in range(-1, rows):
            canvas.paste(tile, (x, r * repeat - off))
    return canvas


if __name__ == "__main__":
    args = sys.argv[1:]
    rep = int(args[2]) if len(args) > 2 else 2325
    build(args[0], args[1], rep)
    print("ok", args[1])
