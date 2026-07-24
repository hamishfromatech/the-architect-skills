"""
Contact Profiler - Build and summarize customer contact profiles.

This module provides utilities for structuring contact information,
relationship status, and engagement history.
"""

from dataclasses import dataclass, field
from datetime import datetime, timedelta
from enum import Enum
from typing import List, Optional


class RelationshipStatus(Enum):
    """Relationship status values."""
    NEW = "new"
    ACTIVE = "active"
    AT_RISK = "at risk"
    DORMANT = "dormant"
    CLOSED = "closed"


class EngagementLevel(Enum):
    """Engagement level values."""
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    NONE = "none"


@dataclass
class Contact:
    """Core contact information."""
    name: str
    company: str
    role: str = ""
    status: str = "new"
    engagement_level: str = "medium"
    notes: List[str] = field(default_factory=list)
    last_contact_date: str = ""
    preferred_channel: str = "email"
    open_items: List[str] = field(default_factory=list)


@dataclass
class ContactProfile:
    """Structured contact profile output."""
    contact: Contact
    relationship_status: RelationshipStatus
    engagement_level: EngagementLevel
    days_since_contact: Optional[int]
    summary_points: List[str]
    next_action_suggestion: str

    def to_markdown(self) -> str:
        """
        Convert the profile to a CRM-style Markdown note.

        Returns:
            Markdown string
        """
        lines = [
            f"# Contact Summary: {self.contact.name}",
            "",
            f"**Company**: {self.contact.company}",
        ]

        if self.contact.role:
            lines.append(f"**Role**: {self.contact.role}")

        lines.extend([
            f"**Relationship Status**: {self.relationship_status.value.title()}",
            f"**Engagement Level**: {self.engagement_level.value.title()}",
        ])

        if self.days_since_contact is not None:
            lines.append(f"**Days Since Last Contact**: {self.days_since_contact}")

        lines.extend([
            "",
            "## Key Facts",
        ])
        for point in self.summary_points:
            lines.append(f"- {point}")

        if self.contact.notes:
            lines.extend([
                "",
                "## Recent Notes",
            ])
            for note in self.contact.notes:
                lines.append(f"- {note}")

        if self.contact.open_items:
            lines.extend([
                "",
                "## Open Items",
            ])
            for item in self.contact.open_items:
                lines.append(f"- {item}")

        lines.extend([
            "",
            "## Next Action",
            "",
            f"- {self.next_action_suggestion}",
        ])

        return "\n".join(lines)


class ContactProfiler:
    """Build structured contact profiles from raw contact data."""

    def __init__(self, contact: Contact):
        """
        Initialize the profiler.

        Args:
            contact: Contact data to profile
        """
        self.contact = contact

    def _parse_status(self) -> RelationshipStatus:
        """Map the status string to a RelationshipStatus enum."""
        try:
            return RelationshipStatus(self.contact.status.lower())
        except ValueError:
            return RelationshipStatus.NEW

    def _parse_engagement(self) -> EngagementLevel:
        """Map the engagement string to an EngagementLevel enum."""
        try:
            return EngagementLevel(self.contact.engagement_level.lower())
        except ValueError:
            return EngagementLevel.MEDIUM

    def _calculate_days_since_contact(self) -> Optional[int]:
        """Calculate days since the last contact date."""
        if not self.contact.last_contact_date:
            return None
        try:
            last = datetime.strptime(self.contact.last_contact_date, "%Y-%m-%d")
            delta = datetime.now() - last
            return delta.days
        except ValueError:
            return None

    def _build_summary_points(self) -> List[str]:
        """Generate summary points from contact data."""
        points = [
            f"Contact at {self.contact.company}",
        ]
        if self.contact.role:
            points.append(f"Role: {self.contact.role}")
        if self.contact.preferred_channel:
            points.append(f"Preferred channel: {self.contact.preferred_channel}")
        return points

    def _suggest_next_action(self) -> str:
        """Suggest a next action based on status and engagement."""
        status = self._parse_status()
        engagement = self._parse_engagement()

        if status == RelationshipStatus.NEW:
            return f"Send a personalized introduction via {self.contact.preferred_channel} within 2 business days."
        if status == RelationshipStatus.AT_RISK:
            return "Reach out within 1 business day to understand concerns and offer support."
        if status == RelationshipStatus.DORMANT:
            return "Reconnect with a value-focused update or relevant insight within 2 weeks."
        if status == RelationshipStatus.CLOSED:
            return "Schedule a long-term nurture touch or archive the contact."

        if engagement == EngagementLevel.HIGH:
            return f"Maintain momentum with a quick {self.contact.preferred_channel} follow-up."
        if engagement == EngagementLevel.LOW:
            return f"Send a re-engagement message via {self.contact.preferred_channel}."

        return f"Schedule a routine check-in via {self.contact.preferred_channel}."

    def build_profile(self) -> ContactProfile:
        """
        Build the complete contact profile.

        Returns:
            ContactProfile with structured output
        """
        return ContactProfile(
            contact=self.contact,
            relationship_status=self._parse_status(),
            engagement_level=self._parse_engagement(),
            days_since_contact=self._calculate_days_since_contact(),
            summary_points=self._build_summary_points(),
            next_action_suggestion=self._suggest_next_action(),
        )


if __name__ == "__main__":
    # Example usage
    contact = Contact(
        name="Sarah Chen",
        company="Acme Corporation",
        role="Procurement Lead",
        status="active",
        engagement_level="high",
        notes=["Met at trade show", "Interested in enterprise plan"],
        last_contact_date="2026-07-20",
        preferred_channel="email",
        open_items=["Send pricing sheet", "Schedule demo"],
    )

    profiler = ContactProfiler(contact)
    profile = profiler.build_profile()
    print(profile.to_markdown())
