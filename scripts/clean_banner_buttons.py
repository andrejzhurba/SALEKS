from pathlib import Path

from PIL import Image


items = (
    ("salecks-banner.jpg", "salecks-banner-clean.jpg", (168, 368, 456, 462)),
    ("demi-banner.jpg", "demi-banner-clean.jpg", (934, 358, 1218, 450)),
    ("classic-banner.jpg", "classic-banner-clean.jpg", (218, 320, 502, 414)),
    ("private-label-banner.jpg", "private-label-banner-clean.jpg", (944, 392, 1226, 486)),
)

assets = Path("assets")

for source_name, target_name, (left, top, right, bottom) in items:
    with Image.open(assets / source_name).convert("RGB") as image:
        pixels = image.load()
        upper = top - 1
        lower = bottom
        span = lower - upper
        for x in range(left, right):
            start = pixels[x, upper]
            end = pixels[x, lower]
            for y in range(top, bottom):
                amount = (y - upper) / span
                pixels[x, y] = tuple(
                    round(start[channel] * (1 - amount) + end[channel] * amount)
                    for channel in range(3)
                )
        image.save(assets / target_name, quality=95, subsampling=0)
