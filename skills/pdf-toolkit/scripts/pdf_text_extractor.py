"""
PDF Text Extractor - Extract text from PDF pages.

This module provides utilities for reading text content from PDF
documents for search, summarization, or processing.
"""

from dataclasses import dataclass
from typing import List


try:
    from pypdf import PdfReader
    HAS_PYPDF = True
except ImportError:
    HAS_PYPDF = False


@dataclass
class PageText:
    """Text extracted from a single PDF page."""
    page_number: int
    text: str


@dataclass
class ExtractResult:
    """Result of a text extraction operation."""
    source: str
    pages: List[PageText]
    full_text: str


def extract_text_from_pdf(input_path: str) -> ExtractResult:
    """
    Extract text from all pages of a PDF.

    Args:
        input_path: Source PDF file path

    Returns:
        ExtractResult with per-page and full text
    """
    if not HAS_PYPDF:
        raise ImportError("pypdf is required. Install it with: pip install pypdf")

    reader = PdfReader(input_path)
    pages: List[PageText] = []

    for idx, page in enumerate(reader.pages, 1):
        text = page.extract_text() or ""
        pages.append(PageText(page_number=idx, text=text))

    full_text = "\n\n".join(p.text for p in pages)
    return ExtractResult(source=input_path, pages=pages, full_text=full_text)


def extract_text_from_pages(input_path: str, page_numbers: List[int]) -> str:
    """
    Extract text from specific 1-based page numbers.

    Args:
        input_path: Source PDF file path
        page_numbers: List of 1-based page numbers

    Returns:
        Combined extracted text
    """
    result = extract_text_from_pdf(input_path)
    selected = [p.text for p in result.pages if p.page_number in page_numbers]
    return "\n\n".join(selected)


if __name__ == "__main__":
    # Example usage
    import tempfile

    try:
        from fpdf import FPDF
    except ImportError:
        print("fpdf2 not installed; skipping extraction example")
        raise SystemExit

    pdf_path = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf").name
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)
    pdf.multi_cell(0, 10, "This is the first page of a sample PDF.\nIt contains text for extraction.")
    pdf.add_page()
    pdf.multi_cell(0, 10, "This is the second page with more content.")
    pdf.output(pdf_path)

    result = extract_text_from_pdf(pdf_path)
    print(f"Extracted {len(result.pages)} pages from {result.source}")
    print(result.full_text)
