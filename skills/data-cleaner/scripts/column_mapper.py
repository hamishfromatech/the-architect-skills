"""
Column Mapper - Rename columns and map values in tabular data.

This module provides utilities for renaming headers and remapping
cell values based on configurable rules.
"""

from dataclasses import dataclass
from typing import Dict, List, Any, Callable, Optional


@dataclass
class ColumnMapResult:
    """Result of a column mapping operation."""
    headers: List[str]
    rows: List[List[Any]]
    mapping_applied: Dict[str, str]


class ColumnMapper:
    """Rename columns and remap values in tabular data."""

    def __init__(self, headers: List[str], rows: List[List[Any]]):
        """
        Initialize the mapper.

        Args:
            headers: Original column headers
            rows: Data rows
        """
        self.headers = headers[:]
        self.rows = [row[:] for row in rows]

    def rename_columns(self, name_map: Dict[str, str]) -> "ColumnMapper":
        """
        Rename columns based on a mapping of old name to new name.

        Args:
            name_map: Dictionary of old_name -> new_name

        Returns:
            Self for chaining
        """
        self.headers = [name_map.get(h, h) for h in self.headers]
        return self

    def map_values(self, column: str, value_map: Dict[Any, Any]) -> "ColumnMapper":
        """
        Remap values in a specific column.

        Args:
            column: Column name to transform
            value_map: Dictionary of old_value -> new_value

        Returns:
            Self for chaining
        """
        if column not in self.headers:
            raise ValueError(f"Column '{column}' not found in headers")

        col_idx = self.headers.index(column)
        for row in self.rows:
            if col_idx < len(row) and row[col_idx] in value_map:
                row[col_idx] = value_map[row[col_idx]]

        return self

    def transform_column(self, column: str, func: Callable[[Any], Any]) -> "ColumnMapper":
        """
        Apply a transformation function to a column.

        Args:
            column: Column name to transform
            func: Function to apply to each cell value

        Returns:
            Self for chaining
        """
        if column not in self.headers:
            raise ValueError(f"Column '{column}' not found in headers")

        col_idx = self.headers.index(column)
        for row in self.rows:
            if col_idx < len(row):
                row[col_idx] = func(row[col_idx])

        return self

    def build(self) -> ColumnMapResult:
        """
        Build the mapped result.

        Returns:
            ColumnMapResult with transformed headers and rows
        """
        return ColumnMapResult(
            headers=self.headers,
            rows=self.rows,
            mapping_applied={},
        )


def map_columns_and_values(
    headers: List[str],
    rows: List[List[Any]],
    column_renames: Optional[Dict[str, str]] = None,
    value_maps: Optional[Dict[str, Dict[Any, Any]]] = None,
) -> ColumnMapResult:
    """
    Convenience function to rename columns and remap values.

    Args:
        headers: Original headers
        rows: Data rows
        column_renames: Optional old_name -> new_name map
        value_maps: Optional column_name -> {old_value: new_value} map

    Returns:
        ColumnMapResult with mapped data
    """
    mapper = ColumnMapper(headers, rows)
    if column_renames:
        mapper.rename_columns(column_renames)
    if value_maps:
        for column, value_map in value_maps.items():
            mapper.map_values(column, value_map)
    return mapper.build()


if __name__ == "__main__":
    # Example usage
    headers = ["CustName", "Status", "Region"]
    rows = [
        ["Acme", "Active", "NA"],
        ["Globex", "Inactive", "EU"],
    ]

    result = map_columns_and_values(
        headers,
        rows,
        column_renames={"CustName": "Customer Name"},
        value_maps={"Status": {"Active": "A", "Inactive": "I"}},
    )

    print("Headers:", result.headers)
    print("Rows:", result.rows)
