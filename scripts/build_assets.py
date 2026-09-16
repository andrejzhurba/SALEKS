from pathlib import Path

from PIL import Image


source = Image.open("tmp/pdfs/layout.png").convert("RGB")
target = Path("assets")
target.mkdir(exist_ok=True)

crops = {
    "hero.jpg": (0, 131, 1440, 1200),
    "about-visual.jpg": (165, 1560, 665, 2340),
    "about-desktop.jpg": (0, 1540, 1440, 2340),
    "factory-photo.jpg": (230, 1770, 645, 1992),
    "employee-photo.jpg": (235, 2037, 642, 2318),
    "salecks-banner.jpg": (0, 3280, 1440, 3890),
    "demi-banner.jpg": (0, 4070, 1440, 4590),
    "classic-banner.jpg": (0, 4860, 1440, 5390),
    "private-label-banner.jpg": (0, 5590, 1440, 6190),
    "production.jpg": (175, 6600, 660, 7240),
    "certificates.jpg": (145, 7870, 1285, 8500),
    "contact-person.jpg": (900, 8625, 1325, 9060),
}

for name, box in crops.items():
    image = source.crop(box)
    image.save(target / name, quality=92, optimize=True)
    print(name, image.size)

certificate_box = (170, 8160, 1270, 8310)
certificates = source.crop(certificate_box)
certificates.save(target / "certificates.jpg", quality=94, optimize=True)
