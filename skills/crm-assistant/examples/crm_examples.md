# CRM Assistant Examples

## Example 1: New Contact Summary

```python
from scripts.contact_profiler import ContactProfiler, Contact

contact = Contact(
    name="David Miller",
    company="Northwind Traders",
    role="IT Director",
    status="new",
    engagement_level="medium",
    notes=["Met at the regional tech summit", "Asked about security audit services"],
    last_contact_date="2026-07-22",
    preferred_channel="email",
)

profile = ContactProfiler(contact).build_profile()
print(profile.to_markdown())
```

**Output**:

```markdown
# Contact Summary: David Miller

**Company**: Northwind Traders
**Role**: IT Director
**Relationship Status**: New
**Engagement Level**: Medium
**Days Since Last Contact**: 2

## Key Facts
- Contact at Northwind Traders
- Role: IT Director
- Preferred channel: email

## Recent Notes
- Met at the regional tech summit
- Asked about security audit services

## Next Action
- Send a personalized introduction via email within 2 business days.
```

## Example 2: Follow-Up Schedule for Active Contact

```python
from scripts.contact_profiler import Contact
from scripts.follow_up_scheduler import FollowUpScheduler

contact = Contact(
    name="Emily Wong",
    company="Contoso Ltd",
    role="Operations Manager",
    status="active",
    engagement_level="high",
    preferred_channel="email",
)

plan = FollowUpScheduler().suggest_follow_up(contact)
print(f"{plan.action} via {plan.method} on {plan.recommended_date}")
print(f"Reason: {plan.reason}")
```

## Example 3: At-Risk Account

```python
from scripts.contact_profiler import ContactProfiler, Contact

contact = Contact(
    name="Marcus Johnson",
    company="Fabrikam Industries",
    role="VP of Sales",
    status="at risk",
    engagement_level="low",
    notes=["Missed last two scheduled calls", "Quoted competitor pricing"],
    last_contact_date="2026-06-30",
    preferred_channel="phone",
    open_items=["Address pricing concern", "Schedule executive meeting"],
)

profile = ContactProfiler(contact).build_profile()
print(profile.to_markdown())
```

## Common Use Cases

### Weekly CRM review
Generate a profile for each active contact and sort by `days_since_contact` to find overdue follow-ups.

### Post-meeting update
Pass meeting notes into the `notes` field and let the profiler suggest the next action.

### Lead qualification
Use the `new` status with notes from discovery calls to decide whether to prioritize the lead.

## Tips

- Use consistent status values so the profiler maps them correctly
- Include preferred_channel to get channel-specific follow-up suggestions
- Combine contact_profiler and follow_up_scheduler in the same workflow
