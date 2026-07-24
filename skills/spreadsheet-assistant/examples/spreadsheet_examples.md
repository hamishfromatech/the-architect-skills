# Spreadsheet Assistant Examples

## Example 1: Read and Summarize a CSV

```python
from scripts.spreadsheet_analyzer import SpreadsheetAnalyzer

summary = SpreadsheetAnalyzer.summarize_csv("sales.csv")
print(summary.to_markdown())
```

**Output**:

```markdown
# Spreadsheet Summary: sales.csv

**Rows**: 3
**Columns**: 3

| Column | Count | Numeric | Sum | Average | Min | Max |
|--------|-------|---------|-----|---------|-----|-----|
| Product | 3 | No | - | - | - | - |
| Qty | 3 | Yes | 18.00 | 6.00 | 3.00 | 10.00 |
| Price | 3 | Yes | 77.75 | 25.92 | 12.25 | 40.00 |
```

## Example 2: Create an Excel File

```python
from scripts.spreadsheet_writer import write_excel

headers = ["Product", "Qty", "Price"]
rows = [
    ["Widget", 10, 25.50],
    ["Gadget", 5, 40.00],
]

result = write_excel("products.xlsx", headers, rows, sheet_name="Products")
print(f"Wrote {result.row_count} rows to {result.path}")
```

## Example 3: Convert CSV to Excel

```python
from scripts.spreadsheet_reader import read_csv
from scripts.spreadsheet_writer import write_excel

data = read_csv("input.csv")
result = write_excel("output.xlsx", data.headers, data.rows, sheet_name="Data")
print(f"Converted {result.row_count} rows")
```

## Example 4: Read Excel File

```python
from scripts.spreadsheet_reader import read_excel

data = read_excel("report.xlsx", sheet_name="Summary")
print(data.to_markdown(max_rows=5))
```

## Common Use Cases

### Monthly sales report
Read a CSV export from your CRM, summarize revenue and unit columns, and output a Markdown table for a report.

### Data export
Convert a list of dictionaries or rows into an Excel file for stakeholders.

### Quick validation
Check row counts, headers, and numeric columns before importing into another system.

## Tips

- Install `openpyxl` before working with `.xlsx` files
- Use `to_dicts()` when you need row data as dictionaries for further processing
- Pair with the Data Cleaner skill for preprocessing messy spreadsheets
