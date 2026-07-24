# Risk Assessor Reference Guide

## Overview

This guide covers best practices for identifying, scoring, and mitigating business and project risks.

## Risk Management Process

1. **Identify**: Brainstorm what could go wrong
2. **Assess**: Score probability and impact
3. **Prioritize**: Focus on high-score risks first
4. **Mitigate**: Plan actions to reduce probability or impact
5. **Monitor**: Review the register regularly
6. **Respond**: Execute mitigation or contingency plans when risks trigger

## Probability Scale

| Score | Meaning |
|-------|---------|
| 1 | Almost certain not to occur |
| 2 | Unlikely |
| 3 | Possible |
| 4 | Likely |
| 5 | Almost certain |

## Impact Scale

| Score | Meaning |
|-------|---------|
| 1 | Negligible |
| 2 | Minor |
| 3 | Moderate |
| 4 | Major |
| 5 | Severe/catastrophic |

## Priority Thresholds

- **High (15-25)**: Immediate action and executive visibility
- **Medium (8-14)**: Plan action and monitor closely
- **Low (1-7)**: Accept, monitor, or apply light mitigation

## Mitigation Strategies

### Avoid
Change the plan so the risk cannot occur.

### Reduce
Take actions to lower probability or impact.

### Transfer
Shift the risk to another party (e.g., insurance, contract).

### Accept
Acknowledge the risk and prepare contingency.

## Best Practices

1. **Be specific**: "Budget overrun" is less useful than "Cloud costs exceed forecast by 20%"
2. **Score honestly**: Avoid gaming scores to make the register look clean
3. **Assign owners**: Every risk needs a named owner
4. **Update regularly**: Risks change as projects progress
5. **Link mitigations to plans**: Mitigations should be actionable tasks

## Common Patterns

### Basic risk register
```python
from scripts.risk_register import RiskRegister, Risk, RiskCategory

register = RiskRegister("Project Alpha")
register.add_risk(Risk("Resource shortage", RiskCategory.RESOURCES, 3, 4, "Hire contractor backup", "PM"))
print(register.build_report().to_markdown())
```

## Troubleshooting

### Scores outside 1-5
The module clamps probability and impact to the valid range.

### Too many high risks
If most risks score high, the project may need rescoping or more planning before starting.

## Related Resources

- PMI risk management standards
- ISO 31000 risk management guidelines
- Project risk register templates
