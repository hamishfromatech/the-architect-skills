# Spreadsheet Assistant Reference Guide

## Overview

This guide covers best practices for reading, writing, analyzing, and converting Excel and CSV spreadsheets.

## Dependencies

### Required for Excel support
```bash
pip install openpyxl
```

CSV support uses only the Python standard library.

### Runtime dependency handling
The scripts import `openpyxl` at module load time and set a `HAS_OPENPYXL` flag.
If the package is not installed, Excel-specific functions raise:

```
ImportError: openpyxl is required to read Excel files. Install it with: pip install openpyxl
```

CSV operations continue to work without `openpyxl`.

## Supported Formats

| Format | Read | Write | Notes |
|--------|------|-------|-------|
| CSV | Yes | Yes | Standard library |
| Excel (.xlsx) | Yes | Yes | Requires openpyxl |
| Excel (.xlsm) | Yes | No | Macro-enabled workbooks |

## Best Practices

1. **Use headers**: Always include a header row so columns are named
2. **Clean data first**: Remove blank rows and inconsistent formatting before analysis
3. **Choose the right tool**: Use CSV for simple interchange; use Excel when multiple sheets or formatting is needed
4. **Handle dates carefully**: Excel stores dates as numbers; `openpyxl` with `data_only=True` returns calculated values
5. **Validate before writing**: Ensure headers and rows have consistent lengths

## Common Patterns

### Read and summarize
```python
from scripts.spreadsheet_analyzer import SpreadsheetAnalyzer

summary = SpreadsheetAnalyzer.summarize_file("sales.xlsx")
print(summary.to_markdown())
```

### Create a workbook
```python
from scripts.spreadsheet_writer import write_excel

write_excel("output.xlsx", ["Name", "Score"], [["Alice", 95], ["Bob", 88]])
```

## Troubleshooting

### ImportError for openpyxl
Install the package with `pip install openpyxl`.

### Missing values
The analyzer reports counts but does not impute missing values. Clean data first with the Data Cleaner skill if needed.

## Related Resources

- openpyxl documentation
- Python csv module documentation
- Data Cleaner skill for preprocessing
