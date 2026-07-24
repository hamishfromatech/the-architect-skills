---
name: Invoice Generator
description: This skill should be used when the user asks to "create an invoice", "generate an invoice", "make an invoice", "write an invoice", "create a quote", "generate a quote", "make an estimate", "create an estimate", or mentions invoicing, billing, payment terms, or quotes.
version: 1.0.0
---

# Invoice Generator Skill

Create professional invoices, quotes, and estimates with itemized line items, tax calculations, and payment terms.

## Capabilities

- Build itemized invoices from line-item data
- Calculate subtotals, taxes, discounts, and totals automatically
- Generate quotes and estimates with optional expiry dates
- Apply standard payment terms and notes
- Output clean, copy-pasteable invoice tables

## Process

1. **Identify Document Type**: Invoice, quote, or estimate
2. **Collect Header Information**: Seller, buyer, document number, dates
3. **Add Line Items**: Description, quantity, unit price, and optional discount
4. **Calculate Totals**: Subtotal, tax, discount, and final total
5. **Set Payment Terms**: Due date, payment methods, late fees
6. **Review & Format**: Ensure accuracy and professionalism

## Document Types

| Type | Purpose | Key Fields |
|------|---------|------------|
| Invoice | Request payment for goods/services | Invoice number, due date, line items, total |
| Quote | Offer fixed pricing | Quote number, expiry date, terms, total |
| Estimate | Approximate pricing | Estimate number, assumptions, projected total |

## Invoice Structure

```markdown
# INVOICE

**From**: [Seller name, address, contact]
**To**: [Buyer name, address, contact]
**Invoice Number**: [Number]
**Date**: [Date]
**Due Date**: [Date]

## Line Items

| Description | Quantity | Unit Price | Discount | Amount |
|-------------|----------|------------|----------|--------|
| [Item 1] | [Qty] | [Price] | [Discount] | [Amount] |
| [Item 2] | [Qty] | [Price] | [Discount] | [Amount] |

## Summary

| Field | Amount |
|-------|--------|
| Subtotal | [Amount] |
| Tax ([Rate]%) | [Amount] |
| Discount | [Amount] |
| **Total** | **[Amount]** |

## Payment Terms

- Payment due by [Due Date]
- Accepted methods: [Methods]
- Late fee: [Fee terms]

## Notes

[Additional notes or thank-you message]
```

## Calculation Rules

- **Line total**: `(quantity × unit_price) − discount`
- **Subtotal**: sum of all line totals
- **Tax**: `subtotal × tax_rate`
- **Total**: `subtotal + tax − discount`
- Round to 2 decimal places for currency

## Python Scripts

The `scripts/` directory contains:
- `invoice_builder.py` - Build invoices, quotes, and estimates from structured data

## Usage Examples

See `examples/` directory for:
- Invoice examples
- Quote examples
- Estimate examples

## References

See `references/` directory for:
- Invoicing best practices
- Payment term conventions
- Tax handling guidelines
