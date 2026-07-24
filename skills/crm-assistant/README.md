# CRM Assistant

Summarize contacts, track relationships, and plan follow-ups.

## Overview

The CRM Assistant skill helps business users maintain customer relationships by turning scattered notes into structured contact summaries, relationship status assessments, and follow-up plans.

## Files

- `SKILL.md` - Skill definition and usage guidance
- `scripts/contact_profiler.py` - Contact summary builder
- `scripts/follow_up_scheduler.py` - Follow-up planning utilities
- `references/crm_guide.md` - CRM best practices
- `examples/crm_examples.md` - Usage examples

## Quick Start

```python
from scripts.contact_profiler import ContactProfiler, Contact
from scripts.follow_up_scheduler import FollowUpScheduler

contact = Contact(
    name="Sarah Chen",
    company="Acme Corp",
    role="Procurement Lead",
    status="active",
    notes=["Met at trade show", "Interested in enterprise plan"],
    last_contact_date="2026-07-20",
)
profile = ContactProfiler(contact).build_profile()
print(profile.to_markdown())

next_action = FollowUpScheduler().suggest_follow_up(contact)
print(next_action)
```

## Trigger Phrases

- "summarize a contact"
- "CRM update"
- "write a follow-up email"
- "customer summary"
