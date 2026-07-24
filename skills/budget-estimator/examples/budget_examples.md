# Budget Estimator Examples

## Example 1: Project Budget

```python
from scripts.budget_builder import create_budget, BudgetLine

budget = create_budget(
    name="Office Relocation",
    lines=[
        BudgetLine(category="Moving", description="Movers", quantity=1, unit_cost=3500.00),
        BudgetLine(category="Furniture", description="Desks and chairs", quantity=10, unit_cost=400.00),
        BudgetLine(category="IT", description="Network setup", quantity=1, unit_cost=1200.00),
    ],
    budget_type="project",
    contingency_rate=0.10,
    tax_rate=0.10,
)

print(budget.to_markdown())
```

**Output** (summary section):

```markdown
## Summary

| Field | Amount |
|-------|--------|
| Subtotal | 8700.00 |
| Tax | 870.00 |
| Contingency | 957.00 |
| **Total Budget** | **10527.00** |
```

## Example 2: Budget with ROI

```python
from scripts.budget_builder import create_budget, BudgetLine

budget = create_budget(
    name="CRM Implementation",
    lines=[
        BudgetLine(category="Software", description="CRM license", quantity=12, unit_cost=200.00),
        BudgetLine(category="Labor", description="Implementation", quantity=60, unit_cost=120.00),
        BudgetLine(category="Training", description="Team training", quantity=1, unit_cost=3000.00),
    ],
    budget_type="capital",
    contingency_rate=0.15,
    expected_benefit=25000.00,
    periodic_benefit=5000.00,
)

print(budget.to_markdown())
```

**Output** (ROI section):

```markdown
## ROI Summary

**Expected Benefit**: 25000.00
**Total Cost**: 13578.00
**Net Benefit**: 11422.00
**ROI**: 84.12%
**Payback Period**: 2.72 periods
```

## Example 3: Operational Budget

```python
from scripts.budget_builder import BudgetBuilder, BudgetConfig, BudgetLine

config = BudgetConfig(
    name="Q4 Operations",
    budget_type="operational",
    period="Q4 2026",
)

builder = BudgetBuilder(config)
builder.add_line(BudgetLine(category="Software", description="SaaS subscriptions", quantity=1, unit_cost=2400.00))
builder.add_line(BudgetLine(category="Office", description="Rent", quantity=3, unit_cost=3000.00))
builder.add_line(BudgetLine(category="Marketing", description="Ads", quantity=1, unit_cost=5000.00))

budget = builder.build()
print(budget.to_markdown())
```

## Common Use Cases

### Project proposal
Build a detailed project budget to attach to a proposal or business case.

### Annual planning
Create operational budgets for each department or cost center.

### Investment decision
Use ROI to compare multiple project options.

## Tips

- Use consistent categories across budgets for easier rollup reporting
- Keep notes on each line item to explain assumptions
- Revisit contingency rates based on project uncertainty
- Pair with the Project Planner skill for complete project planning
