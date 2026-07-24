"""
Word Builder - Create and format Microsoft Word (.docx) documents.

This module provides utilities for building business documents with
headings, paragraphs, lists, tables, and styles.
"""

from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional, Any


try:
    from docx import Document
    from docx.shared import Inches, Pt
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    HAS_DOCX = True
except ImportError:
    HAS_DOCX = False


@dataclass
class DocumentConfig:
    """Configuration for a Word document."""
    title: str = ""
    author: str = ""
    subject: str = ""
    company: str = ""


@dataclass
class ParagraphSpec:
    """Specification for a paragraph."""
    text: str
    style: str = "Normal"
    bold: bool = False
    alignment: str = "left"


@dataclass
class HeadingSpec:
    """Specification for a heading."""
    text: str
    level: int = 1


@dataclass
class TableSpec:
    """Specification for a table."""
    headers: List[str]
    rows: List[List[Any]]


class WordBuilder:
    """Build Word documents from structured specifications."""

    def __init__(self, config: Optional[DocumentConfig] = None):
        """
        Initialize the Word builder.

        Args:
            config: Document metadata configuration
        """
        if not HAS_DOCX:
            raise ImportError(
                "python-docx is required. Install it with: pip install python-docx"
            )
        self.config = config or DocumentConfig()
        self.doc = Document()
        self._apply_metadata()

    def _apply_metadata(self) -> None:
        """Apply title, author, and subject metadata to the document."""
        core_props = self.doc.core_properties
        if self.config.title:
            core_props.title = self.config.title
        if self.config.author:
            core_props.author = self.config.author
        if self.config.subject:
            core_props.subject = self.config.subject
        if self.config.company:
            core_props.company = self.config.company

    def add_heading(self, text: str, level: int = 1) -> "WordBuilder":
        """
        Add a heading to the document.

        Args:
            text: Heading text
            level: Heading level (1-9)

        Returns:
            Self for chaining
        """
        self.doc.add_heading(text, level=level)
        return self

    def add_paragraph(
        self,
        text: str,
        style: str = "Normal",
        bold: bool = False,
        alignment: str = "left",
    ) -> "WordBuilder":
        """
        Add a paragraph to the document.

        Args:
            text: Paragraph text
            style: Word paragraph style
            bold: Whether to bold the text
            alignment: left, center, or right

        Returns:
            Self for chaining
        """
        para = self.doc.add_paragraph(text, style=style)
        if bold:
            para.runs[0].bold = True if para.runs else None
        if alignment == "center":
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif alignment == "right":
            para.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        return self

    def add_bullet_list(self, items: List[str]) -> "WordBuilder":
        """
        Add a bullet list.

        Args:
            items: List of bullet items

        Returns:
            Self for chaining
        """
        for item in items:
            self.doc.add_paragraph(item, style="List Bullet")
        return self

    def add_numbered_list(self, items: List[str]) -> "WordBuilder":
        """
        Add a numbered list.

        Args:
            items: List of numbered items

        Returns:
            Self for chaining
        """
        for item in items:
            self.doc.add_paragraph(item, style="List Number")
        return self

    def add_table(self, headers: List[str], rows: List[List[Any]]) -> "WordBuilder":
        """
        Add a table to the document.

        Args:
            headers: Column headers
            rows: Data rows

        Returns:
            Self for chaining
        """
        table = self.doc.add_table(rows=1, cols=len(headers))
        table.style = "Table Grid"

        hdr_cells = table.rows[0].cells
        for idx, header in enumerate(headers):
            hdr_cells[idx].text = str(header)

        for row in rows:
            cells = table.add_row().cells
            for idx, value in enumerate(row):
                cells[idx].text = str(value)

        return self

    def add_page_break(self) -> "WordBuilder":
        """
        Add a page break.

        Returns:
            Self for chaining
        """
        self.doc.add_page_break()
        return self

    def save(self, filepath: str) -> str:
        """
        Save the document to a file.

        Args:
            filepath: Output .docx file path

        Returns:
            Path to saved file
        """
        self.doc.save(filepath)
        return filepath


def create_business_letter(
    sender: str,
    recipient: str,
    subject: str,
    body: str,
    closing: str,
    output_path: str,
) -> str:
    """
    Convenience function to create a business letter.

    Args:
        sender: Sender block text
        recipient: Recipient block text
        subject: Letter subject
        body: Letter body text
        closing: Closing phrase and signature
        output_path: Output file path

    Returns:
        Path to saved file
    """
    builder = WordBuilder(DocumentConfig(title=subject))
    builder.add_paragraph(sender, alignment="left")
    builder.add_paragraph("")
    builder.add_paragraph(recipient, alignment="left")
    builder.add_paragraph("")
    builder.add_paragraph(f"Subject: {subject}", bold=True)
    builder.add_paragraph("")
    builder.add_paragraph(body)
    builder.add_paragraph("")
    builder.add_paragraph(closing)
    return builder.save(output_path)


if __name__ == "__main__":
    # Example usage
    import tempfile

    config = DocumentConfig(title="Sample Report", author="A-Tech Consulting")
    builder = WordBuilder(config)
    builder.add_heading("Quarterly Update", level=1)
    builder.add_paragraph("This report covers Q3 performance and Q4 plans.")
    builder.add_heading("Key Metrics", level=2)
    builder.add_table(
        ["Metric", "Q3", "Q4 Target"],
        [
            ["Revenue", "$1.2M", "$1.5M"],
            ["Customers", "120", "150"],
        ],
    )
    builder.add_heading("Next Steps", level=2)
    builder.add_bullet_list(["Finalize Q4 budget", "Launch marketing campaign"])

    output = tempfile.NamedTemporaryFile(delete=False, suffix=".docx").name
    builder.save(output)
    print(f"Created: {output}")
