# Spreadsheet Assistant

Read, create, analyze, and convert Excel and CSV spreadsheets.

## Overview

The Spreadsheet Assistant skill handles common business spreadsheet tasks without requiring a spreadsheet application. It reads and writes `.xlsx` and `.csv` files, converts between formats, and summarizes columns with basic statistics.

## Files

- `SKILL.md` - Skill definition and usage guidance
- `scripts/spreadsheet_reader.py` - Read Excel and CSV files
- `scripts/spreadsheet_writer.py` - Write Excel and CSV files
- `scripts/spreadsheet_analyzer.py` - Analyze and summarize data
- `references/spreadsheet_guide.md` - Best practices and setup
- `examples/spreadsheet_examples.md` - Usage examples

## Dependencies

| Feature | Required Package | Install Command |
|---------|-----------------|-----------------|
| CSV read/write | Standard library only | None |
| Excel (.xlsx) read/write | `openpyxl` | `pip install openpyxl` |

Install all optional dependencies at once:

```bash
pip install openpyxl
```

CSV support uses only the Python standard library.

## Runtime Behavior

Scripts import optional dependencies at module load time. If `openpyxl` is missing,
Excel functions raise a clear `ImportError` with the install command. CSV functions
work without any extra packages.

## Quick Start

```python
from scripts.spreadsheet_analyzer import SpreadsheetAnalyzer

summary = SpreadsheetAnalyzer.summarize_csv("sales.csv")
print(summary.to_markdown())
```

## Trigger Phrases

- "read a spreadsheet"
- "create a spreadsheet"
- "convert CSV to Excel"
- "analyze spreadsheet data"
