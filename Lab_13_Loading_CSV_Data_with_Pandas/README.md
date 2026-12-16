# Lab 13: Loading CSV Data with Pandas

## Objectives
- Load CSV files using Pandas.
- Inspect data using `head()` and `info()`.
- Identify missing values in a DataFrame.
- Calculate missing-value percentages.

## Environment
- OS: Ubuntu 24.04
- Python: 3.12.3
- Pandas: 2.2.3
- Virtual environment: `.venv`

## Lab Tasks

### Task 1: Load a CSV File
- Created `employees.csv` with 20 employee records.
- Loaded the CSV using `pd.read_csv()`.
- Verified the DataFrame shape: 20 rows and 4 columns.

### Task 2: Display and Inspect Data
- Displayed the first five rows using `df.head()`.
- Inspected column data types and non-null counts using `df.info()`.

### Task 3: Check Missing Values
Used `df.isnull().sum()` to identify missing values.

| Column | Missing values |
|---|---:|
| name | 0 |
| age | 3 |
| city | 2 |
| salary | 2 |

### Missing Value Percentages
- name: 0.0%
- age: 15.0%
- city: 10.0%
- salary: 10.0%

## Files
- `employees.csv` – sample employee dataset.
- `load_csv.py` – complete Python implementation.
- `evidence/csv_output.txt` – script execution output.
- `evidence/verification.txt` – verification results.
- `.gitignore` – excludes virtual environments and Python cache files.

## Verification
- CSV loading: PASS
- DataFrame shape: PASS
- Data inspection: PASS
- Missing-value counts: PASS
- Missing-value percentages: PASS
- Automated assertions: PASS
- Python syntax compilation: PASS

**Result:** All Lab 13 tasks completed and verified successfully.
