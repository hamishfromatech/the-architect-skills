# Data Cleaner Reference Guide

## Overview

This guide covers best practices for cleaning and standardizing tabular data before analysis or import.

## Common Data Quality Issues

| Issue | Symptom | Fix |
|-------|---------|-----|
| Leading/trailing spaces | `" Name "` | Trim whitespace |
| Mixed case | `"john"`, `"JOHN"` | Standardize case |
| Empty rows | Blank lines in CSV | Remove empty rows |
| Duplicates | Identical rows | Remove duplicates, keep first |
| Missing values | Empty cells | Fill with default or drop rows |
| Inconsistent headers | `"CustName"`, `"Customer_Name"` | Normalize and rename |
| Inconsistent values | `"Y"`, `"Yes"`, `"yes"` | Remap values |

## Cleaning Pipeline

A typical cleaning sequence:

1. Trim whitespace from headers and cells
2. Remove empty rows
3. Standardize case
4. Remove duplicates
5. Fill missing values
6. Rename columns
7. Remap inconsistent values
8. Validate structure

## Best Practices

1. **Never overwrite source files**: Save cleaned data to a new file
2. **Document transformations**: Keep a log of what was changed
3. **Validate early**: Check row and column counts before and after cleaning
4. **Preserve original values when unsure**: Do not guess at ambiguous data
5. **Review samples**: Inspect a subset of rows after each cleaning step

## Common Patterns

### Clean a CSV and save
```python
from scripts.data_cleaner import DataCleaner

cleaner = DataCleaner("input.csv")
cleaned = cleaner.trim().remove_empty_rows().remove_duplicates().fill_blanks("N/A").build()
cleaned.to_csv("cleaned.csv")
```

### Rename and remap
```python
from scripts.column_mapper import map_columns_and_values

result = map_columns_and_values(
    headers,
    rows,
    column_renames={"CustName": "Customer Name"},
    value_maps={"Status": {"Active": "A", "Inactive": "I"}},
)
```

## Troubleshooting

### Duplicate rows still appear
Ensure cleaning runs after trimming whitespace; otherwise `"Name"` and `" Name "` look different.

### Case standardization surprises
Title-casing may produce odd results for acronyms (e.g., `"USA"` → `"Usa"`). Use lowercasing or no case change for such columns.

## Related Resources

- Spreadsheet Assistant skill for reading/writing CSV and Excel
- Budget Estimator skill for analyzing cleaned financial data
