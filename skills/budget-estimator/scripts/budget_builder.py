"""
Budget Builder - Create budgets, cost estimates, and ROI calculations.

This module provides utilities for building category-based budgets,
calculating totals, and computing simple return on investment.
"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import List, Optional


class BudgetType(Enum):
    """Types of budgets."""
    PROJECT = "project"
    OPERATIONAL = "operational"
    EVENT = "event"
    CAPITAL = "capital"


@dataclass
class BudgetLine:
    """A single budget line item."""
    category: str
    description: str
    quantity: float
    unit_cost: float
    notes: str = ""

    def amount(self) -> float:
        """Calculate the line amount."""
        return round(self.quantity * self.unit_cost, 2)


@dataclass
class BudgetConfig:
    """Configuration for a budget."""
    name: str
    budget_type: str = "project"
    period: str = ""
    prepared_by: str = ""
    tax_rate: float = 0.0
    contingency_rate: float = 0.0
    date: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d"))


@dataclass
class BudgetSummary:
    """Calculated budget totals."""
    subtotal: float
    tax: float
    contingency: float
    total: float


@dataclass
class ROISummary:
    """Simple ROI summary."""
    expected_benefit: float
    total_cost: float
    net_benefit: float
    roi_percent: float
    payback_period: Optional[float]


@dataclass
class BudgetDocument:
    """Final budget document."""
    config: BudgetConfig
    lines: List[BudgetLine]
    summary: BudgetSummary
    roi: Optional[ROISummary] = None

    def to_markdown(self) -> str:
        """
        Convert the budget to Markdown.

        Returns:
            Markdown-formatted budget
        """
        lines = [
            f"# Budget: {self.config.name}",
            "",
            f"**Type**: {self.config.budget_type.title()}",
        ]

        if self.config.period:
            lines.append(f"**Period**: {self.config.period}")
        if self.config.prepared_by:
            lines.append(f"**Prepared By**: {self.config.prepared_by}")

        lines.extend([
            f"**Date**: {self.config.date}",
            "",
            "## Line Items",
            "",
            "| Category | Description | Quantity | Unit Cost | Amount |",
            "|----------|-------------|----------|-----------|--------|",
        ])

        for line in self.lines:
            lines.append(
                f"| {line.category} | {line.description} | {line.quantity} | "
                f"{line.unit_cost:.2f} | {line.amount():.2f} |"
            )

        lines.extend([
            "",
            "## Summary",
            "",
            "| Field | Amount |",
            "|-------|--------|",
            f"| Subtotal | {self.summary.subtotal:.2f} |",
        ])

        if self.summary.tax:
            lines.append(f"| Tax | {self.summary.tax:.2f} |")

        if self.summary.contingency:
            lines.append(f"| Contingency | {self.summary.contingency:.2f} |")

        lines.append(f"| **Total Budget** | **{self.summary.total:.2f}** |")

        if self.roi:
            lines.extend([
                "",
                "## ROI Summary",
                "",
                f"**Expected Benefit**: {self.roi.expected_benefit:.2f}",
                f"**Total Cost**: {self.roi.total_cost:.2f}",
                f"**Net Benefit**: {self.roi.net_benefit:.2f}",
                f"**ROI**: {self.roi.roi_percent:.2f}%",
            ])
            if self.roi.payback_period:
                lines.append(f"**Payback Period**: {self.roi.payback_period:.2f} periods")

        return "\n".join(lines)


class BudgetBuilder:
    """Build budgets and cost estimates."""

    def __init__(self, config: BudgetConfig):
        """
        Initialize the budget builder.

        Args:
            config: Budget configuration
        """
        self.config = config
        self.lines: List[BudgetLine] = []

    def add_line(self, line: BudgetLine) -> "BudgetBuilder":
        """
        Add a budget line item.

        Args:
            line: BudgetLine to add

        Returns:
            Self for chaining
        """
        self.lines.append(line)
        return self

    def calculate_summary(self) -> BudgetSummary:
        """
        Calculate budget totals.

        Returns:
            BudgetSummary with subtotal, tax, contingency, and total
        """
        subtotal = round(sum(line.amount() for line in self.lines), 2)
        tax = round(subtotal * self.config.tax_rate, 2)
        contingency = round((subtotal + tax) * self.config.contingency_rate, 2)
        total = round(subtotal + tax + contingency, 2)
        return BudgetSummary(
            subtotal=subtotal,
            tax=tax,
            contingency=contingency,
            total=total,
        )

    def calculate_roi(
        self,
        expected_benefit: float,
        periodic_benefit: Optional[float] = None,
    ) -> ROISummary:
        """
        Calculate ROI and optional payback period.

        Args:
            expected_benefit: Total expected benefit amount
            periodic_benefit: Benefit per period for payback calculation

        Returns:
            ROISummary
        """
        total_cost = self.calculate_summary().total
        net_benefit = round(expected_benefit - total_cost, 2)
        roi_percent = round((net_benefit / total_cost) * 100, 2) if total_cost else 0.0
        payback = round(total_cost / periodic_benefit, 2) if periodic_benefit else None

        return ROISummary(
            expected_benefit=expected_benefit,
            total_cost=total_cost,
            net_benefit=net_benefit,
            roi_percent=roi_percent,
            payback_period=payback,
        )

    def build(self, expected_benefit: Optional[float] = None, periodic_benefit: Optional[float] = None) -> BudgetDocument:
        """
        Build the final budget document.

        Args:
            expected_benefit: Optional total benefit for ROI calculation
            periodic_benefit: Optional periodic benefit for payback calculation

        Returns:
            BudgetDocument
        """
        summary = self.calculate_summary()
        roi = None
        if expected_benefit is not None:
            roi = self.calculate_roi(expected_benefit, periodic_benefit)

        return BudgetDocument(
            config=self.config,
            lines=self.lines,
            summary=summary,
            roi=roi,
        )


def create_budget(
    name: str,
    lines: List[BudgetLine],
    budget_type: str = "project",
    contingency_rate: float = 0.0,
    tax_rate: float = 0.0,
    expected_benefit: Optional[float] = None,
) -> BudgetDocument:
    """
    Convenience function to create a budget.

    Args:
        name: Budget name
        lines: List of budget lines
        budget_type: Type of budget
        contingency_rate: Contingency rate as decimal
        tax_rate: Tax rate as decimal
        expected_benefit: Optional benefit for ROI

    Returns:
        BudgetDocument
    """
    config = BudgetConfig(
        name=name,
        budget_type=budget_type,
        contingency_rate=contingency_rate,
        tax_rate=tax_rate,
    )
    builder = BudgetBuilder(config)
    for line in lines:
        builder.add_line(line)
    return builder.build(expected_benefit=expected_benefit)


if __name__ == "__main__":
    # Example usage
    lines = [
        BudgetLine(category="Labor", description="Developer time", quantity=80, unit_cost=100.00),
        BudgetLine(category="Software", description="Cloud hosting", quantity=12, unit_cost=50.00),
        BudgetLine(category="Marketing", description="Launch campaign", quantity=1, unit_cost=2000.00),
    ]

    budget = create_budget(
        name="Product Feature Launch",
        lines=lines,
        budget_type="project",
        contingency_rate=0.10,
        tax_rate=0.10,
        expected_benefit=15000.00,
    )

    print(budget.to_markdown())
