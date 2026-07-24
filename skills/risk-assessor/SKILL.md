---
name: Risk Assessor
description: This skill should be used when the user asks to "assess risks", "create a risk register", "identify risks", "risk assessment", "risk mitigation plan", "evaluate risks", "project risk register", "risk matrix", or mentions risk management, risk analysis, or risk mitigation.
version: 1.0.0
---

# Risk Assessor Skill

Identify, score, and plan mitigations for business and project risks.

## Capabilities

- Build structured risk registers
- Score risks by probability and impact
- Generate risk priority rankings
- Suggest mitigation strategies
- Produce heat-map-style risk matrices

## Process

1. **Identify Risks**: List potential risks to the project or business
2. **Describe Risks**: State cause, effect, and context
3. **Assess Probability**: Likelihood of occurrence (1-5 scale)
4. **Assess Impact**: Severity if the risk occurs (1-5 scale)
5. **Calculate Risk Score**: `probability × impact`
6. **Set Priority**: High, medium, or low based on score
7. **Define Mitigation**: Actions to reduce probability or impact
8. **Assign Owner**: Person responsible for monitoring and response
9. **Review Regularly**: Update risks as conditions change

## Risk Scoring Scale

### Probability
| Score | Level | Description |
|-------|-------|-------------|
| 1 | Very Low | Almost certain not to occur |
| 2 | Low | Unlikely to occur |
| 3 | Medium | Possible |
| 4 | High | Likely to occur |
| 5 | Very High | Almost certain to occur |

### Impact
| Score | Level | Description |
|-------|-------|-------------|
| 1 | Very Low | Negligible effect |
| 2 | Low | Minor effect |
| 3 | Medium | Moderate effect |
| 4 | High | Major effect |
| 5 | Very High | Severe or catastrophic effect |

## Risk Priority

| Score Range | Priority | Response Urgency |
|-------------|----------|------------------|
| 15-25 | High | Immediate action required |
| 8-14 | Medium | Plan action soon |
| 1-7 | Low | Monitor and accept or mitigate lightly |

## Risk Register Structure

```markdown
# Risk Register: [Project/Area]

**Date**: [Date]
**Owner**: [Owner]

## Risks

| ID | Risk | Probability | Impact | Score | Priority | Mitigation | Owner |
|----|------|-------------|--------|-------|----------|------------|-------|
| 1 | [Risk description] | [1-5] | [1-5] | [Score] | [Priority] | [Mitigation] | [Owner] |

## Summary

| Priority | Count |
|----------|-------|
| High | [Count] |
| Medium | [Count] |
| Low | [Count] |

## Top Risks

1. **[Risk]** — Score: [Score]
   - Mitigation: [Action]

## Heat Map

```
Impact
5 | [  ] [  ] [  ] [H] [H]
4 | [  ] [  ] [M] [H] [H]
3 | [  ] [M] [M] [H] [H]
2 | [L] [M] [M] [  ] [  ]
1 | [L] [L] [M] [  ] [  ]
     1    2    3    4    5  Probability
```
```

## Risk Categories

| Category | Examples |
|----------|----------|
| Schedule | Delays, resource availability, dependencies |
| Budget | Cost overruns, funding changes, scope creep |
| Scope | Unclear requirements, change requests, gold plating |
| Quality | Defects, testing gaps, technical debt |
| Resources | Staff turnover, skill gaps, competing priorities |
| External | Vendor issues, regulatory changes, market shifts |
| Operational | Process failures, tool outages, communication gaps |

## Python Scripts

The `scripts/` directory contains:
- `risk_register.py` - Build, score, and summarize risk registers

## Usage Examples

See `examples/` directory for:
- Risk register examples
- Risk matrix examples
- Mitigation planning examples

## References

See `references/` directory for:
- Risk management best practices
- Risk assessment frameworks
- Mitigation strategy guides
