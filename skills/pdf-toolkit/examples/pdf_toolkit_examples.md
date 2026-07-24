# PDF Toolkit Examples

## Example 1: Merge PDFs

```python
from scripts.pdf_merger import merge_pdfs

result = merge_pdfs(
    ["executive_summary.pdf", "financials.pdf", "appendix.pdf"],
    "full_report.pdf",
)
print(f"Created {result.output_path} with {result.page_count} pages")
```

## Example 2: Split PDF by Range

```python
from scripts.pdf_splitter import split_pdf

result = split_pdf("full_report.pdf", "chapter1.pdf", "1-5")
print(f"Created {result.output_path} with pages {result.pages}")
```

## Example 3: Extract Text from PDF

```python
from scripts.pdf_text_extractor import extract_text_from_pdf

result = extract_text_from_pdf("contract.pdf")
print(result.full_text)

# Extract only specific pages
from scripts.pdf_text_extractor import extract_text_from_pages
text = extract_text_from_pages("contract.pdf", [1, 2])
print(text)
```

## Example 4: Create a Simple PDF

```python
from scripts.pdf_creator import SimplePDFCreator, PDFDocument, PDFSection

doc = PDFDocument(
    title="Project Summary",
    author="Project Manager",
    sections=[
        PDFSection(
            title="Status",
            paragraphs=["The project is on track for delivery by the end of Q3."],
            bullets=["Design complete", "Development 80% complete", "Testing in progress"],
        ),
        PDFSection(
            title="Risks",
            bullets=["Vendor delivery may slip by one week", "QA resource constrained"],
        ),
    ],
)

creator = SimplePDFCreator(doc)
creator.save("project_summary.pdf")
```

## Common Use Cases

### Combine meeting attachments
Merge multiple PDF attachments into a single document for distribution.

### Extract invoices
Use text extraction to pull invoice numbers and totals from PDF invoices for processing.

### Generate receipts
Use `create_pdf_from_text` or `SimplePDFCreator` to generate simple PDF receipts.

## Tips

- Always verify merged PDF page order before sending
- Use `"all"` in `split_pdf` to create a copy of the entire PDF
- Extracted text may need cleanup; pair with the Data Cleaner skill if needed
