"""
Risk Register - Identify, score, and mitigate business risks.

This module provides utilities for building risk registers,
calculating risk scores, and planning mitigations.
"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import List, Optional


class RiskCategory(Enum):
    """Categories of risk."""
    SCHEDULE = "schedule"
    BUDGET = "budget"
    SCOPE = "scope"
    QUALITY = "quality"
    RESOURCES = "resources"
    EXTERNAL = "external"
    OPERATIONAL = "operational"


class RiskPriority(Enum):
    """Priority levels derived from risk scores."""
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


@dataclass
class Risk:
    """A single risk entry."""
    description: str
    category: RiskCategory
    probability: int  # 1-5
    impact: int  # 1-5
    mitigation: str = ""
    owner: str = ""

    def __post_init__(self):
        self.probability = max(1, min(5, self.probability))
        self.impact = max(1, min(5, self.impact))

    def score(self) -> int:
        """Calculate risk score."""
        return self.probability * self.impact

    def priority(self) -> RiskPriority:
        """Determine priority from score."""
        score = self.score()
        if score >= 15:
            return RiskPriority.HIGH
        if score >= 8:
            return RiskPriority.MEDIUM
        return RiskPriority.LOW


@dataclass
class RiskSummary:
    """Summary counts by priority."""
    high: int
    medium: int
    low: int


@dataclass
class RiskReport:
    """Final risk register report."""
    title: str
    owner: str
    date: str
    risks: List[Risk]
    summary: RiskSummary

    def _priority_counts(self) -> dict:
        """Return counts per priority."""
        counts = {"high": 0, "medium": 0, "low": 0}
        for risk in self.risks:
            counts[risk.priority().value] += 1
        return counts

    def _build_heat_map(self) -> str:
        """Build an ASCII heat map of risks."""
        grid = [["   " for _ in range(5)] for _ in range(5)]
        labels = {RiskPriority.LOW: " L ", RiskPriority.MEDIUM: " M ", RiskPriority.HIGH: " H "}

        for risk in self.risks:
            row = 5 - risk.impact
            col = risk.probability - 1
            grid[row][col] = labels[risk.priority()]

        lines = ["Impact"]
        for idx, row in enumerate(grid):
            impact_label = 5 - idx
            lines.append(f"{impact_label} |" + "|".join(row) + "|")
        lines.append("    1     2     3     4     5  Probability")
        return "\n".join(lines)

    def to_markdown(self) -> str:
        """
        Convert the report to Markdown.

        Returns:
            Markdown-formatted risk register
        """
        lines = [
            f"# Risk Register: {self.title}",
            "",
        ]

        if self.owner:
            lines.append(f"**Owner**: {self.owner}")
        lines.append(f"**Date**: {self.date}")
        lines.append("")

        lines.extend([
            "## Risks",
            "",
            "| ID | Risk | Category | Probability | Impact | Score | Priority | Mitigation | Owner |",
            "|----|------|----------|-------------|--------|-------|----------|------------|-------|",
        ])

        for idx, risk in enumerate(self.risks, 1):
            mitigation = risk.mitigation or "None"
            owner = risk.owner or "Unassigned"
            lines.append(
                f"| {idx} | {risk.description} | {risk.category.value.title()} | {risk.probability} | "
                f"{risk.impact} | {risk.score()} | {risk.priority().value.title()} | {mitigation} | {owner} |"
            )

        lines.extend([
            "",
            "## Summary",
            "",
            "| Priority | Count |",
            "|----------|-------|",
            f"| High | {self.summary.high} |",
            f"| Medium | {self.summary.medium} |",
            f"| Low | {self.summary.low} |",
            "",
            "## Top Risks",
            "",
        ])

        top_risks = sorted(self.risks, key=lambda r: r.score(), reverse=True)[:5]
        for idx, risk in enumerate(top_risks, 1):
            lines.append(f"{idx}. **{risk.description}** - Score: {risk.score()}")
            if risk.mitigation:
                lines.append(f"   - Mitigation: {risk.mitigation}")

        lines.extend([
            "",
            "## Heat Map",
            "",
            "```",
            self._build_heat_map(),
            "```",
        ])

        return "\n".join(lines)


class RiskRegister:
    """Build and manage a risk register."""

    def __init__(self, title: str, owner: str = "", date: str = ""):
        """
        Initialize the risk register.

        Args:
            title: Register title
            owner: Register owner
            date: Date string (defaults to today)
        """
        self.title = title
        self.owner = owner
        self.date = date or datetime.now().strftime("%Y-%m-%d")
        self.risks: List[Risk] = []

    def add_risk(self, risk: Risk) -> "RiskRegister":
        """
        Add a risk to the register.

        Args:
            risk: Risk to add

        Returns:
            Self for chaining
        """
        self.risks.append(risk)
        return self

    def build_report(self) -> RiskReport:
        """
        Build the final risk report.

        Returns:
            RiskReport with summary and heat map
        """
        counts = {"high": 0, "medium": 0, "low": 0}
        for risk in self.risks:
            counts[risk.priority().value] += 1

        summary = RiskSummary(
            high=counts["high"],
            medium=counts["medium"],
            low=counts["low"],
        )

        return RiskReport(
            title=self.title,
            owner=self.owner,
            date=self.date,
            risks=sorted(self.risks, key=lambda r: r.score(), reverse=True),
            summary=summary,
        )


def suggest_mitigation(risk_description: str, category: RiskCategory) -> str:
    """
    Suggest a generic mitigation strategy based on category.

    Args:
        risk_description: Description of the risk
        category: Risk category

    Returns:
        Mitigation suggestion string
    """
    strategies = {
        RiskCategory.SCHEDULE: "Add buffer time and identify parallel tasks.",
        RiskCategory.BUDGET: "Set contingency reserve and review scope.",
        RiskCategory.SCOPE: "Lock requirements and use formal change control.",
        RiskCategory.QUALITY: "Add reviews, testing, and acceptance criteria.",
        RiskCategory.RESOURCES: "Cross-train team and secure backup resources.",
        RiskCategory.EXTERNAL: "Identify alternatives and build relationships.",
        RiskCategory.OPERATIONAL: "Document processes and establish monitoring.",
    }
    return strategies.get(category, "Monitor and prepare a response plan.")


if __name__ == "__main__":
    # Example usage
    register = RiskRegister("Q3 Product Launch", owner="Alex Morgan")

    register.add_risk(Risk(
        description="Key vendor delays component delivery",
        category=RiskCategory.EXTERNAL,
        probability=4,
        impact=4,
        mitigation="Identify backup vendor and order buffer stock",
        owner="Procurement",
    ))
    register.add_risk(Risk(
        description="Engineering scope increases beyond plan",
        category=RiskCategory.SCOPE,
        probability=3,
        impact=4,
        mitigation="Freeze requirements and require change approval",
        owner="Engineering Lead",
    ))
    register.add_risk(Risk(
        description="Marketing campaign underperforms",
        category=RiskCategory.OPERATIONAL,
        probability=3,
        impact=3,
        mitigation="Run A/B tests and prepare fallback creatives",
        owner="Marketing",
    ))

    report = register.build_report()
    print(report.to_markdown())
