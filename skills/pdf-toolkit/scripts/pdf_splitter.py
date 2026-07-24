"""
PDF Splitter - Split PDF files by page ranges.

This module provides utilities for extracting pages or ranges from a
PDF into one or more new PDFs.
"""

from dataclasses import dataclass
from pathlib import Path
from typing import List, Tuple


try:
    from pypdf import PdfReader, PdfWriter
    HAS_PYPDF = True
except ImportError:
    HAS_PYPDF = False


@dataclass
class SplitResult:
    """Result of a split operation."""
    output_path: str
    pages: List[int]


def _parse_range(range_str: str, total_pages: int) -> List[int]:
    """
    Parse a page range string into a list of 0-based page indices.

    Args:
        range_str: Range string like "1-3,5" or "all"
        total_pages: Total number of pages in the PDF

    Returns:
        List of 0-based page indices
    """
    if range_str.lower() == "all":
        return list(range(total_pages))

    pages: List[int] = []
    for part in range_str.split(","):
        part = part.strip()
        if "-" in part:
            start, end = part.split("-", 1)
            start = int(start.strip()) - 1
            end = int(end.strip()) - 1
            pages.extend(range(start, end + 1))
        else:
            pages.append(int(part) - 1)

    # Validate and deduplicate
    valid = sorted({p for p in pages if 0 <= p < total_pages})
    return valid


def split_pdf(input_path: str, output_path: str, range_str: str) -> SplitResult:
    """
    Split a PDF by page range and save to a new file.

    Args:
        input_path: Source PDF file path
        output_path: Output PDF file path
        range_str: Page range string (e.g., "1-3,5" or "all")

    Returns:
        SplitResult with output path and extracted pages
    """
    if not HAS_PYPDF:
        raise ImportError("pypdf is required. Install it with: pip install pypdf")

    reader = PdfReader(input_path)
    writer = PdfWriter()
    page_indices = _parse_range(range_str, len(reader.pages))

    for idx in page_indices:
        writer.add_page(reader.pages[idx])

    with open(output_path, "wb") as output_file:
        writer.write(output_file)

    return SplitResult(output_path=output_path, pages=[i + 1 for i in page_indices])


def split_pdf_by_ranges(
    input_path: str,
    ranges: List[Tuple[str, str]],
    output_prefix: str,
) -> List[SplitResult]:
    """
    Split a PDF into multiple files based on a list of (range, suffix) pairs.

    Args:
        input_path: Source PDF file path
        ranges: List of (range_str, suffix) tuples
        output_prefix: Prefix for output file names

    Returns:
        List of SplitResult objects
    """
    results = []
    for range_str, suffix in ranges:
        output_path = f"{output_prefix}_{suffix}.pdf"
        result = split_pdf(input_path, output_path, range_str)
        results.append(result)
    return results


if __name__ == "__main__":
    # Example usage
    import tempfile

    try:
        from fpdf import FPDF
    except ImportError:
        print("fpdf2 not installed; skipping split example")
        raise SystemExit

    pdf_path = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf").name
    pdf = FPDF()
    for i in range(1, 6):
        pdf.add_page()
        pdf.set_font("Helvetica", size=12)
        pdf.cell(0, 10, f"Page {i}")
    pdf.output(pdf_path)

    output = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf").name
    result = split_pdf(pdf_path, output, "1-2,4")
    print(f"Created {result.output_path} with pages {result.pages}")
