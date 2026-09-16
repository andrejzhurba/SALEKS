from pathlib import Path

from pypdf import PdfReader


source = Path(r"D:\1440px.pdf")
target = Path("assets/extracted")
target.mkdir(parents=True, exist_ok=True)

reader = PdfReader(source)
for page_number, page in enumerate(reader.pages, start=1):
    for image_number, image in enumerate(page.images, start=1):
        suffix = Path(image.name).suffix or ".bin"
        output = target / f"page-{page_number:02d}-image-{image_number:03d}{suffix}"
        output.write_bytes(image.data)
        print(f"{output}\t{len(image.data)}")
