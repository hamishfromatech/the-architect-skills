"""
Spreadsheet Reader - Read Excel and CSV files into structured data.

This module provides utilities for loading spreadsheet data into
Python dictionaries and lists for further processing.
"""

import csv
from dataclasses import dataclass
from pathlib import Path
from typing import List, Dict, Any, Optional


try:
    from openpyxl import load_workbook
    HAS_OPENPYXL = True
except ImportError:
    HAS_OPENPYXL = False


@dataclass
class SpreadsheetData:
    """Structured spreadsheet content."""
    headers: List[str]
    rows: List[List[Any]]
    source: str

    def to_dicts(self) -> List[Dict[str, Any]]:
        """
        Convert rows to a list of dictionaries keyed by header.

        Returns:
            List of row dictionaries
        """
        return [dict(zip(self.headers, row)) for row in self.rows]

    def to_markdown(self, max_rows: int = 10) -> str:
        """
        Convert the data to a Markdown table.

        Args:
            max_rows: Maximum number of rows to include

        Returns:
            Markdown-formatted table
        """
        lines = [
            "| " + " | ".join(self.headers) + " |",
            "| " + " | ".join("---" for _ in self.headers) + " |",
        ]
        for row in self.rows[:max_rows]:
            lines.append("| " + " | ".join(str(cell) for cell in row) + " |")
        return "\n".join(lines)


def read_csv(filepath: str, delimiter: str = ",") -> SpreadsheetData:
    """
    Read a CSV file into a SpreadsheetData object.

    Args:
        filepath: Path to the CSV file
        delimiter: Field delimiter (default: comma)

    Returns:
        SpreadsheetData with headers and rows
    """
    path = Path(filepath)
    with path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.reader(fh, delimiter=delimiter)
        headers = next(reader)
        rows = [row for row in reader]

    return SpreadsheetData(headers=headers, rows=rows, source=filepath)


def read_excel(filepath: str, sheet_name: Optional[str] = None) -> SpreadsheetData:
    """
    Read an Excel (.xlsx) file into a SpreadsheetData object.

    Args:
        filepath: Path to the Excel file
        sheet_name: Sheet to read (default: first sheet)

    Returns:
        SpreadsheetData with headers and rows
    """
    if not HAS_OPENPYXL:
        raise ImportError(
            "openpyxl is required to read Excel files. Install it with: pip install openpyxl"
        )

    path = Path(filepath)
    wb = load_workbook(path, data_only=True)
    ws = wb[sheet_name] if sheet_name else wb.active

    rows: List[List[Any]] = []
    for row in ws.iter_rows(values_only=True):
        rows.append(list(row))

    if not rows:
        return SpreadsheetData(headers=[], rows=[], source=filepath)

    headers = [str(cell) for cell in rows[0]]
    data_rows = rows[1:]

    return SpreadsheetData(headers=headers, rows=data_rows, source=filepath)


def read_spreadsheet(filepath: str, sheet_name: Optional[str] = None) -> SpreadsheetData:
    """
    Read a CSV or Excel file based on extension.

    Args:
        filepath: Path to the spreadsheet file
        sheet_name: Excel sheet name (ignored for CSV)

    Returns:
        SpreadsheetData with headers and rows
    """
    path = Path(filepath)
    if path.suffix.lower() == ".csv":
        return read_csv(filepath)
    if path.suffix.lower() in (".xlsx", ".xlsm"):
        return read_excel(filepath, sheet_name)
    raise ValueError(f"Unsupported file format: {path.suffix}")


if __name__ == "__main__":
    # Example usage with CSV
    import tempfile

    sample_csv = tempfile.NamedTemporaryFile("w", delete=False, suffix=".csv", newline="")
    sample_csv.write("Product,Qty,Price\n")
    sample_csv.write("Widget,10,25.50\n")
    sample_csv.write("Gadget,5,40.00\n")
    sample_csv.close()

    data = read_csv(sample_csv.name)
    print(data.to_markdown())
    print("\nAs dicts:", data.to_dicts())
