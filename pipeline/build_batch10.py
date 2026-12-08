"""Build print files, photo sets and videos for batch10 from generated images.

usage: python3 build_batch4.py <src_dir> [slug ...]
src files: cv-<slug>.png (canvas, 2:3), pl-<slug>.png (pillow, square), bl-<slug>.png (blanket tile)
"""
import json
import os
import subprocess
import sys
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
PY = sys.executable


def run(*a):
    r = subprocess.run(a, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"FAILED {a}\n{r.stderr[-800:]}")
    return r.stdout


def canvas(src, slug):
    im = Image.open(src).convert("RGB")
    w, h = im.size
    tw = int(h * 2 / 3)
    if w > tw:
        im = im.crop(((w - tw) // 2, 0, (w - tw) // 2 + tw, h))
    im = im.resize((3600, 5400), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
    out = f"{REPO}/designs/{slug}.jpg"
    im.save(out, quality=93)
    run(PY, f"{HERE}/mockups.py", out, slug, f"{REPO}/mockups/{slug}")
    os.makedirs(f"{REPO}/videos", exist_ok=True)
    run("bash", f"{HERE}/make_video.sh", REPO, slug)


def pillow(src, slug):
    im = Image.open(src).convert("RGB")
    im.save(f"{REPO}/designs/{slug}.png")
    run(PY, f"{HERE}/make_pillow_file.py", f"{REPO}/designs/{slug}.png", f"{REPO}/products/{slug}-pillow.jpg")
    run(PY, f"{HERE}/pillow_photo_set.py", slug, f"{REPO}/mockups/{slug}")


def blanket(src, slug):
    Image.open(src).convert("RGB").save(f"{REPO}/blankets/tiles/{slug}.png")
    run(PY, f"{HERE}/blanket_pattern.py", f"{REPO}/blankets/tiles/{slug}.png", f"{REPO}/products/{slug}-blanket.jpg", "3100")
    run(PY, f"{HERE}/blanket_photo_set.py", slug, f"{REPO}/mockups/{slug}-blanket")


def main():
    src_dir = sys.argv[1]
    want = set(sys.argv[2:])
    data = json.load(open(f"{REPO}/listings/batch10.json"))
    pre = {"canvas": "cv", "pillow": "pl", "blanket": "bl"}
    for slug, x in data.items():
        if want and slug not in want:
            continue
        src = f"{src_dir}/{pre[x['kind']]}-{slug}.png"
        if not os.path.exists(src):
            print("missing", src)
            continue
        {"canvas": canvas, "pillow": pillow, "blanket": blanket}[x["kind"]](src, slug)
        print("built", x["kind"], slug)


if __name__ == "__main__":
    main()
