"""
Invoice Builder - Generate invoices, quotes, and estimates.

This module provides utilities for creating itemized billing documents
with automatic calculation of subtotals, taxes, discounts, and totals.
"""

from dataclasses import dataclass, field
from datetime import datetime, timedelta
from enum import Enum
from typing import List, Optional


class InvoiceType(Enum):
    """Types of billing documents."""
    INVOICE = "invoice"
    QUOTE = "quote"
    ESTIMATE = "estimate"


@dataclass
class LineItem:
    """A single line item on a billing document."""
    description: str
    quantity: float
    unit_price: float
    discount: float = 0.0

    def line_total(self) -> float:
        """Calculate the total for this line item."""
        return round((self.quantity * self.unit_price) - self.discount, 2)


@dataclass
class InvoiceConfig:
    """Configuration for a billing document."""
    invoice_type: InvoiceType
    seller: str
    buyer: str
    invoice_number: str
    issue_date: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d"))
    due_date: str = ""
    tax_rate: float = 0.0
    discount: float = 0.0
    payment_terms: str = "Payment due within 30 days."
    notes: str = "Thank you for your business."


@dataclass
class InvoiceSummary:
    """Calculated invoice totals."""
    subtotal: float
    tax: float
    discount: float
    total: float


class InvoiceBuilder:
    """Build invoices, quotes, and estimates."""

    def __init__(self, config: InvoiceConfig):
        """
        Initialize the invoice builder.

        Args:
            config: Invoice configuration
        """
        self.config = config
        self.line_items: List[LineItem] = []

    def add_line_item(self, item: LineItem) -> "InvoiceBuilder":
        """
        Add a line item to the document.

        Args:
            item: LineItem to add

        Returns:
            Self for chaining
        """
        self.line_items.append(item)
        return self

    def calculate_summary(self) -> InvoiceSummary:
        """
        Calculate subtotal, tax, discount, and total.

        Returns:
            InvoiceSummary with calculated values
        """
        subtotal = round(sum(item.line_total() for item in self.line_items), 2)
        tax = round(subtotal * self.config.tax_rate, 2)
        total = round(subtotal + tax - self.config.discount, 2)
        return InvoiceSummary(
            subtotal=subtotal,
            tax=tax,
            discount=self.config.discount,
            total=total,
        )

    def build(self) -> "InvoiceDocument":
        """
        Build the final invoice document.

        Returns:
            InvoiceDocument with content and summary
        """
        summary = self.calculate_summary()
        return InvoiceDocument(config=self.config, items=self.line_items, summary=summary)


@dataclass
class InvoiceDocument:
    """Final billing document."""
    config: InvoiceConfig
    items: List[LineItem]
    summary: InvoiceSummary

    def to_markdown(self) -> str:
        """
        Convert the document to a Markdown invoice table.

        Returns:
            Markdown-formatted invoice string
        """
        lines = [
            f"# {self.config.invoice_type.value.upper()}",
            "",
            f"**From**: {self.config.seller}",
            f"**To**: {self.config.buyer}",
            f"**Document Number**: {self.config.invoice_number}",
            f"**Issue Date**: {self.config.issue_date}",
        ]

        if self.config.due_date:
            lines.append(f"**Due Date**: {self.config.due_date}")

        lines.extend([
            "",
            "## Line Items",
            "",
            "| Description | Quantity | Unit Price | Discount | Amount |",
            "|-------------|----------|------------|----------|--------|",
        ])

        for item in self.items:
            lines.append(
                f"| {item.description} | {item.quantity} | {item.unit_price:.2f} | "
                f"{item.discount:.2f} | {item.line_total():.2f} |"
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

        if self.summary.discount:
            lines.append(f"| Discount | -{self.summary.discount:.2f} |")

        lines.append(f"| **Total** | **{self.summary.total:.2f}** |")
        lines.extend([
            "",
            "## Payment Terms",
            "",
            f"- {self.config.payment_terms}",
            "",
            "## Notes",
            "",
            self.config.notes,
        ])

        return "\n".join(lines)


def create_invoice(
    seller: str,
    buyer: str,
    invoice_number: str,
    line_items: List[LineItem],
    tax_rate: float = 0.0,
    due_days: int = 30,
    payment_terms: str = "",
    notes: str = "Thank you for your business.",
) -> InvoiceDocument:
    """
    Convenience function to create an invoice.

    Args:
        seller: Seller name
        buyer: Buyer name
        invoice_number: Invoice identifier
        line_items: List of LineItem objects
        tax_rate: Tax rate as decimal (e.g., 0.10 for 10%)
        due_days: Days until due from today
        payment_terms: Payment terms text
        notes: Additional notes

    Returns:
        Built InvoiceDocument
    """
    issue_date = datetime.now()
    due_date = issue_date + timedelta(days=due_days)

    config = InvoiceConfig(
        invoice_type=InvoiceType.INVOICE,
        seller=seller,
        buyer=buyer,
        invoice_number=invoice_number,
        issue_date=issue_date.strftime("%Y-%m-%d"),
        due_date=due_date.strftime("%Y-%m-%d"),
        tax_rate=tax_rate,
        payment_terms=payment_terms or f"Payment due within {due_days} days.",
        notes=notes,
    )

    builder = InvoiceBuilder(config)
    for item in line_items:
        builder.add_line_item(item)

    return builder.build()


if __name__ == "__main__":
    # Example usage
    items = [
        LineItem(description="Consulting hours", quantity=12, unit_price=150.00),
        LineItem(description="Travel expenses", quantity=1, unit_price=75.00, discount=5.00),
    ]

    invoice = create_invoice(
        seller="A-Tech Consulting",
        buyer="Globex Industries",
        invoice_number="INV-2026-001",
        line_items=items,
        tax_rate=0.10,
        due_days=15,
    )

    print(invoice.to_markdown())
    print("\n" + "=" * 50 + "\n")
    print("Summary:", invoice.summary)
