# CRM Assistant Reference Guide

## Overview

This guide covers best practices for managing contacts, relationships, and follow-ups using the CRM Assistant.

## Relationship Statuses

Use one of the following statuses consistently:

- **New**: Early-stage contact; focus on qualification
- **Active**: Ongoing engagement; maintain momentum
- **At Risk**: Declining interest, issues, or missed expectations
- **Dormant**: No recent activity; re-engage carefully
- **Closed**: Won, lost, or disqualified; move to nurture or archive

## Engagement Levels

- **High**: Responsive, participates, drives conversations
- **Medium**: Engaged but not leading interactions
- **Low**: Rarely responds or participates
- **None**: No meaningful interaction yet

## Follow-Up Cadence

| Status | Recommended Wait | Channel Priority |
|--------|------------------|------------------|
| New | 2-3 business days | Preferred channel |
| Active | 5-10 days | Preferred channel |
| At Risk | 1 business day | Phone or meeting |
| Dormant | 30-90 days | Email or LinkedIn |
| Closed | 90+ days | Newsletter or nurture |

## Best Practices

1. **Keep notes factual**: Record what happened, not opinions
2. **Update status promptly**: Move contacts to at-risk or dormant when signals appear
3. **Personalize follow-ups**: Reference prior conversations or open items
4. **Use preferred channels**: Respect how the contact wants to communicate
5. **Set next actions**: Every contact should have a clear next step
6. **Review weekly**: Scan active and at-risk contacts for missed follow-ups

## Common Patterns

### New contact follow-up
```python
from scripts.contact_profiler import ContactProfiler, Contact

contact = Contact(
    name="John Doe",
    company="Example Inc",
    status="new",
    notes=["Met at webinar"],
)
print(ContactProfiler(contact).build_profile().to_markdown())
```

### Scheduling follow-ups
```python
from scripts.contact_profiler import Contact
from scripts.follow_up_scheduler import FollowUpScheduler

contact = Contact(name="Jane", company="Co", status="active", preferred_channel="email")
plan = FollowUpScheduler().suggest_follow_up(contact)
print(plan)
```

## Troubleshooting

### Unknown status
The profiler defaults to `new` when an unrecognized status is provided.

### Missing last contact date
Days since last contact will be reported as `None`, but the profile still builds.

## Related Resources

- CRM platform documentation (Salesforce, HubSpot, Pipedrive)
- Sales methodology guides (MEDDIC, BANT)
