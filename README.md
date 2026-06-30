I'll write it as a standard GitHub `README.md`.

# PDF to PowerPoint Converter

A simple Python script that converts every page of a PDF into a PowerPoint (`.pptx`) presentation.

Each PDF page is rendered as a high-quality PNG image and inserted as a full-slide image, preserving the original appearance of the document.

## Features

* Convert any PDF into a PowerPoint presentation
* One PDF page becomes one PowerPoint slide
* Preserves the original page layout and formatting
* Automatically saves the `.pptx` file in the same directory as the source PDF
* Adjustable rendering quality

## Requirements

* Python 3.8+
* PyMuPDF
* python-pptx

Install the required libraries:

```bash
pip install pymupdf python-pptx
```

## Usage

Run the script from the command line and provide the path to your PDF file:

```bash
python pdf_to_ppt.py "path/to/document.pdf"
```

### Example

```bash
python pdf_to_ppt.py report.pdf
```

The output will be created alongside the original PDF:

```
report.pdf
report.pptx
```

## How It Works

1. Opens the PDF using **PyMuPDF**.
2. Reads the dimensions of the first page.
3. Creates a PowerPoint presentation with matching slide dimensions.
4. Renders each PDF page as a high-resolution PNG image.
5. Inserts each image as a full-slide picture.
6. Saves the presentation as a `.pptx` file.

## Image Quality

The rendering quality is controlled by this line:

```python
mat = fitz.Matrix(7, 7)
```

Increasing the values (for example `10, 10`) produces higher-quality slides but increases file size and conversion time.

Lower values create smaller PowerPoint files but reduce image quality.