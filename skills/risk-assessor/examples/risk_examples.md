# Risk Assessor Examples

## Example 1: Basic Risk Register

```python
from scripts.risk_register import RiskRegister, Risk, RiskCategory

register = RiskRegister("Website Redesign", owner="Jane Doe")

register.add_risk(Risk(
    description="Designer unavailable mid-project",
    category=RiskCategory.RESOURCES,
    probability=3,
    impact=4,
    mitigation="Contract backup designer and document design system",
    owner="Design Lead",
))

register.add_risk(Risk(
    description="Third-party API changes break integration",
    category=RiskCategory.EXTERNAL,
    probability=2,
    impact=5,
    mitigation="Review API changelog weekly and maintain abstraction layer",
    owner="Tech Lead",
))

register.add_risk(Risk(
    description="Stakeholder feedback delays approval",
    category=RiskCategory.SCHEDULE,
    probability=4,
    impact=3,
    mitigation="Schedule review checkpoints early and confirm sign-off criteria",
    owner="Project Manager",
))

report = register.build_report()
print(report.to_markdown())
```

**Output** (summary section):

```markdown
## Summary

| Priority | Count |
|----------|-------|
| High | 1 |
| Medium | 2 |
| Low | 0 |

## Top Risks

1. **Third-party API changes break integration** — Score: 10
   - Mitigation: Review API changelog weekly and maintain abstraction layer
2. **Stakeholder feedback delays approval** — Score: 12
   - Mitigation: Schedule review checkpoints early and confirm sign-off criteria
3. **Designer unavailable mid-project** — Score: 12
   - Mitigation: Contract backup designer and document design system
```

## Example 2: Risk with Suggested Mitigation

```python
from scripts.risk_register import Risk, RiskCategory, suggest_mitigation

risk = Risk(
    description="Budget overrun due to scope creep",
    category=RiskCategory.BUDGET,
    probability=4,
    impact=4,
)

print(f"Risk: {risk.description}")
print(f"Score: {risk.score()} ({risk.priority().value})")
print(f"Suggested mitigation: {suggest_mitigation(risk.description, risk.category)}")
```

## Example 3: Heat Map

The `to_markdown()` output includes an ASCII heat map:

```
Impact
5 |   |   |   | H | H
4 |   |   | M | H | H
3 |   | M | M | H | H
2 | L | M | M |   |  
1 | L | L | M |   |  
    1     2     3     4     5  Probability
```

This helps visualize concentration of risk and identify clusters that need attention.

## Common Use Cases

### Project kickoff
Create a risk register at the start of a project and review it in each status meeting.

### Proposal or business case
Attach a risk register to show that risks have been considered.

### Operational review
Identify operational risks such as tool outages, staffing gaps, or compliance changes.

## Tips

- Involve the team in risk identification to catch blind spots
- Keep risk descriptions short and specific
- Re-score risks after major project changes
- Pair with the Project Planner skill for integrated planning
