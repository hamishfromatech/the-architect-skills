"""
Data Cleaner - Clean and standardize tabular data.

This module provides utilities for trimming whitespace, removing
duplicates, handling missing values, and standardizing text case.
"""

import csv
from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Dict, Any, Optional


@dataclass
class CleanedData:
    """Container for cleaned tabular data."""
    headers: List[str]
    rows: List[List[str]]
    source: str
    removed_rows: int = 0

    def to_dicts(self) -> List[Dict[str, str]]:
        """
        Convert rows to dictionaries keyed by header.

        Returns:
            List of row dictionaries
        """
        return [dict(zip(self.headers, row)) for row in self.rows]

    def to_csv(self, output_path: str) -> str:
        """
        Save cleaned data to a CSV file.

        Args:
            output_path: Output CSV file path

        Returns:
            Path to saved file
        """
        with open(output_path, "w", encoding="utf-8", newline="") as fh:
            writer = csv.writer(fh)
            writer.writerow(self.headers)
            writer.writerows(self.rows)
        return output_path

    def to_markdown(self, max_rows: int = 10) -> str:
        """
        Convert cleaned data to a Markdown table.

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


class DataCleaner:
    """Clean and standardize tabular data."""

    def __init__(self, source: str):
        """
        Initialize the cleaner with a CSV file or raw data.

        Args:
            source: Path to CSV file or raw CSV string
        """
        self.source = source
        self.headers: List[str] = []
        self.rows: List[List[str]] = []
        self.removed_rows = 0
        self._load(source)

    def _load(self, source: str) -> None:
        """Load data from a file path or CSV string."""
        path = Path(source)
        if path.exists():
            with path.open("r", encoding="utf-8", newline="") as fh:
                reader = csv.reader(fh)
                self.headers = [h.strip() for h in next(reader)]
                self.rows = [[str(cell).strip() for cell in row] for row in reader]
        else:
            lines = source.strip().splitlines()
            reader = csv.reader(lines)
            self.headers = [h.strip() for h in next(reader)]
            self.rows = [[str(cell).strip() for cell in row] for row in reader]

    def trim(self) -> "DataCleaner":
        """
        Trim whitespace from headers and all cells.

        Returns:
            Self for chaining
        """
        self.headers = [h.strip() for h in self.headers]
        self.rows = [[cell.strip() for cell in row] for row in self.rows]
        return self

    def remove_empty_rows(self) -> "DataCleaner":
        """
        Remove rows that contain only empty values.

        Returns:
            Self for chaining
        """
        original_count = len(self.rows)
        self.rows = [row for row in self.rows if any(cell != "" for cell in row)]
        self.removed_rows += original_count - len(self.rows)
        return self

    def remove_duplicates(self) -> "DataCleaner":
        """
        Remove duplicate rows, keeping the first occurrence.

        Returns:
            Self for chaining
        """
        original_count = len(self.rows)
        seen = set()
        unique_rows = []
        for row in self.rows:
            key = tuple(row)
            if key not in seen:
                seen.add(key)
                unique_rows.append(row)
        self.rows = unique_rows
        self.removed_rows += original_count - len(self.rows)
        return self

    def standardize_case(self, mode: str = "title") -> "DataCleaner":
        """
        Standardize text case for string values.

        Args:
            mode: "title", "lower", "upper", or "none"

        Returns:
            Self for chaining
        """
        if mode == "none":
            return self

        def transform(value: str) -> str:
            if mode == "title":
                return value.title()
            if mode == "lower":
                return value.lower()
            if mode == "upper":
                return value.upper()
            return value

        self.headers = [transform(h) for h in self.headers]
        self.rows = [[transform(cell) if cell else cell for cell in row] for row in self.rows]
        return self

    def fill_blanks(self, fill_value: str = "N/A") -> "DataCleaner":
        """
        Replace empty cell values with a default value.

        Args:
            fill_value: Value to use for empty cells

        Returns:
            Self for chaining
        """
        self.rows = [[cell if cell != "" else fill_value for cell in row] for row in self.rows]
        return self

    def normalize_headers(self, lowercase: bool = True) -> "DataCleaner":
        """
        Normalize headers by lowercasing and replacing spaces with underscores.

        Args:
            lowercase: Convert headers to lowercase

        Returns:
            Self for chaining
        """
        def clean(header: str) -> str:
            h = header.strip().replace(" ", "_")
            if lowercase:
                h = h.lower()
            return h

        self.headers = [clean(h) for h in self.headers]
        return self

    def build(self) -> CleanedData:
        """
        Build and return the cleaned dataset.

        Returns:
            CleanedData with headers, rows, and removed count
        """
        return CleanedData(
            headers=self.headers,
            rows=self.rows,
            source=self.source,
            removed_rows=self.removed_rows,
        )


if __name__ == "__main__":
    # Example usage
    import tempfile

    sample_csv = tempfile.NamedTemporaryFile("w", delete=False, suffix=".csv", newline="")
    sample_csv.write("Name , Age , City\n")
    sample_csv.write("  Alice  , 30 , New York\n")
    sample_csv.write("Bob, 25,\n")
    sample_csv.write("  alice  , 30 , New York\n")
    sample_csv.write("\n")
    sample_csv.close()

    cleaner = DataCleaner(sample_csv.name)
    cleaned = (
        cleaner
        .trim()
        .remove_empty_rows()
        .remove_duplicates()
        .standardize_case("title")
        .fill_blanks("Unknown")
        .normalize_headers()
        .build()
    )

    print(cleaned.to_markdown())
    print(f"\nRemoved rows: {cleaned.removed_rows}")
