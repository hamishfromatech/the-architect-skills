---
name: Spreadsheet Assistant
description: This skill should be used when the user asks to "read a spreadsheet", "create a spreadsheet", "work with Excel", "work with CSV", "convert CSV to Excel", "analyze spreadsheet data", "summarize a CSV", "extract data from Excel", or mentions spreadsheets, Excel files, CSV files, workbook data, or tabular data analysis.
version: 1.0.0
---

# Spreadsheet Assistant Skill

Read, create, analyze, and convert Excel and CSV spreadsheets for business data tasks.

## Capabilities

- Read Excel (.xlsx) and CSV files into structured data
- Create new spreadsheets from Python dictionaries or lists
- Convert CSV files to Excel and vice versa
- Summarize columns with basic statistics
- Validate spreadsheet structure and headers

## Process

1. **Identify Source**: Excel (.xlsx) or CSV
2. **Read Data**: Load rows, headers, and detect types
3. **Clean & Validate**: Check headers, missing values, and data types
4. **Analyze**: Compute sums, averages, counts, min, and max
5. **Output or Convert**: Return Markdown tables, summaries, or saved files

## Supported Formats

| Format | Extension | Read | Write | Notes |
|--------|-----------|------|-------|-------|
| Excel | .xlsx | Yes | Yes | Requires `openpyxl` (`pip install openpyxl`) |
| CSV | .csv | Yes | Yes | Uses standard library |

### Dependency Behavior

- `openpyxl` is imported at module load time with a `HAS_OPENPYXL` flag.
- If `openpyxl` is missing, Excel functions raise an `ImportError` with the install command.
- CSV functions work without any third-party packages.

## Analysis Outputs

### Summary Statistics
```markdown
| Column | Count | Numeric | Sum | Average | Min | Max |
|--------|-------|---------|-----|---------|-----|-----|
| [Column] | [Count] | [Yes/No] | [Sum] | [Avg] | [Min] | [Max] |
```

### Markdown Table
Convert the first N rows into a Markdown table for reports or documents.

## Python Scripts

The `scripts/` directory contains:
- `spreadsheet_reader.py` - Read Excel and CSV files
- `spreadsheet_writer.py` - Create Excel and CSV files
- `spreadsheet_analyzer.py` - Analyze and summarize spreadsheet data

## Usage Examples

See `examples/` directory for:
- Reading and summarizing CSV files
- Converting between CSV and Excel
- Creating workbooks from data

## References

See `references/` directory for:
- Spreadsheet best practices
- `openpyxl` setup guide
- Data type handling tips
