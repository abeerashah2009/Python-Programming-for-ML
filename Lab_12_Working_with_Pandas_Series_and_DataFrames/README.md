# Lab 12: Working with Pandas - Series and DataFrames

## Objectives
- Understand Pandas Series and DataFrames.
- Create and manipulate data using Pandas.
- Access, modify, and analyze DataFrame elements.

## Environment
- OS: Ubuntu 24.04
- Python: 3.12.3
- Pandas: 2.2.3
- Virtual environment: `.venv`

## Lab Tasks

### Task 1: Create a Pandas Series
- Imported Pandas as `pd`.
- Created a Series from a list of five integers.
- Created another Series using custom indexes (`a` through `e`).

### Task 2: Build a DataFrame from a Dictionary
- Created a dictionary containing Name, Age, and City.
- Converted the dictionary into a Pandas DataFrame.

### Task 3: Access and Modify DataFrame Elements
- Accessed the Name column.
- Accessed the first row using `df.loc[0]`.
- Updated Alice's Age from 25 to 26 using `df.loc`.
- Added a Country column with USA values.

## Files
- `pandas_lab.py` – complete lab implementation.
- `evidence/pandas_output.txt` – script execution output.
- `evidence/verification.txt` – task verification results.
- `.gitignore` – excludes virtual environment and Python cache files.

## Verification
- Series creation and custom indexes: PASS
- DataFrame creation: PASS
- Column and row access: PASS
- Data modification: PASS
- New column creation: PASS
- Automated assertions: PASS
- Python syntax compilation: PASS

**Result:** All Lab 12 tasks completed and verified successfully.
