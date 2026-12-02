from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
from PIL import Image, ImageFile
import sys

ImageFile.LOAD_TRUNCATED_IMAGES = False
root = Path(__file__).resolve().parents[1]
errors = []
warnings = []
files = set()
folders = set()

class Parser(HTMLParser):
    def __init__(self, page):
        super().__init__()
        self.page = page
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        candidates = []
        if tag == "img":
            candidates.append(a.get("src", ""))
        if tag in ("img", "source"):
            candidates.extend(x.strip().split()[0] for x in a.get("srcset", "").split(",") if x.strip())
        if tag == "meta" and a.get("property") in ("og:image", "og:image:secure_url"):
            candidates.append(a.get("content", ""))
        for value in candidates:
            u = urlsplit(value)
            if u.netloc and u.netloc not in ("casadesam.org", "www.casadesam.org"):
                continue
            p = unquote(u.path)
            if "assets/blog/" not in p:
                continue
            target = (root / p.lstrip("/") if p.startswith("/") else self.page.parent / p).resolve()
            files.add(target)
            if target.name in ("hero.jpg", "hero.webp", "social.jpg", "social.webp"):
                folders.add(target.parent)

for page in [root / "blog.html", *sorted((root / "blog").glob("*.html"))]:
    if page.name.startswith('_'):
        continue
    parser = Parser(page)
    parser.feed(page.read_text(encoding="utf-8-sig"))

for folder in folders:
    for name in ("hero.jpg", "hero.webp", "social.jpg", "social.webp"):
        files.add(folder / name)

for path in sorted(files):
    label = str(path.relative_to(root))
    try:
        with Image.open(path) as im:
            im.verify()
        with Image.open(path) as im:
            im.load()
            expected_format = {"jpg":"JPEG", "jpeg":"JPEG", "webp":"WEBP", "png":"PNG"}.get(path.suffix.lower().lstrip("."))
            if expected_format and im.format != expected_format:
                errors.append(f"{label}: wrong format {im.format}")
            expected_size = (1600, 900) if path.stem == "hero" else (1200, 630) if path.stem == "social" else None
            if expected_size and im.size != expected_size:
                warnings.append(f"{label}: dimensions {im.size}, expected {expected_size}")
    except Exception as exc:
        errors.append(f"{label}: {exc}")

print(f"Checked {len(files)} image paths across {len(folders)} article folders.")
for warning in warnings:
    print(f"WARNING: {warning}")
for error in errors:
    print(error)
print(f"{len(errors)} problems found.")
sys.exit(bool(errors))
