"""
Follow-Up Scheduler - Plan follow-up actions for contacts.

This module provides utilities for recommending follow-up dates,
methods, and cadences based on relationship status and engagement.
"""

from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Optional

from contact_profiler import Contact, RelationshipStatus, EngagementLevel


@dataclass
class FollowUpPlan:
    """Recommended follow-up plan for a contact."""
    action: str
    method: str
    recommended_date: str
    reason: str


class FollowUpScheduler:
    """Suggest follow-up timing and actions."""

    # Days to wait before next follow-up by status
    STATUS_CADENCE = {
        RelationshipStatus.NEW: 2,
        RelationshipStatus.ACTIVE: 7,
        RelationshipStatus.AT_RISK: 1,
        RelationshipStatus.DORMANT: 30,
        RelationshipStatus.CLOSED: 90,
    }

    def __init__(self, reference_date: Optional[datetime] = None):
        """
        Initialize the scheduler.

        Args:
            reference_date: Date from which to calculate follow-up dates (defaults to today)
        """
        self.reference_date = reference_date or datetime.now()

    def _parse_enum(self, contact: Contact) -> tuple[RelationshipStatus, EngagementLevel]:
        """Parse status and engagement enums from a contact."""
        try:
            status = RelationshipStatus(contact.status.lower())
        except ValueError:
            status = RelationshipStatus.NEW

        try:
            engagement = EngagementLevel(contact.engagement_level.lower())
        except ValueError:
            engagement = EngagementLevel.MEDIUM

        return status, engagement

    def suggest_follow_up(self, contact: Contact) -> FollowUpPlan:
        """
        Recommend a follow-up action and date for a contact.

        Args:
            contact: Contact to plan follow-up for

        Returns:
            FollowUpPlan with action, method, date, and reason
        """
        status, engagement = self._parse_enum(contact)
        days = self.STATUS_CADENCE.get(status, 7)

        if engagement == EngagementLevel.HIGH and status != RelationshipStatus.CLOSED:
            days = max(1, days // 2)

        recommended_date = self.reference_date + timedelta(days=days)

        method = contact.preferred_channel if contact.preferred_channel else "email"

        if status == RelationshipStatus.AT_RISK:
            action = "Personal call or meeting to address concerns"
            reason = "Contact is at risk and needs immediate attention"
        elif status == RelationshipStatus.DORMANT:
            action = "Share a relevant update or valuable insight"
            reason = "Contact has been inactive and needs re-engagement"
        elif status == RelationshipStatus.NEW:
            action = "Send personalized introduction and qualify needs"
            reason = "New contact should be followed up quickly"
        elif status == RelationshipStatus.CLOSED:
            action = "Long-term nurture or relationship check-in"
            reason = "Contact is closed; maintain light touch"
        else:
            action = "Routine check-in and progress update"
            reason = "Active contact with standard cadence"

        return FollowUpPlan(
            action=action,
            method=method,
            recommended_date=recommended_date.strftime("%Y-%m-%d"),
            reason=reason,
        )


if __name__ == "__main__":
    # Example usage
    contact = Contact(
        name="Sarah Chen",
        company="Acme Corporation",
        role="Procurement Lead",
        status="active",
        engagement_level="high",
        preferred_channel="email",
    )

    scheduler = FollowUpScheduler()
    plan = scheduler.suggest_follow_up(contact)

    print(f"Action: {plan.action}")
    print(f"Method: {plan.method}")
    print(f"Recommended Date: {plan.recommended_date}")
    print(f"Reason: {plan.reason}")
