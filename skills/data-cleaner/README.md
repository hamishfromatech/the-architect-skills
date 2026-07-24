# Data Cleaner

Clean and standardize tabular data for analysis and import.

## Overview

The Data Cleaner skill prepares messy spreadsheet or CSV data by trimming whitespace, removing duplicates, handling missing values, standardizing case, and renaming columns. It has no external dependencies.

## Files

- `SKILL.md` - Skill definition and usage guidance
- `scripts/data_cleaner.py` - Core cleaning operations
- `scripts/column_mapper.py` - Column and value mapping
- `references/data_cleaner_guide.md` - Best practices
- `examples/data_cleaner_examples.md` - Usage examples

## Quick Start

```python
from scripts.data_cleaner import DataCleaner

cleaner = DataCleaner("customers.csv")
cleaner.trim().remove_duplicates().standardize_case()
cleaned = cleaner.to_dataframe_like()
print(cleaned.to_markdown())
```

## Trigger Phrases

- "clean data"
- "remove duplicates"
- "standardize CSV data"
- "prepare data for import"
