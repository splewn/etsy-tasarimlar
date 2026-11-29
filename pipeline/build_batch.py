"""Bir listing partisi için mockupları ve açıklamaları üretir.

python3 build_batch.py listings/<batch>.json <design_dir> <repo_dir>
- <repo_dir>/designs/<slug>.<ext>      : baskı dosyası (3600x5400)
- <repo_dir>/mockups/<slug>/*.jpg      : 8 listing fotoğrafı (ilk fotoğraf = büyük boy salon mockup)
- <repo_dir>/listings/<batch>.json     : açıklama eklenmiş listing verisi
"""
import json, os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def description(x):
    return f"""{x['hook']} Printed on a ready to hang stretched canvas, this piece adds warmth and personality to any room.

{x['uses']}

AVAILABLE SIZES
- 8x10 in (20x25 cm)
- 12x16 in (30x41 cm)
- 16x20 in (41x51 cm)
- 18x24 in (46x61 cm)
- 24x36 in (61x91 cm)
Please check the size guide photo to see how each size compares in a real room. The room photos show larger sizes for display.

CANVAS DETAILS
- Matte canvas, 1.25 in (3.2 cm) deep gallery wrap
- Stretched on a solid pine frame, image wraps around the edges
- Hanging hardware included, ready to hang
- Fade resistant inks

PRODUCTION AND SHIPPING
- Made to order just for you
- Production time is usually 2 to 5 business days
- FREE shipping to the US, Canada, UK, EU, Norway, Switzerland and Australia
- Printed in the US or Europe, close to you, for faster delivery

PLEASE NOTE
- This artwork was created with the help of AI tools and finished by our shop.
- Colors may look slightly different depending on your screen.
- Frame and room decor in the photos are not included.

Thank you for visiting our shop!"""


def main():
    batch, design_dir, repo = sys.argv[1:4]
    data = json.load(open(batch))
    os.makedirs(os.path.join(repo, "designs"), exist_ok=True)
    for x in data:
        src = os.path.join(design_dir, x["file"])
        ext = os.path.splitext(x["file"])[1]
        dst = os.path.join(repo, "designs", x["slug"] + ext)
        shutil.copyfile(src, dst)
        x["design_path"] = f"designs/{x['slug']}{ext}"
        out = os.path.join(repo, "mockups", x["slug"])
        res = subprocess.run([sys.executable, os.path.join(HERE, "mockups.py"), src, x["slug"], out,
                              "--anchor", x.get("anchor", "center")], capture_output=True, text=True, check=True)
        x["mockups"] = [os.path.relpath(p, repo) for p in res.stdout.split()]
        x["description"] = description(x)
        print(x["slug"], len(x["mockups"]), "mockup")
    os.makedirs(os.path.join(repo, "listings"), exist_ok=True)
    json.dump(data, open(os.path.join(repo, "listings", os.path.basename(batch)), "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
