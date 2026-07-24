"""
PDF Merger - Combine multiple PDF files into one.

This module provides utilities for merging PDF documents in a
dependency-aware and simple interface.
"""

from dataclasses import dataclass
from pathlib import Path
from typing import List


try:
    from pypdf import PdfReader, PdfWriter
    HAS_PYPDF = True
except ImportError:
    HAS_PYPDF = False


@dataclass
class MergeResult:
    """Result of a merge operation."""
    output_path: str
    page_count: int
    source_count: int


def merge_pdfs(input_paths: List[str], output_path: str) -> MergeResult:
    """
    Merge multiple PDF files into a single PDF.

    Args:
        input_paths: List of PDF file paths to merge
        output_path: Output PDF file path

    Returns:
        MergeResult with output path and page count
    """
    if not HAS_PYPDF:
        raise ImportError("pypdf is required. Install it with: pip install pypdf")

    writer = PdfWriter()
    total_pages = 0

    for path in input_paths:
        reader = PdfReader(path)
        for page in reader.pages:
            writer.add_page(page)
            total_pages += 1

    with open(output_path, "wb") as output_file:
        writer.write(output_file)

    return MergeResult(
        output_path=output_path,
        page_count=total_pages,
        source_count=len(input_paths),
    )


if __name__ == "__main__":
    # Example usage
    import tempfile

    try:
        from fpdf import FPDF
    except ImportError:
        print("fpdf2 not installed; skipping merge example")
        raise SystemExit

    def make_pdf(text: str) -> str:
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Helvetica", size=12)
        pdf.cell(0, 10, text)
        path = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf").name
        pdf.output(path)
        return path

    pdf1 = make_pdf("Document 1")
    pdf2 = make_pdf("Document 2")

    output = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf").name
    result = merge_pdfs([pdf1, pdf2], output)
    print(f"Merged {result.source_count} PDFs into {result.output_path} ({result.page_count} pages)")
