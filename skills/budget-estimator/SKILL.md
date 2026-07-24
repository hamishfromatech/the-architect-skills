---
name: Budget Estimator
description: This skill should be used when the user asks to "create a budget", "make a budget", "build a budget", "estimate costs", "calculate costs", "calculate ROI", "return on investment", "build a financial forecast", "forecast costs", or mentions budgeting, cost estimation, spending plan, or financial projection.
version: 1.0.0
---

# Budget Estimator Skill

Create budgets, cost estimates, simple financial forecasts, and ROI calculations for business planning.

## Capabilities

- Build category-based budgets with line items
- Calculate totals, subtotals, tax, and contingency
- Estimate costs for projects, events, or operational spending
- Compute simple ROI and payback period
- Compare budgeted vs actual spending

## Process

1. **Define Purpose**: Budget type (project, operational, event, etc.)
2. **List Categories**: Group related expenses (e.g., labor, materials, software)
3. **Add Line Items**: Description, estimated cost, quantity, notes
4. **Apply Contingency**: Add a buffer for uncertainty
5. **Calculate Totals**: Sum line items, tax, and contingency
6. **Compute ROI**: Compare expected benefits to costs
7. **Review & Format**: Ensure completeness and clarity

## Budget Types

| Type | Purpose | Typical Categories |
|------|---------|--------------------|
| Project Budget | One-time initiative | Labor, materials, tools, overhead |
| Operational Budget | Ongoing expenses | Salaries, software, rent, utilities |
| Event Budget | Conference or meeting | Venue, catering, travel, marketing |
| Capital Budget | Asset purchases | Equipment, licenses, implementation |

## Budget Structure

```markdown
# Budget: [Name]

**Type**: [Type]
**Period**: [Period]
**Prepared By**: [Name]
**Date**: [Date]

## Line Items

| Category | Description | Quantity | Unit Cost | Amount |
|----------|-------------|----------|-----------|--------|
| [Category] | [Description] | [Qty] | [Cost] | [Amount] |

## Summary

| Field | Amount |
|-------|--------|
| Subtotal | [Amount] |
| Tax ([Rate]%) | [Amount] |
| Contingency ([Rate]%) | [Amount] |
| **Total Budget** | **[Amount]** |

## ROI Summary

**Expected Benefit**: [Amount]
**Total Cost**: [Amount]
**Net Benefit**: [Amount]
**ROI**: [X%]
**Payback Period**: [Period]

## Notes

[Assumptions, exclusions, and risks]
```

## Calculation Rules

- **Line amount**: `quantity × unit_cost`
- **Subtotal**: sum of line amounts
- **Tax**: `subtotal × tax_rate`
- **Contingency**: `(subtotal + tax) × contingency_rate`
- **Total**: `subtotal + tax + contingency`
- **ROI**: `(expected_benefit − total_cost) / total_cost × 100`
- **Payback period**: `total_cost / periodic_benefit`

## Python Scripts

The `scripts/` directory contains:
- `budget_builder.py` - Build budgets, estimates, and ROI summaries

## Usage Examples

See `examples/` directory for:
- Project budget examples
- Operational budget examples
- ROI calculation examples

## References

See `references/` directory for:
- Budgeting best practices
- Cost estimation methods
- ROI guidelines
