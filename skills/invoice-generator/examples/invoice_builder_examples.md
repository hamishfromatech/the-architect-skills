# Invoice Builder Examples

## Example 1: Basic Invoice

```python
from scripts.invoice_builder import create_invoice, LineItem

invoice = create_invoice(
    seller="A-Tech Consulting",
    buyer="Northwind Traders",
    invoice_number="INV-2026-101",
    line_items=[
        LineItem(description="Project planning", quantity=5, unit_price=200.00),
        LineItem(description="Development hours", quantity=20, unit_price=150.00),
    ],
    tax_rate=0.10,
    due_days=30,
)

print(invoice.to_markdown())
```

**Output**:

```markdown
# INVOICE

**From**: A-Tech Consulting
**To**: Northwind Traders
**Document Number**: INV-2026-101
**Issue Date**: 2026-07-24
**Due Date**: 2026-08-23

## Line Items

| Description | Quantity | Unit Price | Discount | Amount |
|-------------|----------|------------|----------|--------|
| Project planning | 5 | 200.00 | 0.00 | 1000.00 |
| Development hours | 20 | 150.00 | 0.00 | 3000.00 |

## Summary

| Field | Amount |
|-------|--------|
| Subtotal | 4000.00 |
| Tax | 400.00 |
| **Total** | **4400.00** |

## Payment Terms

- Payment due within 30 days.

## Notes

Thank you for your business.
```

## Example 2: Quote with Discount

```python
from scripts.invoice_builder import InvoiceBuilder, InvoiceConfig, InvoiceType, LineItem

config = InvoiceConfig(
    invoice_type=InvoiceType.QUOTE,
    seller="A-Tech Consulting",
    buyer="Fabrikam Industries",
    invoice_number="Q-2026-042",
    due_date="2026-08-24",
    discount=250.00,
    payment_terms="Quote valid for 30 days. 50% deposit required.",
)

doc = (
    InvoiceBuilder(config)
    .add_line_item(LineItem("Website design", 1, 3000.00))
    .add_line_item(LineItem("Copywriting", 10, 100.00))
    .build()
)

print(doc.to_markdown())
```

## Example 3: Estimate

```python
from scripts.invoice_builder import InvoiceBuilder, InvoiceConfig, InvoiceType, LineItem

config = InvoiceConfig(
    invoice_type=InvoiceType.ESTIMATE,
    seller="A-Tech Consulting",
    buyer="Contoso Ltd",
    invoice_number="EST-2026-007",
    payment_terms="Estimate subject to final requirements.",
    notes="Assumptions: 3 rounds of revisions, standard integrations only.",
)

doc = (
    InvoiceBuilder(config)
    .add_line_item(LineItem("Discovery phase", 1, 2000.00))
    .add_line_item(LineItem("Implementation", 1, 8000.00))
    .build()
)

print(doc.to_markdown())
```

## Common Use Cases

### Freelance invoice
Track billable hours by adding one line item per task or day.

### Product invoice
Add each product with quantity and unit price; use discounts for bulk pricing.

### Recurring invoice
Reuse the same template and update the invoice number and issue date each period.

## Tips

- Use unique invoice numbers for accounting tracking
- Include tax registration numbers in seller/buyer details if required
- Save generated Markdown to a file for record-keeping
