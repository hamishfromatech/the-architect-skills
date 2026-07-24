# Invoice Builder Reference Guide

## Overview

This guide covers best practices for creating invoices, quotes, and estimates using the Invoice Builder.

## Document Types

### Invoice
- Sent after goods/services are delivered
- Requests payment by a specific due date
- Must include seller and buyer details, line items, totals, and payment terms

### Quote
- Provides fixed pricing before a sale
- Often includes an expiry date
- Becomes binding if accepted by the buyer

### Estimate
- Provides approximate pricing
- Useful when exact costs are not yet known
- Should clearly state assumptions

## Best Practices

1. **Use clear descriptions**: Each line item should describe exactly what was provided
2. **Be consistent with currency**: Use the same currency symbol and two-decimal formatting
3. **Set reasonable due dates**: Common terms are 15 or 30 days
4. **State payment methods**: Bank transfer, credit card, check, etc.
5. **Include late fees if applicable**: Clearly state any late-payment penalties
6. **Keep invoice numbers sequential**: This simplifies tracking and auditing

## Tax Handling

- Pass `tax_rate` as a decimal (e.g., `0.10` for 10%)
- The builder calculates tax on the subtotal after line-item discounts
- It does not apply tax to the document-level discount

## Common Patterns

### Simple Invoice
```python
from scripts.invoice_builder import create_invoice, LineItem

invoice = create_invoice(
    seller="My Company",
    buyer="Client Inc.",
    invoice_number="INV-001",
    line_items=[LineItem("Service", 1, 500.00)],
    tax_rate=0.10,
)
print(invoice.to_markdown())
```

### Quote with Expiry
```python
from scripts.invoice_builder import InvoiceBuilder, InvoiceConfig, InvoiceType, LineItem

config = InvoiceConfig(
    invoice_type=InvoiceType.QUOTE,
    seller="My Company",
    buyer="Client Inc.",
    invoice_number="Q-001",
    due_date="2026-08-24",
    payment_terms="Quote valid for 30 days.",
)
doc = InvoiceBuilder(config).add_line_item(LineItem("Project", 1, 5000.00)).build()
print(doc.to_markdown())
```

## Troubleshooting

### Negative totals
Ensure discounts do not exceed the subtotal plus tax.

### Missing due date
Pass a `due_date` string or use `create_invoice()` with `due_days` to auto-calculate it.

## Related Resources

- Accounting standards for your jurisdiction
- Your company's invoice numbering convention
- Payment processor documentation
