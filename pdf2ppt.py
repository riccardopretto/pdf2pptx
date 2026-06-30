import fitz  # PyMuPDF
from pptx import Presentation
import io
import os
import argparse

QUALITY = 7 #increase this values for higher quality -> 7 is already really good

parser = argparse.ArgumentParser(description="Convert PDF pages to pptx slides.")
parser.add_argument(
    "pdf_path",
    help="Path to the PDF file"
)
args = parser.parse_args()

pdf_path = args.pdf_path

#save file in the same folder as the pdf
pdf_dir = os.path.dirname(os.path.abspath(pdf_path))
pdf_name = os.path.splitext(os.path.basename(pdf_path))[0]
pptx_path = os.path.join(pdf_dir, f"{pdf_name}.pptx")

doc = fitz.open(pdf_path)

page = doc[0]
pdf_width = page.rect.width
pdf_height = page.rect.height

prs = Presentation()

scale = 914400 / 72 #something about scaling
prs.slide_width = int(pdf_width * scale)
prs.slide_height = int(pdf_height * scale)

blank_layout = prs.slide_layouts[6]

for page in doc:
    mat = fitz.Matrix(QUALITY, QUALITY)
    pix = page.get_pixmap(matrix=mat)

    img_stream = io.BytesIO(pix.tobytes("png"))

    slide = prs.slides.add_slide(blank_layout)

    slide.shapes.add_picture(
        img_stream,
        0,
        0,
        width=prs.slide_width,
        height=prs.slide_height
    )

prs.save(pptx_path)

print("Saved:", pptx_path)