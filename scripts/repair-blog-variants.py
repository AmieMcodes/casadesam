from pathlib import Path
from PIL import Image, ImageOps, ImageFile
import argparse
ImageFile.LOAD_TRUNCATED_IMAGES = False
root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("--apply", action="store_true")
args = parser.parse_args()
def read(path):
    try:
        with Image.open(path) as im:
            im.verify()
        with Image.open(path) as im:
            im.load()
            return ImageOps.exif_transpose(im).convert("RGB")
    except Exception:
        return None
for folder in sorted((root / "assets/blog").glob("*/*")):
    if not folder.is_dir() or not any((folder / n).exists() for n in ("hero.jpg","hero.webp","hero-v2.webp")):
        continue
    source = None
    for name in ("hero.jpg","hero.webp","hero-v2.webp"):
        source = read(folder / name)
        if source is not None:
            print(f"SOURCE {folder.relative_to(root)} / {name}: {source.size}")
            break
    if source is None:
        print(f"NEEDS ORIGINAL {folder.relative_to(root)}")
        continue
    for name in ("hero.jpg","hero.webp","social.jpg","social.webp"):
        target = folder / name
        if read(target) is not None:
            continue
        print(f"REGENERATE {target.relative_to(root)}")
        if args.apply:
            image = source.copy()
            if name.startswith("social"):
                image = ImageOps.pad(image, (1200,630), color=(242,238,230))
            else:
                image.thumbnail((1600,1600))
            image.save(target, quality=90)
