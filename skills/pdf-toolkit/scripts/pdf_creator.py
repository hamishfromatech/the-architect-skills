"""
PDF Creator - Create simple PDFs from text content.

This module provides utilities for generating basic PDF documents
from headings, paragraphs, and lists.
"""

from dataclasses import dataclass, field
from typing import List


try:
    from fpdf import FPDF
    from fpdf.enums import XPos, YPos
    HAS_FPDF = True
except ImportError:
    HAS_FPDF = False


@dataclass
class PDFSection:
    """A section in a simple PDF."""
    title: str = ""
    paragraphs: List[str] = field(default_factory=list)
    bullets: List[str] = field(default_factory=list)


@dataclass
class PDFDocument:
    """Configuration for a simple PDF document."""
    title: str
    author: str = ""
    sections: List[PDFSection] = field(default_factory=list)


class SimplePDFCreator:
    """Create simple PDFs from structured text."""

    def __init__(self, document: PDFDocument):
        """
        Initialize the PDF creator.

        Args:
            document: PDFDocument configuration
        """
        if not HAS_FPDF:
            raise ImportError("fpdf2 is required. Install it with: pip install fpdf2")
        self.document = document
        self.pdf = FPDF()
        self.pdf.set_auto_page_break(auto=True, margin=15)

    def build(self) -> FPDF:
        """
        Build the PDF document.

        Returns:
            FPDF object ready to save
        """
        self.pdf.add_page()
        self.pdf.set_font("Helvetica", "B", 16)
        self.pdf.cell(0, 10, self.document.title, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        if self.document.author:
            self.pdf.set_font("Helvetica", size=10)
            self.pdf.cell(0, 10, f"Author: {self.document.author}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        self.pdf.ln(5)

        for section in self.document.sections:
            if section.title:
                self.pdf.set_font("Helvetica", "B", 13)
                self.pdf.cell(0, 10, section.title, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

            self.pdf.set_font("Helvetica", size=11)
            for paragraph in section.paragraphs:
                self.pdf.multi_cell(0, 7, paragraph)
                self.pdf.ln(2)

            for bullet in section.bullets:
                self.pdf.multi_cell(self.pdf.w - 20, 7, f"- {bullet}")

            self.pdf.ln(3)

        return self.pdf

    def save(self, filepath: str) -> str:
        """
        Save the PDF to a file.

        Args:
            filepath: Output file path

        Returns:
            Path to saved file
        """
        self.build()
        self.pdf.output(filepath)
        return filepath


def create_pdf_from_text(
    title: str,
    text: str,
    output_path: str,
    author: str = "",
) -> str:
    """
    Create a simple PDF from plain text.

    Args:
        title: Document title
        text: Body text
        output_path: Output file path
        author: Optional author name

    Returns:
        Path to saved file
    """
    doc = PDFDocument(
        title=title,
        author=author,
        sections=[PDFSection(paragraphs=text.split("\n\n"))],
    )
    creator = SimplePDFCreator(doc)
    return creator.save(output_path)


if __name__ == "__main__":
    # Example usage
    import tempfile

    doc = PDFDocument(
        title="Sample Document",
        author="A-Tech Consulting",
        sections=[
            PDFSection(
                title="Overview",
                paragraphs=[
                    "This is a sample PDF created from structured text.",
                    "It supports headings, paragraphs, and bullet lists.",
                ],
                bullets=["Simple formatting", "No external word processor needed"],
            ),
            PDFSection(
                title="Next Steps",
                bullets=["Review the document", "Share with stakeholders"],
            ),
        ],
    )

    output = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf").name
    creator = SimplePDFCreator(doc)
    creator.save(output)
    print(f"Created: {output}")
