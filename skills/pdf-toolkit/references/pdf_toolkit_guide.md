# PDF Toolkit Reference Guide

## Overview

This guide covers best practices for merging, splitting, extracting text, and creating PDF documents.

## Dependencies

Install the required packages:

```bash
pip install pypdf fpdf2
```

- `pypdf` is used for merge, split, and text extraction operations.
- `fpdf2` is used for creating new PDFs from text.

### Runtime dependency handling
The scripts import optional dependencies at module load time:

- `pdf_merger.py`, `pdf_splitter.py`, and `pdf_text_extractor.py` set `HAS_PYPDF`.
- `pdf_creator.py` sets `HAS_FPDF`.

If a required package is missing, the operation raises a clear `ImportError`,
for example:

```
ImportError: pypdf is required. Install it with: pip install pypdf
```

## Operations

### Merge
Combine multiple PDFs into one. Order matters; files are appended in the order provided.

### Split
Extract a subset of pages by range string, e.g., `"1-3,5"` extracts pages 1, 2, 3, and 5.

### Extract text
Pull text from each page. Quality depends on how the PDF was created; scanned documents may not contain extractable text.

### Create
Build simple PDFs from headings, paragraphs, and bullets. Suitable for reports, receipts, and summaries.

## Best Practices

1. **Preserve originals**: Always work on copies, never overwrite source PDFs
2. **Validate page ranges**: Check total pages before splitting
3. **Check text extraction quality**: Extracted text may differ from visual layout
4. **Set metadata**: Add title and author when creating PDFs
5. **Avoid sensitive data**: Be cautious when extracting or sharing PDF content

## Common Patterns

### Merge two reports
```python
from scripts.pdf_merger import merge_pdfs

merge_pdfs(["part1.pdf", "part2.pdf"], "combined.pdf")
```

### Extract first page
```python
from scripts.pdf_splitter import split_pdf

split_pdf("document.pdf", "first_page.pdf", "1")
```

### Extract text
```python
from scripts.pdf_text_extractor import extract_text_from_pdf

result = extract_text_from_pdf("report.pdf")
print(result.full_text)
```

## Troubleshooting

### ImportError
Install `pypdf` and `fpdf2` with pip.

### No text extracted
The PDF may contain scanned images. OCR is not supported by this toolkit.

### Font warnings with fpdf2
The SimplePDFCreator uses Helvetica, which is built into fpdf2 by default.

## Related Resources

- pypdf documentation
- fpdf2 documentation
- Document Formatter skill for Word documents
