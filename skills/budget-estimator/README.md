# Budget Estimator

Create budgets, cost estimates, and simple ROI calculations.

## Overview

The Budget Estimator skill helps business users plan spending by building category-based budgets, calculating totals and contingency, and computing return on investment.

## Files

- `SKILL.md` - Skill definition and usage guidance
- `scripts/budget_builder.py` - Core budget builder module
- `references/budget_guide.md` - Budgeting best practices
- `examples/budget_examples.md` - Usage examples

## Quick Start

```python
from scripts.budget_builder import BudgetBuilder, BudgetLine, BudgetConfig

config = BudgetConfig(
    name="Q3 Marketing Campaign",
    budget_type="project",
    contingency_rate=0.10,
)

builder = BudgetBuilder(config)
builder.add_line(BudgetLine(category="Advertising", description="Social ads", quantity=1, unit_cost=5000.00))
builder.add_line(BudgetLine(category="Content", description="Video production", quantity=2, unit_cost=1500.00))

budget = builder.build()
print(budget.to_markdown())
```

## Trigger Phrases

- "create a budget"
- "estimate costs"
- "calculate ROI"
- "build a financial forecast"
