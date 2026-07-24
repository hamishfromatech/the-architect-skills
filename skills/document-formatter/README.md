# Document Formatter

Create and format professional Microsoft Word (.docx) documents.

## Overview

The Document Formatter skill builds Word documents for business use. It supports headings, paragraphs, lists, tables, page breaks, and built-in Word styles so documents are consistent and easy to edit.

## Files

- `SKILL.md` - Skill definition and usage guidance
- `scripts/word_builder.py` - Core Word document builder
- `scripts/template_applier.py` - Common document templates
- `references/document_formatter_guide.md` - Best practices and setup
- `examples/document_formatter_examples.md` - Usage examples

## Dependencies

| Feature | Required Package | Install Command |
|---------|-----------------|-----------------|
| Word (.docx) create/format | `python-docx` | `pip install python-docx` |

```bash
pip install python-docx
```

## Runtime Behavior

`python-docx` is imported at module load time. If it is missing, `WordBuilder`
raises a clear `ImportError` with the install command when instantiated.

## Quick Start

```python
from scripts.word_builder import WordBuilder, DocumentConfig

config = DocumentConfig(title="Project Report", author="Jane Doe")
doc = WordBuilder(config)
doc.add_heading("Executive Summary", level=1)
doc.add_paragraph("This report summarizes the project status and next steps.")
doc.add_table(["Item", "Status"], [["Milestone 1", "Complete"], ["Milestone 2", "In Progress"]])
doc.save("report.docx")
```

## Trigger Phrases

- "create a Word document"
- "format a Word document"
- "create a DOCX"
- "write a business letter in Word"
