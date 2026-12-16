# Lab 14: Data Cleaning using Pandas

## Objective
Learn how to clean a dataset using Pandas by identifying missing values and duplicates, handling missing data, removing whitespace, converting data types, renaming columns, and saving cleaned data.

## Environment
- OS: Ubuntu 24.04
- Python: 3.12.3
- Pandas: 2.2.3

## Tasks Completed
1. Loaded the CSV dataset into a Pandas DataFrame.
2. Identified missing values using `isnull()`.
3. Identified duplicate rows using `duplicated()`.
4. Compared row counts after using `dropna()`.
5. Filled missing Age and City values using `fillna()`.
6. Removed leading and trailing whitespace from text columns.
7. Converted Price values to numeric data, handling invalid values.
8. Renamed DataFrame columns.
9. Removed duplicate rows using `drop_duplicates()`.
10. Exported the cleaned dataset to `cleaned.csv`.

## Results
- Original rows: 8
- Duplicate rows identified: 2
- Rows after `dropna()`: 5
- Cleaned rows: 6
- Remaining duplicates: 0
- Remaining missing values: 0

## Files
- `example_data.csv` — Original dataset
- `clean.py` — Data cleaning script
- `cleaned.csv` — Cleaned dataset
- `evidence/clean_output.txt` — Execution output
- `evidence/verification.txt` — Verification results

## Verification
All automated assertions passed, and the Python script compiled successfully.

**Status: Completed and verified.**
