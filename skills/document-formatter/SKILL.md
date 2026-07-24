---
name: Document Formatter
description: This skill should be used when the user asks to "create a Word document", "make a Word doc", "format a Word document", "create a DOCX", "write a business letter in Word", "create a contract in Word", "generate a memo in Word", or mentions Microsoft Word, .docx files, Word formatting, or document formatting.
version: 1.0.0
---

# Document Formatter Skill

Create and format professional Microsoft Word (.docx) documents for business use.

## Capabilities

- Create Word documents from structured content
- Add headings, paragraphs, lists, and tables
- Apply consistent styles and formatting
- Insert page breaks and document metadata
- Build business letters, memos, and reports in DOCX format

## Dependencies

- `python-docx` is required for DOCX creation (`pip install python-docx`).
- It is imported at module load time; missing packages produce a clear `ImportError`.
- `template_applier.py` inherits the guard through `word_builder.py`.

## Process

1. **Define Document Purpose**: Letter, memo, report, contract section
2. **Set Metadata**: Title, author, company
3. **Add Structure**: Headings, paragraphs, lists, tables
4. **Apply Styles**: Use built-in Word styles for consistency
5. **Insert Content**: Text, tables, page breaks
6. **Save & Review**: Export to .docx and verify formatting

## Document Elements

| Element | Use Case | Method |
|---------|----------|--------|
| Heading | Section titles | Built-in heading styles |
| Paragraph | Body text | Normal style with alignment |
| Bullet list | Related items | Bullet list style |
| Numbered list | Sequential steps | Numbered list style |
| Table | Structured data | Add table with rows and columns |
| Page break | New section | Insert page break |

## Document Types

| Type | Common Sections |
|------|-----------------|
| Business Letter | Sender, date, recipient, body, closing |
| Memo | To, from, date, subject, body |
| Report | Title, headings, paragraphs, tables |
| Contract | Parties, terms, signatures |

## Python Scripts

The `scripts/` directory contains:
- `word_builder.py` - Build and format Word documents
- `template_applier.py` - Apply common document templates

## Usage Examples

See `examples/` directory for:
- Business letter examples
- Memo examples
- Report examples

## References

See `references/` directory for:
- Word formatting best practices
- python-docx setup guide
- Style and template conventions
