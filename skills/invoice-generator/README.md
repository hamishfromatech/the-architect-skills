# Invoice Generator

Create professional invoices, quotes, and estimates with automatic calculations.

## Overview

The Invoice Generator skill turns business billing information into structured, formatted documents. It handles line items, taxes, discounts, totals, and payment terms, and supports three document types: invoices, quotes, and estimates.

## Files

- `SKILL.md` - Skill definition and usage guidance
- `scripts/invoice_builder.py` - Core invoice builder module
- `references/invoice_builder_guide.md` - Invoicing best practices
- `examples/invoice_builder_examples.md` - Usage examples

## Quick Start

```python
from scripts.invoice_builder import InvoiceBuilder, LineItem, InvoiceType

builder = InvoiceBuilder(
    invoice_type=InvoiceType.INVOICE,
    seller="Acme Consulting",
    buyer="Globex Corporation",
    invoice_number="INV-001",
)
builder.add_line_item(LineItem(
    description="Strategy session",
    quantity=10,
    unit_price=150.00
))
invoice = builder.build()
print(invoice.to_markdown())
```

## Trigger Phrases

- "create an invoice"
- "generate a quote"
- "make an estimate"
