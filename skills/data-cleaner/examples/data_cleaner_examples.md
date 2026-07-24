# Data Cleaner Examples

## Example 1: Clean a CSV File

```python
from scripts.data_cleaner import DataCleaner

cleaner = DataCleaner("customers.csv")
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
print(f"Removed {cleaned.removed_rows} rows")
cleaned.to_csv("customers_cleaned.csv")
```

**Input** `customers.csv`:

```csv
Name , Age , City
  Alice  , 30 , New York
Bob, 25,
  alice  , 30 , New York
```

**Output**:

```markdown
| name | age | city |
|------|-----|------|
| Alice | 30 | New York |
| Bob | 25 | Unknown |
```

## Example 2: Rename Columns and Remap Values

```python
from scripts.column_mapper import map_columns_and_values

headers = ["CustName", "Status", "Region"]
rows = [
    ["Acme", "Active", "NA"],
    ["Globex", "Inactive", "EU"],
]

result = map_columns_and_values(
    headers,
    rows,
    column_renames={"CustName": "Customer Name"},
    value_maps={
        "Status": {"Active": "A", "Inactive": "I"},
        "Region": {"NA": "North America", "EU": "Europe"},
    },
)

print(result.headers)
print(result.rows)
```

**Output**:

```python
['Customer Name', 'Status', 'Region']
[['Acme', 'A', 'North America'], ['Globex', 'I', 'Europe']]
```

## Example 3: Clean from a CSV String

```python
from scripts.data_cleaner import DataCleaner

csv_text = """Product,Qty,Price
  Widget  , 10 , 25.50
Gadget,5,40.00
  Widget  , 10 , 25.50
"""

cleaned = DataCleaner(csv_text).trim().remove_duplicates().build()
print(cleaned.to_markdown())
```

## Common Use Cases

### CRM import preparation
Clean contact exports before loading into a CRM by normalizing names, removing duplicates, and standardizing status values.

### Financial data
Remove empty rows, standardize currency formatting, and fill missing categories before analysis.

### Survey results
Map response codes to labels and standardize case for easier reporting.

## Tips

- Run `trim()` before `remove_duplicates()` so whitespace does not hide duplicates
- Use `normalize_headers()` when importing data into databases
- Combine with Spreadsheet Assistant to read Excel files before cleaning
