---
name: CRM Assistant
description: This skill should be used when the user asks to "summarize a contact", "update a contact", "write a follow-up email", "create a follow-up reminder", "track a customer", "CRM update", "customer summary", "relationship summary", or mentions customer relationship management, contact notes, or follow-ups.
version: 1.0.0
---

# CRM Assistant Skill

Summarize customer contacts, plan follow-ups, and track relationship status for business relationship management.

## Capabilities

- Summarize contact history and key facts
- Suggest next follow-up actions and dates
- Track relationship status and engagement level
- Generate customer update notes
- Build simple follow-up schedules

## Process

1. **Collect Contact Information**: Name, role, company, key notes
2. **Summarize History**: Last interaction, open items, key facts
3. **Assess Relationship Status**: New, active, at-risk, dormant, closed
4. **Identify Next Action**: Follow-up, meeting, proposal, check-in
5. **Schedule Follow-Up**: Recommend date and method
6. **Output Summary**: Clean CRM-style note

## Relationship Statuses

| Status | Description | Typical Action |
|--------|-------------|----------------|
| New | First contact or early engagement | Introduce and qualify |
| Active | Regular engagement | Maintain momentum |
| At Risk | Declining engagement or issues | Re-engage or address concerns |
| Dormant | No recent contact | Reconnect with value |
| Closed | Won/lost or no longer pursuing | Archive or set long-term nurture |

## CRM Note Template

```markdown
# Contact Summary: [Name]

**Company**: [Company]
**Role**: [Role]
**Relationship Status**: [Status]
**Engagement Level**: [High / Medium / Low]

## Key Facts
- [Fact 1]
- [Fact 2]

## Recent Interactions
- [Date]: [Interaction summary]

## Open Items
- [Item 1] — Owner: [Name]
- [Item 2] — Owner: [Name]

## Next Action
**Action**: [What to do]
**Method**: [Email / Call / Meeting]
**Recommended Date**: [Date]
**Owner**: [Name]

## Notes
[Additional context]
```

## Follow-Up Scheduling Rules

- New contacts: follow up within 2-3 business days
- Active opportunities: follow up based on agreed timeline
- At-risk accounts: follow up within 1 business day
- Dormant contacts: reconnect every 30-90 days with value
- Always confirm preferred communication channel

## Python Scripts

The `scripts/` directory contains:
- `contact_profiler.py` - Build and summarize contact profiles
- `follow_up_scheduler.py` - Plan follow-up actions and dates

## Usage Examples

See `examples/` directory for:
- Contact summary examples
- Follow-up schedule examples
- CRM update note examples

## References

See `references/` directory for:
- CRM best practices
- Relationship management frameworks
- Follow-up cadence guidelines
