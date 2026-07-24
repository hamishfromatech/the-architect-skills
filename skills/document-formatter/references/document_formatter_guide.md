# Document Formatter Reference Guide

## Overview

This guide covers best practices for creating and formatting Microsoft Word (.docx) documents with the Document Formatter skill.

## Dependencies

Install `python-docx`:

```bash
pip install python-docx
```

### Runtime dependency handling
The scripts import `python-docx` at module load time and set a `HAS_DOCX` flag.
If the package is not installed, `WordBuilder` raises:

```
ImportError: python-docx is required. Install it with: pip install python-docx
```

## Document Elements

### Headings
Use built-in heading styles (`Heading 1`, `Heading 2`, etc.) for document structure. This also enables automatic outlines in Word.

### Paragraphs
Use paragraph styles for consistent spacing. The default `Normal` style is appropriate for body text.

### Lists
Use `List Bullet` and `List Number` styles for bulleted and numbered lists. This ensures proper indentation and numbering.

### Tables
Tables use the `Table Grid` style by default. Keep tables simple; use them for structured comparisons or data.

### Page Breaks
Insert page breaks between major sections when the document will be printed or shared as a formal report.

## Best Practices

1. **Use styles, not direct formatting**: Apply Word styles for maintainability
2. **Keep templates simple**: Avoid overly complex layouts
3. **Set metadata**: Title, author, and subject help with document management
4. **Preview before sharing**: Open the generated .docx to verify formatting
5. **Save intermediate versions**: Use unique filenames when iterating

## Common Patterns

### Business letter
```python
from scripts.template_applier import apply_letter, LetterTemplate

letter = LetterTemplate(
    sender="A-Tech Consulting\n123 Main St",
    date="2026-07-24",
    recipient="Jane Doe\nAcme Corp",
    subject="Proposal Follow-Up",
    body="Thank you for the opportunity...",
    closing="Sincerely,\nHamish",
)
apply_letter(letter, "letter.docx")
```

### Memo
```python
from scripts.template_applier import apply_memo, MemoTemplate

memo = MemoTemplate(
    to="All Staff",
    from_="HR",
    date="2026-07-24",
    subject="Office Hours Update",
    body="Starting next week...",
)
apply_memo(memo, "memo.docx")
```

## Troubleshooting

### ImportError
Install `python-docx` with pip.

### Styles not applied
Ensure the style name matches a built-in Word style exactly.

## Related Resources

- python-docx documentation
- Microsoft Word style guidelines
- Document Generator skill for Markdown/HTML documents
