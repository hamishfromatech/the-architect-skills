"""
Template Applier - Apply common Word document templates.

This module provides ready-to-use templates for business letters,
memos, and simple reports.
"""

from dataclasses import dataclass
from typing import List, Optional

from word_builder import WordBuilder, DocumentConfig


@dataclass
class LetterTemplate:
    """Data for a business letter template."""
    sender: str
    date: str
    recipient: str
    subject: str
    body: str
    closing: str


@dataclass
class MemoTemplate:
    """Data for a memo template."""
    to: str
    from_: str
    date: str
    subject: str
    body: str


@dataclass
class ReportTemplate:
    """Data for a simple report template."""
    title: str
    author: str
    sections: List[tuple[str, str]]  # (heading, body)


def apply_letter(template: LetterTemplate, output_path: str) -> str:
    """
    Create a business letter from a template.

    Args:
        template: LetterTemplate data
        output_path: Output file path

    Returns:
        Path to saved file
    """
    builder = WordBuilder(DocumentConfig(title=template.subject, author=template.sender))
    builder.add_paragraph(template.sender)
    builder.add_paragraph("")
    builder.add_paragraph(template.date)
    builder.add_paragraph("")
    builder.add_paragraph(template.recipient)
    builder.add_paragraph("")
    builder.add_paragraph(f"Subject: {template.subject}", bold=True)
    builder.add_paragraph("")
    builder.add_paragraph(template.body)
    builder.add_paragraph("")
    builder.add_paragraph(template.closing)
    return builder.save(output_path)


def apply_memo(template: MemoTemplate, output_path: str) -> str:
    """
    Create a memo from a template.

    Args:
        template: MemoTemplate data
        output_path: Output file path

    Returns:
        Path to saved file
    """
    builder = WordBuilder(DocumentConfig(title=f"Memo: {template.subject}", author=template.from_))
    builder.add_heading("MEMORANDUM", level=1)
    builder.add_paragraph(f"TO: {template.to}")
    builder.add_paragraph(f"FROM: {template.from_}")
    builder.add_paragraph(f"DATE: {template.date}")
    builder.add_paragraph(f"SUBJECT: {template.subject}", bold=True)
    builder.add_paragraph("")
    builder.add_paragraph(template.body)
    return builder.save(output_path)


def apply_report(template: ReportTemplate, output_path: str) -> str:
    """
    Create a simple report from a template.

    Args:
        template: ReportTemplate data
        output_path: Output file path

    Returns:
        Path to saved file
    """
    builder = WordBuilder(DocumentConfig(title=template.title, author=template.author))
    builder.add_heading(template.title, level=1)
    builder.add_paragraph(f"Author: {template.author}")
    for heading, body in template.sections:
        builder.add_heading(heading, level=2)
        builder.add_paragraph(body)
    return builder.save(output_path)


if __name__ == "__main__":
    # Example usage
    import tempfile

    memo = MemoTemplate(
        to="All Staff",
        from_="HR Department",
        date="2026-07-24",
        subject="Updated Office Hours",
        body="Starting next week, office hours will be 9:00 AM to 5:30 PM, Monday through Friday.",
    )

    output = tempfile.NamedTemporaryFile(delete=False, suffix=".docx").name
    apply_memo(memo, output)
    print(f"Created memo: {output}")
