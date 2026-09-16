from pathlib import Path

from PIL import Image


source = Path("assets/certificates-source.png")
output_dir = source.parent

crops = (
    ("certificate-plma.jpg", (23, 23, 349, 275)),
    ("certificate-ifs.jpg", (411, 23, 587, 275)),
    ("certificate-fda.jpg", (649, 23, 964, 275)),
    ("certificate-halal.jpg", (1026, 23, 1209, 275)),
)

with Image.open(source) as image:
    for filename, box in crops:
        image.crop(box).convert("RGB").save(output_dir / filename, quality=95, subsampling=0)
