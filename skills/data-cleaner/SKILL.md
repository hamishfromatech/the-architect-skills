---
name: Data Cleaner
description: This skill should be used when the user asks to "clean data", "clean spreadsheet data", "standardize CSV data", "remove duplicates", "deduplicate rows", "fix formatting in data", "normalize data", "trim whitespace", "handle missing values", "prepare data for import", or mentions data cleaning, data preprocessing, CSV cleanup, or data normalization.
version: 1.0.0
---

# Data Cleaner Skill

Clean, standardize, and prepare tabular data for analysis, reporting, or import into other systems.

## Capabilities

- Trim whitespace from headers and cell values
- Remove or flag duplicate rows
- Handle empty and missing values
- Standardize text case and formatting
- Rename and remap columns
- Validate row structure and schema
- Output cleaned CSV or row dictionaries

## Process

1. **Inspect Data**: Read headers, sample rows, and identify issues
2. **Clean Headers**: Trim whitespace, normalize case, remove special characters
3. **Clean Values**: Trim strings, normalize case, remove empty rows
4. **Handle Missing Data**: Drop or fill blanks based on rules
5. **Remove Duplicates**: Identify and remove duplicate rows
6. **Remap Columns**: Rename columns and map values
7. **Validate Structure**: Ensure consistent column counts
8. **Export**: Save cleaned CSV or return structured rows

## Cleaning Operations

| Operation | Description | Example |
|-----------|-------------|---------|
| Trim | Remove leading/trailing whitespace | `"  Name  "` → `"Name"` |
| Lowercase / Title | Standardize text case | `"JOHN DOE"` → `"John Doe"` |
| Remove empty rows | Drop rows with no values | `[, , ]` → removed |
| Remove duplicates | Drop identical rows | Keep first occurrence |
| Fill blanks | Replace empty values | ` "" ` → `"N/A"` |
| Rename columns | Map old names to new names | `"CustName"` → `"Customer Name"` |
| Validate schema | Check expected columns | Flag missing headers |

## Output Formats

- **CSV file**: Cleaned data saved to disk
- **Row dictionaries**: List of dicts for further processing
- **Markdown table**: Preview of cleaned data

## Python Scripts

The `scripts/` directory contains:
- `data_cleaner.py` - Core data cleaning operations
- `column_mapper.py` - Column renaming and value mapping

## Usage Examples

See `examples/` directory for:
- Cleaning CSV files
- Removing duplicates
- Renaming and mapping columns

## References

See `references/` directory for:
- Data cleaning best practices
- Common data quality issues
- Preprocessing guidelines
