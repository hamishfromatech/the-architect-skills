# PDF Toolkit

Merge, split, extract text, and create PDF documents.

## Overview

The PDF Toolkit skill handles common PDF operations needed in business workflows. It can combine documents, extract pages and text, and generate simple PDFs from structured text.

## Files

- `SKILL.md` - Skill definition and usage guidance
- `scripts/pdf_merger.py` - Merge multiple PDFs
- `scripts/pdf_splitter.py` - Split PDFs by ranges
- `scripts/pdf_text_extractor.py` - Extract text from PDFs
- `scripts/pdf_creator.py` - Create simple PDFs
- `references/pdf_toolkit_guide.md` - Best practices and setup
- `examples/pdf_toolkit_examples.md` - Usage examples

## Dependencies

| Operation | Required Package | Install Command |
|-----------|-----------------|-----------------|
| Merge, split, extract text | `pypdf` | `pip install pypdf` |
| Create new PDFs | `fpdf2` | `pip install fpdf2` |

Install all optional dependencies at once:

```bash
pip install pypdf fpdf2
```

- `pypdf` is used for reading, merging, splitting, and rotating PDFs.
- `fpdf2` is used for creating new PDFs from text.

## Runtime Behavior

Scripts import optional dependencies at module load time and set `HAS_PYPDF` and
`HAS_FPDF` flags. If a required package is missing for the requested operation,
the function raises a clear `ImportError` with the install command.

## Quick Start

```python
from scripts.pdf_merger import merge_pdfs

merge_pdfs(["report.pdf", "appendix.pdf"], "combined.pdf")
```

## Trigger Phrases

- "merge PDFs"
- "split a PDF"
- "extract text from PDF"
- "create a PDF"
