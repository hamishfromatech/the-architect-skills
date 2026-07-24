# Budget Estimator Reference Guide

## Overview

This guide covers best practices for building budgets, estimates, and ROI calculations.

## Budget Types

### Project Budget
Used for one-time initiatives. Include labor, materials, tools, overhead, and a contingency buffer.

### Operational Budget
Used for ongoing expenses. Categories often include salaries, software subscriptions, rent, utilities, and maintenance.

### Event Budget
Used for conferences, workshops, or team events. Include venue, catering, travel, marketing, and materials.

### Capital Budget
Used for asset purchases. Include equipment, licenses, implementation, and training.

## Cost Estimation Methods

### Bottom-Up
Estimate each line item individually and sum the totals. Most accurate but time-consuming.

### Top-Down
Start with an overall target and allocate across categories. Faster but less precise.

### Analogous
Use historical data from similar projects as a baseline.

## Contingency

Add a contingency buffer to cover uncertainty:
- Low uncertainty: 5-10%
- Medium uncertainty: 10-20%
- High uncertainty: 20-30%

## ROI Calculation

Formula:
```
ROI = (Expected Benefit − Total Cost) / Total Cost × 100
```

Net benefit is the dollar value after subtracting costs.

### Payback Period
```
Payback Period = Total Cost / Periodic Benefit
```

Useful for comparing projects with different time horizons.

## Best Practices

1. **Be specific**: Vague line items make budgets hard to defend
2. **Document assumptions**: Note what is included and excluded
3. **Use ranges when uncertain**: Provide optimistic, likely, and pessimistic estimates
4. **Review with stakeholders**: Ensure categories align with organizational standards
5. **Track actuals**: Compare budgeted vs actual spending to improve future estimates

## Common Patterns

### Project budget with ROI
```python
from scripts.budget_builder import create_budget, BudgetLine

budget = create_budget(
    name="Automation Project",
    lines=[
        BudgetLine("Labor", "Setup", 40, 100),
        BudgetLine("Software", "License", 1, 2000),
    ],
    contingency_rate=0.15,
    expected_benefit=12000,
)
print(budget.to_markdown())
```

## Troubleshooting

### Negative ROI
If ROI is negative, the project costs more than it returns. Consider reducing scope, finding efficiencies, or delaying.

### Missing categories
Review the budget against a checklist of typical costs for the budget type.

## Related Resources

- Company finance guidelines
- Project accounting standards
- Capital budgeting references
