"""
Spreadsheet Analyzer - Analyze and summarize spreadsheet data.

This module provides utilities for computing basic statistics
and summaries from tabular data.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional

from spreadsheet_reader import read_spreadsheet, SpreadsheetData


@dataclass
class ColumnStats:
    """Statistics for a single column."""
    column: str
    count: int
    numeric: bool
    total: Optional[float] = None
    average: Optional[float] = None
    minimum: Optional[float] = None
    maximum: Optional[float] = None


@dataclass
class DataSummary:
    """Summary of a dataset."""
    source: str
    row_count: int
    column_count: int
    column_stats: List[ColumnStats] = field(default_factory=list)

    def to_markdown(self) -> str:
        """
        Convert the summary to a Markdown table.

        Returns:
            Markdown-formatted summary
        """
        lines = [
            f"# Spreadsheet Summary: {self.source}",
            "",
            f"**Rows**: {self.row_count}",
            f"**Columns**: {self.column_count}",
            "",
            "| Column | Count | Numeric | Sum | Average | Min | Max |",
            "|--------|-------|---------|-----|---------|-----|-----|",
        ]

        for stat in self.column_stats:
            def fmt(v):
                return f"{v:.2f}" if v is not None else "-"
            numeric_label = "Yes" if stat.numeric else "No"
            lines.append(
                f"| {stat.column} | {stat.count} | {numeric_label} | "
                f"{fmt(stat.total)} | {fmt(stat.average)} | {fmt(stat.minimum)} | {fmt(stat.maximum)} |"
            )

        return "\n".join(lines)


def _is_numeric(value: Any) -> bool:
    """Check if a value can be treated as numeric."""
    if value is None or value == "":
        return False
    try:
        float(value)
        return True
    except (ValueError, TypeError):
        return False


def _to_float(value: Any) -> float:
    """Convert a value to float."""
    return float(value)


def analyze_data(data: SpreadsheetData) -> DataSummary:
    """
    Compute basic statistics for each column.

    Args:
        data: SpreadsheetData to analyze

    Returns:
        DataSummary with per-column statistics
    """
    column_stats: List[ColumnStats] = []

    for col_idx, header in enumerate(data.headers):
        values = [row[col_idx] if col_idx < len(row) else None for row in data.rows]
        numeric_values = [v for v in values if _is_numeric(v)]
        numeric = len(numeric_values) == len([v for v in values if v not in (None, "")])

        total = round(sum(_to_float(v) for v in numeric_values), 2) if numeric_values else None
        average = round(total / len(numeric_values), 2) if numeric_values and total is not None else None
        minimum = round(min(_to_float(v) for v in numeric_values), 2) if numeric_values else None
        maximum = round(max(_to_float(v) for v in numeric_values), 2) if numeric_values else None

        column_stats.append(ColumnStats(
            column=header,
            count=len(values),
            numeric=numeric,
            total=total,
            average=average,
            minimum=minimum,
            maximum=maximum,
        ))

    return DataSummary(
        source=data.source,
        row_count=len(data.rows),
        column_count=len(data.headers),
        column_stats=column_stats,
    )


class SpreadsheetAnalyzer:
    """High-level interface for spreadsheet analysis."""

    @staticmethod
    def summarize_file(filepath: str, sheet_name: Optional[str] = None) -> DataSummary:
        """
        Read and summarize a spreadsheet file.

        Args:
            filepath: Path to the spreadsheet
            sheet_name: Excel sheet name (ignored for CSV)

        Returns:
            DataSummary with statistics
        """
        data = read_spreadsheet(filepath, sheet_name)
        return analyze_data(data)

    @staticmethod
    def summarize_csv(filepath: str) -> DataSummary:
        """
        Read and summarize a CSV file.

        Args:
            filepath: Path to the CSV file

        Returns:
            DataSummary with statistics
        """
        data = read_spreadsheet(filepath)
        return analyze_data(data)


if __name__ == "__main__":
    # Example usage
    import tempfile

    sample_csv = tempfile.NamedTemporaryFile("w", delete=False, suffix=".csv", newline="")
    sample_csv.write("Product,Qty,Price\n")
    sample_csv.write("Widget,10,25.50\n")
    sample_csv.write("Gadget,5,40.00\n")
    sample_csv.write("Thing,3,12.25\n")
    sample_csv.close()

    summary = SpreadsheetAnalyzer.summarize_csv(sample_csv.name)
    print(summary.to_markdown())
