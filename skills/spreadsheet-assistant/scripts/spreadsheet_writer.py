"""
Spreadsheet Writer - Create Excel and CSV files from structured data.

This module provides utilities for writing tabular data to spreadsheets.
"""

import csv
from dataclasses import dataclass
from pathlib import Path
from typing import List, Dict, Any, Optional


try:
    from openpyxl import Workbook
    HAS_OPENPYXL = True
except ImportError:
    HAS_OPENPYXL = False


@dataclass
class WriteResult:
    """Result of a write operation."""
    path: str
    row_count: int


def write_csv(
    filepath: str,
    headers: List[str],
    rows: List[List[Any]],
    delimiter: str = ",",
) -> WriteResult:
    """
    Write data to a CSV file.

    Args:
        filepath: Output file path
        headers: Column headers
        rows: Data rows
        delimiter: Field delimiter

    Returns:
        WriteResult with path and row count
    """
    path = Path(filepath)
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh, delimiter=delimiter)
        writer.writerow(headers)
        writer.writerows(rows)

    return WriteResult(path=filepath, row_count=len(rows))


def write_excel(
    filepath: str,
    headers: List[str],
    rows: List[List[Any]],
    sheet_name: str = "Sheet1",
) -> WriteResult:
    """
    Write data to an Excel (.xlsx) file.

    Args:
        filepath: Output file path
        headers: Column headers
        rows: Data rows
        sheet_name: Name of the worksheet

    Returns:
        WriteResult with path and row count
    """
    if not HAS_OPENPYXL:
        raise ImportError(
            "openpyxl is required to write Excel files. Install it with: pip install openpyxl"
        )

    wb = Workbook()
    ws = wb.active
    ws.title = sheet_name
    ws.append(headers)
    for row in rows:
        ws.append(row)

    wb.save(filepath)
    return WriteResult(path=filepath, row_count=len(rows))


def write_spreadsheet(
    filepath: str,
    headers: List[str],
    rows: List[List[Any]],
    sheet_name: Optional[str] = None,
) -> WriteResult:
    """
    Write data to a CSV or Excel file based on the file extension.

    Args:
        filepath: Output file path
        headers: Column headers
        rows: Data rows
        sheet_name: Excel sheet name (ignored for CSV)

    Returns:
        WriteResult with path and row count
    """
    path = Path(filepath)
    if path.suffix.lower() == ".csv":
        return write_csv(filepath, headers, rows)
    if path.suffix.lower() in (".xlsx", ".xlsm"):
        return write_excel(filepath, headers, rows, sheet_name or "Sheet1")
    raise ValueError(f"Unsupported file format: {path.suffix}")


if __name__ == "__main__":
    # Example usage
    import tempfile

    headers = ["Product", "Qty", "Price"]
    rows = [
        ["Widget", 10, 25.50],
        ["Gadget", 5, 40.00],
    ]

    csv_file = tempfile.NamedTemporaryFile(delete=False, suffix=".csv").name
    result = write_csv(csv_file, headers, rows)
    print(f"Wrote {result.row_count} rows to {result.path}")

    try:
        xlsx_file = tempfile.NamedTemporaryFile(delete=False, suffix=".xlsx").name
        result = write_excel(xlsx_file, headers, rows)
        print(f"Wrote {result.row_count} rows to {result.path}")
    except ImportError:
        print("openpyxl not installed; skipping Excel example")
