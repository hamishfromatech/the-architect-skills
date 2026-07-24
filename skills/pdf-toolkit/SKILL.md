---
name: PDF Toolkit
description: This skill should be used when the user asks to "merge PDFs", "split a PDF", "extract text from PDF", "create a PDF", "combine PDF files", "read PDF contents", "extract pages from PDF", "rotate PDF", "reorder PDF pages", or mentions PDF manipulation, PDF merging, PDF splitting, or PDF text extraction.
version: 1.0.0
---

# PDF Toolkit Skill

Merge, split, extract text, and create PDF documents for business document workflows.

## Capabilities

- Merge multiple PDFs into one document
- Split PDFs by page ranges
- Extract text from PDF pages
- Create simple PDFs from text or Markdown-like content
- Rotate or reorder pages

## Process

1. **Identify Operation**: Merge, split, extract, or create
2. **Select Input Files**: One or more PDFs
3. **Configure Options**: Page ranges, output order, metadata
4. **Execute Operation**: Run the appropriate PDF utility
5. **Verify Output**: Confirm the resulting PDF or text

## Operations

| Operation | Use Case | Input | Output |
|-----------|----------|-------|--------|
| Merge | Combine reports or attachments | Multiple PDFs | Single PDF |
| Split | Separate chapters or sections | Single PDF | Multiple PDFs |
| Extract text | Search or summarize contents | Single PDF | Text string |
| Create | Build simple PDFs | Text and metadata | Single PDF |
| Rotate | Fix page orientation | Single PDF | Single PDF |

## Python Scripts

The `scripts/` directory contains:
- `pdf_merger.py` - Merge PDFs
- `pdf_splitter.py` - Split PDFs by page ranges
- `pdf_text_extractor.py` - Extract text from PDF pages
- `pdf_creator.py` - Create simple PDFs from text

## Usage Examples

See `examples/` directory for:
- Merge and split examples
- Text extraction examples
- PDF creation examples

## Dependencies

- `pypdf` is required for merge, split, and text extraction (`pip install pypdf`).
- `fpdf2` is required for creating new PDFs (`pip install fpdf2`).
- Optional packages are imported at module load time with `HAS_PYPDF` and `HAS_FPDF` flags.
- Missing packages produce a clear `ImportError` naming the required package and install command.

## References

See `references/` directory for:
- PDF handling best practices
- pypdf and fpdf2 setup guide
- PDF security and metadata tips
