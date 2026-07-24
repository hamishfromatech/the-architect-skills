# Risk Assessor

Build risk registers, score risks, and plan mitigations.

## Overview

The Risk Assessor skill helps business users identify, evaluate, and manage risks. It produces structured risk registers with probability/impact scoring, priority rankings, and mitigation plans.

## Files

- `SKILL.md` - Skill definition and usage guidance
- `scripts/risk_register.py` - Core risk register module
- `references/risk_guide.md` - Risk management best practices
- `examples/risk_examples.md` - Usage examples

## Quick Start

```python
from scripts.risk_register import RiskRegister, Risk, RiskCategory

register = RiskRegister("Q3 Product Launch", owner="Jane Doe")
register.add_risk(Risk(
    description="Key vendor delays component delivery",
    category=RiskCategory.EXTERNAL,
    probability=4,
    impact=4,
    mitigation="Identify backup vendor and order buffer stock",
    owner="Procurement",
))

report = register.build_report()
print(report.to_markdown())
```

## Trigger Phrases

- "assess risks"
- "create a risk register"
- "risk mitigation plan"
- "project risk register"
