# Document Formatter Examples

## Example 1: Simple Report

```python
from scripts.word_builder import WordBuilder, DocumentConfig

config = DocumentConfig(title="Q3 Status Report", author="Project Manager")
doc = WordBuilder(config)

doc.add_heading("Q3 Status Report", level=1)
doc.add_paragraph("This report summarizes progress for the third quarter.")

doc.add_heading("Completed Work", level=2)
doc.add_bullet_list([
    "Migrated database to new provider",
    "Released v2.0 to production",
    "Completed security audit",
])

doc.add_heading("Planned Work", level=2)
doc.add_numbered_list([
    "Launch customer portal",
    "Implement analytics dashboard",
    "Begin mobile app redesign",
])

output = "q3_status_report.docx"
doc.save(output)
print(f"Saved {output}")
```

## Example 2: Business Letter Template

```python
from scripts.template_applier import apply_letter, LetterTemplate

letter = LetterTemplate(
    sender="A-Tech Consulting\n123 Innovation Drive\nTech City, TC 10001",
    date="2026-07-24",
    recipient="Sarah Chen\nProcurement Lead\nAcme Corporation\n456 Commerce Blvd",
    subject="Proposal for Consulting Services",
    body=(
        "Thank you for the opportunity to submit a proposal for consulting services. "
        "We have reviewed your requirements and believe our team is well-positioned to support your goals. "
        "Please find the attached proposal for your review. We welcome the chance to discuss this further."
    ),
    closing="Sincerely,\n\nHamish White\nManaging Director",
)

apply_letter(letter, "proposal_letter.docx")
```

## Example 3: Memo Template

```python
from scripts.template_applier import apply_memo, MemoTemplate

memo = MemoTemplate(
    to="All Team Members",
    from_="Operations",
    date="2026-07-24",
    subject="New Expense Submission Process",
    body=(
        "Effective immediately, all expense reports must be submitted through the new portal "
        "by the last business day of each month. Please contact Finance if you need access or training."
    ),
)

apply_memo(memo, "expense_memo.docx")
```

## Example 4: Report with Table

```python
from scripts.word_builder import WordBuilder, DocumentConfig

config = DocumentConfig(title="Budget Review", author="Finance")
doc = WordBuilder(config)

doc.add_heading("Budget Review", level=1)
doc.add_paragraph("Comparison of budgeted and actual spending by department.")

doc.add_table(
    ["Department", "Budget", "Actual", "Variance"],
    [
        ["Engineering", "$150,000", "$142,000", "$8,000"],
        ["Marketing", "$80,000", "$85,000", "-$5,000"],
        ["Operations", "$50,000", "$48,000", "$2,000"],
    ],
)

doc.save("budget_review.docx")
```

## Common Use Cases

### Proposal cover document
Combine headings, paragraphs, and a table of contents-like structure.

### Policy memo
Use the memo template for internal communications.

### Data report
Use tables to present structured results alongside explanatory text.

## Tips

- Use `DocumentConfig` to set title and author metadata
- Keep to built-in styles for maximum compatibility
- Combine with the Budget Estimator or Report Writer skill to generate content first
